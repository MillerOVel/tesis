import pytest
from sqlalchemy import select

from app.datos.modelos import Mensaje, Negocio, Producto, RegistroRespuesta
from app.motor.falso import ProveedorFalso
from app.motor.proveedor import ErrorProveedor
from app.motor.servicio import MENSAJE_FALLA, MotorConversacional, NegocioNoEncontrado


@pytest.fixture
def motor_con(config, sesiones, recuperador):
    def crear(proveedor=None, cfg=None):
        return MotorConversacional(
            cfg or config, proveedor or ProveedorFalso(), sesiones, recuperador
        )

    return crear


def test_responde_y_registra_metricas(config, sesiones, tienda, motor_con):
    r = motor_con().responder(tienda, "hola", "web")
    assert r.texto == "¡Hola! ¿En qué te puedo ayudar?"

    with sesiones() as s:
        reg = s.scalars(select(RegistroRespuesta)).one()
        assert reg.resultado == "ok" and reg.canal == "web"
        assert reg.negocio_id == tienda
        assert reg.t_total_ms >= reg.t_generacion_ms >= 0
        assert reg.t_recuperacion_ms is not None and reg.t_imagen_ms is None
        assert reg.tokens_entrada > 0 and reg.tokens_salida > 0
        assert reg.costo_pen == reg.costo_usd * config.precios.moneda.pen_por_usd
        assert reg.modelo == "falso" and reg.temperatura == 0
        assert reg.huella_config == config.huella
        assert reg.vision_habilitada == config.vision.habilitada
        assert reg.modelo_embeddings == "falso"
        roles = [m.rol for m in s.scalars(select(Mensaje).order_by(Mensaje.id))]
        assert roles == ["cliente", "agente"]


def test_entrega_al_modelo_productos_recuperados_con_datos_vigentes(sesiones, tienda, motor_con):
    proveedor = ProveedorFalso()
    motor = motor_con(proveedor)
    with sesiones() as s:
        polo = s.scalar(select(Producto).where(Producto.nombre.like("Polo%")))
        polo.variantes[0].stock = 7  # cambio de stock sin reindexar
        s.commit()
        polo_id = polo.id

    motor.responder(tienda, "¿tienen polo negro talla M?", "web")
    sistema = proveedor.llamadas[-1]["sistema"]
    assert '"Tienda Prueba"' in sistema
    assert "cercano, tutea" in sistema
    assert f"[P{polo_id}] Polo básico cuello redondo — Precio: S/ 39.90" in sistema
    assert "talla M, color negro: 7 en stock" in sistema
    assert "talla L, color negro: agotado" in sistema
    assert "Envíos: Envíos a todo Lima" in sistema and "Medios de pago: Yape" in sistema
    assert "$productos" not in sistema

    with sesiones() as s:
        reg = s.scalars(select(RegistroRespuesta)).one()
        assert reg.fragmentos_recuperados[0]["ref_id"] == polo_id
        assert reg.fragmentos_recuperados[0]["tipo"] == "producto"
        # top_k = 5 y la tienda tiene 3 productos; las políticas van siempre, sin recuperarse.
        assert len(reg.fragmentos_recuperados) == 3


def test_politicas_recuperadas_en_modo_recuperar(config, sesiones, tienda, motor_con):
    cfg = config.model_copy(
        update={
            "recuperacion": config.recuperacion.model_copy(
                update={"politicas": "recuperar", "top_k": 1, "umbral_similitud": 0.2}
            )
        }
    )
    proveedor = ProveedorFalso()
    motor_con(proveedor, cfg).responder(tienda, "¿aceptan Yape o Plin?", "web")
    sistema = proveedor.llamadas[-1]["sistema"]
    assert "Medios de pago: Yape" in sistema
    assert "Envíos a todo Lima" not in sistema


def test_tono_por_defecto_si_el_negocio_no_configuro(config, sesiones, tienda, motor_con):
    with sesiones() as s:
        s.get(Negocio, tienda).tono = ""
        s.commit()
    proveedor = ProveedorFalso()
    motor_con(proveedor).responder(tienda, "hola", "web")
    assert config.agente.tono_por_defecto in proveedor.llamadas[-1]["sistema"]


def test_envia_historial_y_consulta_de_seguimiento(sesiones, tienda, motor_con, recuperador):
    proveedor = ProveedorFalso()
    motor = motor_con(proveedor)
    consultas = []
    original = recuperador.recuperar

    def espia(s, negocio_id, consulta, *args):
        consultas.append(consulta)
        return original(s, negocio_id, consulta, *args)

    recuperador.recuperar = espia
    primera = motor.responder(tienda, "¿tienen jeans?", "web")
    motor.responder(tienda, "¿y en talla 30?", "web", primera.conversacion_id)
    turnos = proveedor.llamadas[-1]["turnos"]
    assert [t.texto for t in turnos] == ["¿tienen jeans?", proveedor.texto, "¿y en talla 30?"]
    assert consultas[-1] == "¿tienen jeans?\n¿y en talla 30?"


def test_conversacion_de_otro_negocio_no_se_reutiliza(sesiones, tienda, catalogo, motor_con):
    motor = motor_con()
    with sesiones() as s:
        otro = catalogo.crear_negocio(s, "Otra")
        s.commit()
        otro_id = otro.id
    r1 = motor.responder(tienda, "hola", "web")
    r2 = motor.responder(otro_id, "hola", "web", r1.conversacion_id)
    assert r2.conversacion_id != r1.conversacion_id


def test_negocio_inexistente(motor_con, sesiones):
    with pytest.raises(NegocioNoEncontrado):
        motor_con().responder(999, "hola", "web")


class ProveedorQueFalla(ProveedorFalso):
    def generar(self, *args, **kwargs):
        raise ErrorProveedor("cuota agotada")


def test_falla_del_proveedor_queda_registrada(sesiones, tienda, motor_con):
    r = motor_con(ProveedorQueFalla()).responder(tienda, "hola", "web")
    assert r.texto == MENSAJE_FALLA
    with sesiones() as s:
        reg = s.scalars(select(RegistroRespuesta)).one()
        assert reg.resultado == "error" and "cuota" in reg.detalle_error
        assert reg.mensaje_agente_id is None and reg.costo_usd == 0


def test_falla_de_la_recuperacion_queda_registrada(sesiones, tienda, motor_con, recuperador):
    def falla(*args):
        raise RuntimeError("modelo de embeddings no instalado")

    recuperador.recuperar = falla
    r = motor_con().responder(tienda, "hola", "web")
    assert r.texto == MENSAJE_FALLA
    with sesiones() as s:
        reg = s.scalars(select(RegistroRespuesta)).one()
        assert reg.resultado == "error" and "embeddings" in reg.detalle_error
