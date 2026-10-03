"""Motor conversacional: orquesta visión, recuperación y generación, y registra métricas.

Los canales (chat web, Telegram) solo llaman a `MotorConversacional.responder`.
"""

from dataclasses import dataclass

from sqlalchemy import select
from sqlalchemy.orm import Session, sessionmaker

from app.config import Configuracion
from app.datos.modelos import Conversacion, Mensaje, RegistroRespuesta
from app.metricas import Cronometro, calcular_costo
from app.motor.proveedor import ErrorProveedor, ProveedorLLM, RespuestaLLM, Turno
from app.recuperacion import Fragmento, Recuperador, RecuperadorVacio

MENSAJE_FALLA = (
    "Disculpa, en este momento no puedo responder. El negocio revisará tu mensaje pronto."
)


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
        recuperador: Recuperador | None = None,
    ) -> None:
        self.config = config
        self.proveedor = proveedor
        self.sesiones = sesiones
        self.recuperador = recuperador or RecuperadorVacio()

    def responder(self, texto: str, canal: str, conversacion_id: str | None = None) -> Resultado:
        crono = Cronometro()
        with self.sesiones() as sesion:
            conversacion = self._obtener_conversacion(sesion, conversacion_id, canal)
            historial = self._historial(sesion, conversacion.id)
            mensaje_cliente = Mensaje(conversacion_id=conversacion.id, rol="cliente", texto=texto)
            sesion.add(mensaje_cliente)
            sesion.flush()

            respuesta: RespuestaLLM | None = None
            error: str | None = None
            try:
                with crono.etapa("recuperacion"):
                    fragmentos = self.recuperador.recuperar(texto, self.config.recuperacion.top_k)
                with crono.etapa("generacion"):
                    g = self.config.generacion
                    respuesta = self.proveedor.generar(
                        self._instrucciones(fragmentos),
                        [*historial, Turno("cliente", texto)],
                        modelo=g.modelo,
                        temperatura=g.temperatura,
                        max_tokens_salida=g.max_tokens_salida,
                    )
            except ErrorProveedor as exc:
                error = str(exc)

            mensaje_agente = None
            if respuesta is not None:
                mensaje_agente = Mensaje(
                    conversacion_id=conversacion.id, rol="agente", texto=respuesta.texto
                )
                sesion.add(mensaje_agente)
                sesion.flush()

            crono.detener()
            registro = self._registro(
                conversacion, mensaje_cliente, mensaje_agente, canal, crono, respuesta, error
            )
            sesion.add(registro)
            sesion.commit()
            return Resultado(
                conversacion_id=conversacion.id,
                texto=respuesta.texto if respuesta else MENSAJE_FALLA,
                registro=registro,
            )

    def _obtener_conversacion(
        self, sesion: Session, conversacion_id: str | None, canal: str
    ) -> Conversacion:
        if conversacion_id:
            conversacion = sesion.get(Conversacion, conversacion_id)
            if conversacion is not None:
                return conversacion
        conversacion = Conversacion(canal=canal)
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

    def _instrucciones(self, fragmentos: list[Fragmento]) -> str:
        if not fragmentos:
            return self.config.prompt_sistema
        contexto = "\n".join(f"- [{f.fuente}] {f.texto}" for f in fragmentos)
        return f"{self.config.prompt_sistema}\n\nDatos del negocio:\n{contexto}"

    def _registro(
        self,
        conversacion: Conversacion,
        mensaje_cliente: Mensaje,
        mensaje_agente: Mensaje | None,
        canal: str,
        crono: Cronometro,
        respuesta: RespuestaLLM | None,
        error: str | None,
    ) -> RegistroRespuesta:
        g = self.config.generacion
        moneda = self.config.precios.moneda
        entrada = respuesta.tokens_entrada if respuesta else 0
        salida = respuesta.tokens_salida if respuesta else 0
        costo = calcular_costo(entrada, salida, self.config.precios.de(g.modelo), moneda)
        return RegistroRespuesta(
            conversacion_id=conversacion.id,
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
            resultado="ok" if respuesta else "error",
            detalle_error=error,
        )
