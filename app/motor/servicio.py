"""Motor conversacional: orquesta visión, recuperación y generación, y registra métricas.

Los canales (chat web, Telegram) solo llaman a `MotorConversacional.responder`.
"""

import logging
from dataclasses import dataclass

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload, sessionmaker

from app.config import Configuracion
from app.datos.modelos import (
    Conversacion,
    Mensaje,
    Negocio,
    Politica,
    Producto,
    RegistroRespuesta,
)
from app.metricas import Cronometro, calcular_costo
from app.motor.contexto import construir_instrucciones
from app.motor.proveedor import ErrorProveedor, ProveedorLLM, RespuestaLLM, Turno
from app.recuperacion.base import Recuperado, Recuperador

log = logging.getLogger(__name__)

MENSAJE_FALLA = (
    "Disculpa, en este momento no puedo responder. El negocio revisará tu mensaje pronto."
)


class NegocioNoEncontrado(LookupError):
    pass


@dataclass(frozen=True)
class Resultado:
    conversacion_id: str
    texto: str
    registro: RegistroRespuesta


class MotorConversacional:
    def __init__(
        self,
        config: Configuracion,
        proveedor: ProveedorLLM,
        sesiones: sessionmaker,
        recuperador: Recuperador,
    ) -> None:
        self.config = config
        self.proveedor = proveedor
        self.sesiones = sesiones
        self.recuperador = recuperador

    def responder(
        self, negocio_id: int, texto: str, canal: str, conversacion_id: str | None = None
    ) -> Resultado:
        crono = Cronometro()
        with self.sesiones() as sesion:
            negocio = sesion.get(Negocio, negocio_id)
            if negocio is None:
                raise NegocioNoEncontrado(negocio_id)
            conversacion = self._obtener_conversacion(sesion, negocio_id, conversacion_id, canal)
            historial = self._historial(sesion, conversacion.id)
            mensaje_cliente = Mensaje(conversacion_id=conversacion.id, rol="cliente", texto=texto)
            sesion.add(mensaje_cliente)
            sesion.flush()

            respuesta: RespuestaLLM | None = None
            recuperados: list[Recuperado] = []
            error: str | None = None
            try:
                with crono.etapa("recuperacion"):
                    consulta = self._consulta(historial, texto)
                    recuperados, productos, politicas = self._recuperar(sesion, negocio, consulta)
                with crono.etapa("generacion"):
                    g = self.config.generacion
                    respuesta = self.proveedor.generar(
                        construir_instrucciones(
                            self.config.prompt_sistema,
                            negocio,
                            productos,
                            politicas,
                            self.config.agente.tono_por_defecto,
                        ),
                        [*historial, Turno("cliente", texto)],
                        modelo=g.modelo,
                        temperatura=g.temperatura,
                        max_tokens_salida=g.max_tokens_salida,
                    )
            except ErrorProveedor as exc:
                error = str(exc)
            except Exception as exc:  # la falla se registra; el cliente recibe MENSAJE_FALLA
                log.exception("Falla al responder")
                error = f"{type(exc).__name__}: {exc}"

            mensaje_agente = None
            if respuesta is not None:
                mensaje_agente = Mensaje(
                    conversacion_id=conversacion.id, rol="agente", texto=respuesta.texto
                )
                sesion.add(mensaje_agente)
                sesion.flush()

            crono.detener()
            registro = self._registro(
                conversacion,
                mensaje_cliente,
                mensaje_agente,
                canal,
                crono,
                respuesta,
                recuperados,
                error,
            )
            sesion.add(registro)
            sesion.commit()
            return Resultado(
                conversacion_id=conversacion.id,
                texto=respuesta.texto if respuesta else MENSAJE_FALLA,
                registro=registro,
            )

    def _consulta(self, historial: list[Turno], texto: str) -> str:
        """Texto de búsqueda: el mensaje actual y los anteriores del cliente."""
        n = self.config.agente.mensajes_cliente_en_consulta
        previos = [t.texto for t in historial if t.rol == "cliente"][-(n - 1) :] if n > 1 else []
        return "\n".join([*previos, texto])

    def _recuperar(
        self, sesion: Session, negocio: Negocio, consulta: str
    ) -> tuple[list[Recuperado], list[Producto], list[Politica]]:
        r = self.config.recuperacion
        recuperados = self.recuperador.recuperar(
            sesion, negocio.id, consulta, "producto", r.top_k, r.umbral_similitud
        )
        if r.politicas == "recuperar":
            recuperados += self.recuperador.recuperar(
                sesion, negocio.id, consulta, "politica", r.top_k, r.umbral_similitud
            )
            ids_pol = [x.ref_id for x in recuperados if x.tipo == "politica"]
            politicas = [p for p in negocio.politicas if p.id in ids_pol]
        else:
            politicas = list(negocio.politicas)
        # Datos vigentes (precio, stock) leídos de la base, en el orden de similitud.
        ids = [x.ref_id for x in recuperados if x.tipo == "producto"]
        por_id = {
            p.id: p
            for p in sesion.scalars(
                select(Producto)
                .where(Producto.negocio_id == negocio.id, Producto.id.in_(ids))
                .options(selectinload(Producto.variantes))
            )
        }
        productos = [por_id[i] for i in ids if i in por_id]
        return recuperados, productos, politicas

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
        return [Turno(m.rol, m.texto) for m in reversed(filas)]

    def _registro(
        self,
        conversacion: Conversacion,
        mensaje_cliente: Mensaje,
        mensaje_agente: Mensaje | None,
        canal: str,
        crono: Cronometro,
        respuesta: RespuestaLLM | None,
        recuperados: list[Recuperado],
        error: str | None,
    ) -> RegistroRespuesta:
        g = self.config.generacion
        moneda = self.config.precios.moneda
        entrada = respuesta.tokens_entrada if respuesta else 0
        salida = respuesta.tokens_salida if respuesta else 0
        costo = calcular_costo(entrada, salida, self.config.precios.de(g.modelo), moneda)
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
            tokens_entrada=entrada,
            tokens_salida=salida,
            tokens_razonamiento=respuesta.tokens_razonamiento if respuesta else 0,
            costo_usd=costo.usd,
            costo_pen=costo.pen,
            pen_por_usd=moneda.pen_por_usd,
            proveedor=self.proveedor.nombre,
            modelo=g.modelo,
            version_modelo=g.version,
            version_reportada=respuesta.version_reportada if respuesta else None,
            temperatura=g.temperatura,
            vision_habilitada=self.config.vision.habilitada,
            huella_config=self.config.huella,
            modelo_embeddings=self.recuperador.nombre_modelo,
            fragmentos_recuperados=[
                {"tipo": x.tipo, "ref_id": x.ref_id, "puntaje": round(x.puntaje, 6)}
                for x in recuperados
            ],
            resultado="ok" if respuesta else "error",
            detalle_error=error,
        )
