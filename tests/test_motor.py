from sqlalchemy import select

from app.datos.modelos import Mensaje, RegistroRespuesta
from app.motor.falso import ProveedorFalso
from app.motor.proveedor import ErrorProveedor
from app.motor.servicio import MENSAJE_FALLA, MotorConversacional


def test_responde_y_registra_metricas(config, sesiones):
    motor = MotorConversacional(config, ProveedorFalso(), sesiones)
    r = motor.responder("hola", "web")
    assert r.texto == "¡Hola! ¿En qué te puedo ayudar?"

    with sesiones() as s:
        reg = s.scalars(select(RegistroRespuesta)).one()
        assert reg.resultado == "ok"
        assert reg.canal == "web"
        assert reg.t_total_ms >= reg.t_generacion_ms >= 0
        assert reg.t_recuperacion_ms is not None
        assert reg.t_imagen_ms is None
        assert reg.tokens_entrada > 0 and reg.tokens_salida > 0
        assert reg.costo_usd > 0
        assert reg.costo_pen == reg.costo_usd * config.precios.moneda.pen_por_usd
        assert reg.modelo == "falso"
        assert reg.temperatura == 0
        assert reg.huella_config == config.huella
        assert reg.vision_habilitada == config.vision.habilitada
        roles = [m.rol for m in s.scalars(select(Mensaje).order_by(Mensaje.id))]
        assert roles == ["cliente", "agente"]


def test_envia_historial_de_la_conversacion(config, sesiones):
    proveedor = ProveedorFalso()
    motor = MotorConversacional(config, proveedor, sesiones)
    primera = motor.responder("hola", "web")
    motor.responder("¿tienen polos?", "web", primera.conversacion_id)
    turnos = proveedor.llamadas[-1]["turnos"]
    assert [t.texto for t in turnos] == ["hola", proveedor.texto, "¿tienen polos?"]
    assert proveedor.llamadas[-1]["sistema"] == config.prompt_sistema


def test_conversacion_desconocida_crea_una_nueva(config, sesiones):
    motor = MotorConversacional(config, ProveedorFalso(), sesiones)
    r = motor.responder("hola", "web", "no-existe")
    assert r.conversacion_id != "no-existe"


class ProveedorQueFalla(ProveedorFalso):
    def generar(self, *args, **kwargs):
        raise ErrorProveedor("cuota agotada")


def test_falla_del_proveedor_queda_registrada(config, sesiones):
    motor = MotorConversacional(config, ProveedorQueFalla(), sesiones)
    r = motor.responder("hola", "web")
    assert r.texto == MENSAJE_FALLA
    with sesiones() as s:
        reg = s.scalars(select(RegistroRespuesta)).one()
        assert reg.resultado == "error"
        assert "cuota" in reg.detalle_error
        assert reg.mensaje_agente_id is None
        assert reg.costo_usd == 0
