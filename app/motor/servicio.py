"""Motor conversacional: orquesta visión, recuperación y generación, y registra métricas.

Los canales (chat web, Telegram) solo llaman a `MotorConversacional.responder`.
"""

import logging
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from string import Template

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload, sessionmaker

from app.avisos import derivacion as marca
from app.avisos.servicio import ServicioAvisos
from app.catalogo.publico import ProductoMostrado, enlace_catalogo, mostrado
from app.config import Configuracion
from app.datos.modelos import (
    Aviso,
    Conversacion,
    Mensaje,
    Negocio,
    Politica,
    Producto,
    RegistroRespuesta,
)
from app.metricas import Cronometro, calcular_costo
from app.motor import marcas
from app.motor.contexto import construir_instrucciones, texto_foto
from app.motor.proveedor import ErrorProveedor, ProveedorLLM, RespuestaLLM, Turno
from app.recuperacion.base import Recuperado, Recuperador
from app.recuperacion.fusion import fusionar_rrf
from app.vision.base import UsoModelo
from app.vision.imagenes import tipo_imagen
from app.vision.servicio import AnalisisFoto, ComponenteVision

log = logging.getLogger(__name__)

MENSAJE_FALLA = (
    "Disculpa, en este momento no puedo responder. El negocio revisará tu mensaje pronto."
)
MARCA_FOTO = "[El cliente envió una foto]"


class NegocioNoEncontrado(LookupError):
    pass


@dataclass(frozen=True)
class Resultado:
    conversacion_id: str
    texto: str
    registro: RegistroRespuesta
    # Aviso al dueño registrado o actualizado con esta respuesta (None si no se derivó).
    aviso: Aviso | None = None
    # Productos cuyas fotos acompañan la respuesta (el canal las envía después del texto).
    productos: tuple[ProductoMostrado, ...] = ()


@dataclass
class _Estado:
    """Lo que se acumula durante una respuesta para el registro de métricas."""

    respuesta: RespuestaLLM | None = None
    recuperados: list[Recuperado] = field(default_factory=list)
    productos: list[Producto] = field(default_factory=list)
    foto: AnalisisFoto | None = None
    rutas: dict[str, list[int]] = field(default_factory=dict)
    error: str | None = None
    derivacion: marca.Derivacion | None = None


class MotorConversacional:
    def __init__(
        self,
        config: Configuracion,
        proveedor: ProveedorLLM,
        sesiones: sessionmaker,
        recuperador: Recuperador,
        vision: ComponenteVision | None = None,
        dir_medios: Path | None = None,
        avisos: ServicioAvisos | None = None,
        url_publica: str | None = None,
    ) -> None:
        self.config = config
        self.proveedor = proveedor
        self.sesiones = sesiones
        self.recuperador = recuperador
        self.vision = vision
        self.dir_medios = Path(dir_medios) if dir_medios else None
        # Sin servicio de avisos (scripts, pruebas): se registran pero no se envían.
        self.avisos = avisos or ServicioAvisos.en_el_acto(config.agente.derivacion, sesiones)
        # Base de los enlaces al catálogo web (absolutos para Telegram; relativos sin ella).
        self.url_publica = url_publica

    @property
    def vision_activa(self) -> bool:
        return self.config.vision.habilitada and self.vision is not None

    def responder(
        self,
        negocio_id: int,
        texto: str,
        canal: str,
        conversacion_id: str | None = None,
        imagen: bytes | None = None,
    ) -> Resultado:
        """Responde un mensaje del cliente (texto y, opcionalmente, una foto).

        Lanza `ImagenInvalida` si la foto no es JPG, PNG o WEBP de hasta 5 MB.
        """
        crono = Cronometro()
        tipo_mime = tipo_imagen(imagen)[0] if imagen is not None else None
        with self.sesiones() as sesion:
            negocio = sesion.get(Negocio, negocio_id)
            if negocio is None:
                raise NegocioNoEncontrado(negocio_id)
            conversacion = self._obtener_conversacion(sesion, negocio_id, conversacion_id, canal)
            historial = self._historial(sesion, conversacion.id)
            mensaje_cliente = Mensaje(
                conversacion_id=conversacion.id,
                rol="cliente",
                texto=texto,
                tiene_imagen=imagen is not None,
                imagen_ruta=self._guardar_foto(negocio_id, imagen),
            )
            sesion.add(mensaje_cliente)
            sesion.flush()

            estado = _Estado()
            try:
                if imagen is not None and self.vision_activa:
                    with crono.etapa("imagen"):
                        estado.foto = self.vision.analizar(imagen, tipo_mime)
                with crono.etapa("recuperacion"):
                    productos, politicas = self._recuperar(
                        sesion, negocio, self._consulta(historial, texto), estado
                    )
                    estado.productos = productos
                with crono.etapa("generacion"):
                    g = self.config.generacion
                    descripcion = estado.foto.descripcion if estado.foto else None
                    estado.respuesta = self.proveedor.generar(
                        construir_instrucciones(
                            self.config.prompt_sistema,
                            negocio,
                            productos,
                            politicas,
                            self.config.agente.tono_por_defecto,
                            texto_foto(imagen is not None, self.vision_activa, descripcion),
                        ),
                        [*historial, Turno("cliente", _texto_turno(texto, imagen is not None))],
                        modelo=g.modelo,
                        temperatura=g.temperatura,
                        max_tokens_salida=g.max_tokens_salida,
                    )
            except ErrorProveedor as exc:
                estado.error = str(exc)
            except Exception as exc:  # la falla se registra; el cliente recibe MENSAJE_FALLA
                log.exception("Falla al responder")
                estado.error = f"{type(exc).__name__}: {exc}"

            mensaje_agente, aviso, enviar_aviso, mostrados = None, None, False, ()
            if estado.respuesta is not None:
                texto_cliente, estado.derivacion = marca.extraer(estado.respuesta.texto)
                texto_cliente, pedidas = marcas.extraer(texto_cliente)
                ids = marcas.nuevas(pedidas.fotos, self._fotos_enviadas(sesion, conversacion.id))
                con_foto = self._con_foto(ids, estado.productos)
                mostrados = tuple(mostrado(p, self.url_publica) for p in con_foto)
                agregados = []
                if pedidas.catalogo:
                    agregados.append(self._mensaje_catalogo(negocio))
                if estado.derivacion and self.config.agente.derivacion.habilitada:
                    aviso, enviar_aviso = self.avisos.registrar(
                        sesion, negocio, conversacion.id, estado.derivacion, canal,
                        tuple(p.id for p in con_foto),
                    )  # fmt: skip
                    agregados.append(self.avisos.mensaje_cliente(negocio, aviso))
                texto_cliente = "\n\n".join(x for x in (texto_cliente, *agregados) if x)
                mensaje_agente = Mensaje(
                    conversacion_id=conversacion.id,
                    rol="agente",
                    texto=texto_cliente,
                    productos_mostrados=[p.id for p in con_foto] or None,
                )
                sesion.add(mensaje_agente)
                sesion.flush()

            crono.detener()
            registro = self._registro(
                conversacion, mensaje_cliente, mensaje_agente, canal, crono, estado
            )
            sesion.add(registro)
            sesion.commit()
            if aviso is not None and enviar_aviso:
                self.avisos.enviar_en_segundo_plano(aviso.id, canal)
            return Resultado(
                conversacion_id=conversacion.id,
                texto=mensaje_agente.texto if mensaje_agente else MENSAJE_FALLA,
                registro=registro,
                aviso=aviso,
                productos=mostrados,
            )

    def _mensaje_catalogo(self, negocio: Negocio) -> str:
        plantilla = self.config.agente.catalogo.mensaje_catalogo
        enlace = enlace_catalogo(self.url_publica, negocio.slug)
        return Template(plantilla).safe_substitute(negocio=negocio.nombre, enlace=enlace)

    def _fotos_enviadas(self, sesion: Session, conversacion_id: str) -> set[int]:
        filas = sesion.scalars(
            select(Mensaje.productos_mostrados).where(
                Mensaje.conversacion_id == conversacion_id,
                Mensaje.rol == "agente",
                Mensaje.productos_mostrados.is_not(None),
            )
        )
        return {i for ids in filas for i in ids or []}

    def _con_foto(self, ids: tuple[int, ...], productos: list[Producto]) -> list[Producto]:
        """Productos marcados por el modelo que tienen foto. Solo se aceptan los recuperados
        para esta consulta (los únicos cuyos códigos vio el modelo): un código inventado o de
        otro negocio se descarta."""
        c = self.config.agente.catalogo
        if not c.fotos_habilitadas:
            return []
        por_id = {p.id: p for p in productos}
        return [por_id[i] for i in ids if i in por_id and por_id[i].imagenes][: c.max_fotos]

    def _guardar_foto(self, negocio_id: int, imagen: bytes | None) -> str | None:
        """Guarda la foto del cliente en la carpeta de medios local si la configuración lo
        permite (Ley N.º 29733: nunca se sube al repositorio)."""
        if imagen is None or self.dir_medios is None:
            return None
        if not self.config.vision.guardar_imagenes_clientes:
            return None
        ruta = f"consultas/{negocio_id}/{uuid.uuid4().hex}.{tipo_imagen(imagen)[1]}"
        destino = self.dir_medios / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(imagen)
        return ruta

    def _consulta(self, historial: list[Turno], texto: str) -> str:
        """Texto de búsqueda: el mensaje actual y los anteriores del cliente."""
        n = self.config.agente.mensajes_cliente_en_consulta
        previos = [t.texto for t in historial if t.rol == "cliente"][-(n - 1) :] if n > 1 else []
        return "\n".join(t for t in [*previos, texto] if t.replace(MARCA_FOTO, "").strip())

    def _recuperar(
        self, sesion: Session, negocio: Negocio, consulta: str, estado: _Estado
    ) -> tuple[list[Producto], list[Politica]]:
        r, v = self.config.recuperacion, self.config.vision
        foto = estado.foto
        if foto and foto.descripcion:
            consulta = "\n".join(x for x in (consulta, foto.descripcion.como_texto()) if x)

        # Ruta de texto (E5). Con foto, aporta candidatos a la fusión. En la estrategia
        # "clip" la foto se busca solo por imagen: un texto genérico ("¿tienen algo así?")
        # sumaría a la fusión productos sin relación con la foto. Si CLIP falla, se usa el texto.
        con_foto = foto is not None
        solo_imagen = con_foto and foto.vector is not None and v.estrategia == "clip"
        rankings: list[list[Recuperado]] = []
        if consulta.strip() and not solo_imagen:
            ranking_texto = self.recuperador.recuperar(
                sesion, negocio.id, consulta, "producto",
                v.candidatos_por_ruta if con_foto else r.top_k, r.umbral_similitud,
            )  # fmt: skip
            rankings.append(ranking_texto)
            estado.rutas["texto"] = [x.ref_id for x in ranking_texto]
        # Ruta de imagen (CLIP).
        if foto and foto.vector is not None:
            ranking_clip = self.recuperador.recuperar_por_imagen(
                sesion, negocio.id, foto.vector, self.vision.codificador_imagen.nombre,
                v.candidatos_por_ruta, v.umbral_clip,
            )  # fmt: skip
            rankings.append(ranking_clip)
            estado.rutas["clip"] = [x.ref_id for x in ranking_clip]

        if len(rankings) > 1:
            productos_rec = fusionar_rrf(rankings, v.rrf_k)[: r.top_k]
        else:
            productos_rec = rankings[0][: r.top_k] if rankings else []
        estado.recuperados = list(productos_rec)

        if r.politicas == "recuperar" and consulta.strip():
            rec_pol = self.recuperador.recuperar(
                sesion, negocio.id, consulta, "politica", r.top_k, r.umbral_similitud
            )
            estado.recuperados += rec_pol
            ids_pol = {x.ref_id for x in rec_pol}
            politicas = [p for p in negocio.politicas if p.id in ids_pol]
        elif r.politicas == "recuperar":
            politicas = []
        else:
            politicas = list(negocio.politicas)

        # Datos vigentes (precio, stock) leídos de la base, en el orden de la recuperación.
        ids = [x.ref_id for x in productos_rec]
        por_id = {
            p.id: p
            for p in sesion.scalars(
                select(Producto)
                .where(Producto.negocio_id == negocio.id, Producto.id.in_(ids))
                .options(selectinload(Producto.variantes))
            )
        }
        return [por_id[i] for i in ids if i in por_id], politicas

    def conversacion_externa(
        self, negocio_id: int, canal: str, ref_externa: str, nueva: bool = False
    ) -> str:
        """Id de la conversación vigente de un chat externo (Telegram); la crea si no hay o si
        se pide una nueva (el cliente reinicia el chat)."""
        with self.sesiones() as sesion:
            if sesion.get(Negocio, negocio_id) is None:
                raise NegocioNoEncontrado(negocio_id)
            conversacion = None
            if not nueva:
                conversacion = sesion.scalar(
                    select(Conversacion)
                    .where(
                        Conversacion.negocio_id == negocio_id,
                        Conversacion.canal == canal,
                        Conversacion.ref_externa == ref_externa,
                    )
                    .order_by(Conversacion.creada_en.desc())
                    .limit(1)
                )
            if conversacion is None:
                conversacion = Conversacion(
                    negocio_id=negocio_id, canal=canal, ref_externa=ref_externa
                )
                sesion.add(conversacion)
                sesion.commit()
            return conversacion.id

    def _obtener_conversacion(
        self, sesion: Session, negocio_id: int, conversacion_id: str | None, canal: str
    ) -> Conversacion:
        if conversacion_id:
            conversacion = sesion.get(Conversacion, conversacion_id)
            if conversacion is not None and conversacion.negocio_id == negocio_id:
                return conversacion
        conversacion = Conversacion(negocio_id=negocio_id, canal=canal)
        sesion.add(conversacion)
        sesion.flush()
        return conversacion

    def _historial(self, sesion: Session, conversacion_id: str) -> list[Turno]:
        limite = self.config.agente.max_turnos_historial
        if limite == 0:
            return []
        filas = sesion.scalars(
            select(Mensaje)
            .where(Mensaje.conversacion_id == conversacion_id)
            .order_by(Mensaje.id.desc())
            .limit(limite)
        ).all()
        return [_turno(m) for m in reversed(filas)]

    def _registro(
        self,
        conversacion: Conversacion,
        mensaje_cliente: Mensaje,
        mensaje_agente: Mensaje | None,
        canal: str,
        crono: Cronometro,
        estado: _Estado,
    ) -> RegistroRespuesta:
        g = self.config.generacion
        moneda = self.config.precios.moneda
        respuesta = estado.respuesta
        uso_vision = estado.foto.uso if estado.foto else UsoModelo()
        uso = uso_vision + (
            UsoModelo(
                respuesta.tokens_entrada, respuesta.tokens_salida, respuesta.tokens_razonamiento
            )
            if respuesta
            else UsoModelo()
        )
        costo = calcular_costo(
            uso.tokens_entrada, uso.tokens_salida, self.config.precios.de(g.modelo), moneda
        )
        return RegistroRespuesta(
            conversacion_id=conversacion.id,
            negocio_id=conversacion.negocio_id,
            mensaje_cliente_id=mensaje_cliente.id,
            mensaje_agente_id=mensaje_agente.id if mensaje_agente else None,
            canal=canal,
            t_total_ms=crono.total_ms,
            t_imagen_ms=crono.etapas_ms["imagen"],
            t_recuperacion_ms=crono.etapas_ms["recuperacion"],
            t_generacion_ms=crono.etapas_ms["generacion"],
            tokens_entrada=uso.tokens_entrada,
            tokens_salida=uso.tokens_salida,
            tokens_razonamiento=uso.tokens_razonamiento,
            tokens_entrada_vision=uso_vision.tokens_entrada,
            tokens_salida_vision=uso_vision.tokens_salida,
            costo_usd=costo.usd,
            costo_pen=costo.pen,
            pen_por_usd=moneda.pen_por_usd,
            proveedor=self.proveedor.nombre,
            modelo=g.modelo,
            version_modelo=g.version,
            version_reportada=respuesta.version_reportada if respuesta else None,
            temperatura=g.temperatura,
            vision_habilitada=self.config.vision.habilitada,
            tiene_imagen=mensaje_cliente.tiene_imagen,
            estrategia_vision=self.config.vision.estrategia if estado.foto else None,
            vision_detalle=_detalle_vision(
                estado, self.vision.codificador_imagen.nombre if self.vision else None
            ),
            huella_config=self.config.huella,
            modelo_embeddings=self.recuperador.nombre_modelo,
            fragmentos_recuperados=[
                {"tipo": x.tipo, "ref_id": x.ref_id, "puntaje": round(x.puntaje, 6)}
                for x in estado.recuperados
            ],
            derivacion=estado.derivacion.motivo if estado.derivacion else None,
            resultado="ok" if respuesta else "error",
            detalle_error=estado.error,
        )


def _turno(m: Mensaje) -> Turno:
    if m.rol == "agente" and m.productos_mostrados:
        # El modelo ve qué fotos ya envió, para no repetirlas.
        return Turno(m.rol, f"{m.texto}\n{marcas.marca_fotos(m.productos_mostrados)}")
    return Turno(m.rol, _texto_turno(m.texto, m.tiene_imagen))


def _texto_turno(texto: str, tiene_imagen: bool) -> str:
    if not tiene_imagen:
        return texto
    return f"{texto}\n{MARCA_FOTO}" if texto.strip() else MARCA_FOTO


def _detalle_vision(estado: _Estado, modelo_clip: str | None) -> dict | None:
    if estado.foto is None:
        return None
    d = estado.foto.descripcion
    return {
        "descripcion": d.como_texto() if d else None,
        "es_moda": d.es_moda if d else None,
        "modelo_clip": modelo_clip if estado.foto.vector is not None else None,
        "rutas": estado.rutas,
        "errores": estado.foto.errores,
    }
