import base64
import json

import httpx
import pytest
from sqlalchemy import select

from app.datos.modelos import Mensaje, Negocio, RegistroRespuesta
from app.motor.contexto import FOTO_NO_VISIBLE, FOTO_SIN_DESCRIPCION
from app.motor.falso import ProveedorFalso
from app.motor.gemini import ProveedorGemini
from app.motor.proveedor import ErrorProveedor
from app.motor.servicio import MARCA_FOTO, MotorConversacional
from app.recuperacion.base import Recuperado
from app.recuperacion.fusion import fusionar_rrf
from app.recuperacion.vectorial import productos_por_imagen
from app.vision.analizador import ESQUEMA_DESCRIPCION, AnalizadorLLM
from app.vision.imagenes import ImagenInvalida
from app.vision.servicio import ComponenteVision

PNG = b"\x89PNG\r\n\x1a\n" + b"\0" * 8


def foto(byte: int, ruido: int = 0) -> bytes:
    """Imagen sintética: el codificador falso compara el contenido después de la cabecera."""
    return PNG + bytes([byte]) * (100 - ruido) + bytes([200]) * ruido


def _r(*ids):
    return [Recuperado("producto", i, 0.0) for i in ids]


# Fusión RRF --------------------------------------------------------------------------------
def test_rrf_premia_lo_que_aparece_en_ambas_rutas():
    fusion = fusionar_rrf([_r(1, 2, 3), _r(3, 4, 1)], k=60)
    assert [x.ref_id for x in fusion] == [1, 3, 2, 4]
    assert fusion[0].puntaje == pytest.approx(1 / 61 + 1 / 63)


def test_rrf_desempata_de_forma_determinista():
    assert [x.ref_id for x in fusionar_rrf([_r(5), _r(2)], k=60)] == [2, 5]
    assert fusionar_rrf([], k=60) == []


# Analizador y adaptador -------------------------------------------------------------------
def test_analizador_interpreta_la_respuesta(config):
    proveedor = ProveedorFalso(
        json_imagen={
            "categoria": "polerón", "colores": ["gris", " "], "descripcion": "Polerón gris",
            "es_moda": True, "atributos": [{"nombre": "capucha", "valor": "sí"}, {"x": 1}],
            "nombre": "Polerón gris", "talla": "", },
    )  # fmt: skip
    analizador = AnalizadorLLM(config, proveedor)
    d = analizador.describir(PNG, "image/png")
    assert (d.categoria, d.colores, d.atributos) == ("polerón", ["gris"], {"capucha": "sí"})
    assert d.uso.tokens_entrada == 529
    assert "Polerón gris. Categoría: polerón. Colores: gris" in d.como_texto()
    p = analizador.proponer_producto(PNG, "image/png")
    assert p.nombre == "Polerón gris" and p.talla is None
    assert proveedor.llamadas_imagen[0]["resolucion"] == config.vision.resolucion_imagen
    assert proveedor.llamadas_imagen[0]["instrucciones"] == config.prompt_vision_descripcion
    assert proveedor.llamadas_imagen[1]["instrucciones"] == config.prompt_vision_producto


def test_analizador_rechaza_json_invalido(config):
    class Roto(ProveedorFalso):
        def generar_json_con_imagen(self, *a, **kw):
            r = super().generar_json_con_imagen(*a, **kw)
            return type(r)("no es json", 1, 1, 0, None)

    with pytest.raises(ErrorProveedor, match="JSON"):
        AnalizadorLLM(config, Roto()).describir(PNG, "image/png")


def test_gemini_envia_imagen_esquema_y_resolucion():
    peticiones = []

    def manejador(req):
        peticiones.append(json.loads(req.content))
        return httpx.Response(200, json={
            "candidates": [{"content": {"parts": [{"text": '{"categoria": "polo"}'}]}}],
            "usageMetadata": {"promptTokenCount": 540, "candidatesTokenCount": 20},
        })  # fmt: skip

    p = ProveedorGemini("clave", cliente=httpx.Client(transport=httpx.MockTransport(manejador)))
    r = p.generar_json_con_imagen(
        "Describe", PNG, "image/png", ESQUEMA_DESCRIPCION,
        modelo="m", temperatura=0, max_tokens_salida=100, resolucion="baja",
    )  # fmt: skip
    assert r.tokens_entrada == 540
    cuerpo = peticiones[0]
    imagen, texto = cuerpo["contents"][0]["parts"]
    assert base64.b64decode(imagen["inlineData"]["data"]) == PNG
    assert imagen["inlineData"]["mimeType"] == "image/png" and texto == {"text": "Describe"}
    gc = cuerpo["generationConfig"]
    assert gc["responseMimeType"] == "application/json"
    assert gc["responseJsonSchema"] == ESQUEMA_DESCRIPCION
    assert gc["mediaResolution"] == "MEDIA_RESOLUTION_LOW"


# Fotos del catálogo -----------------------------------------------------------------------
@pytest.fixture
def tienda_con_fotos(sesiones, tienda, catalogo):
    """Polo: foto 1; jean: foto 2; vestido: dos fotos (3 y 4). Devuelve ids de productos."""
    with sesiones() as s:
        negocio = s.get(Negocio, tienda)
        polo, jean, vestido = negocio.productos
        catalogo.agregar_imagen(s, negocio, polo.id, foto(1))
        catalogo.agregar_imagen(s, negocio, jean.id, foto(2))
        catalogo.agregar_imagen(s, negocio, vestido.id, foto(3))
        catalogo.agregar_imagen(s, negocio, vestido.id, foto(4))
        s.commit()
        return {"polo": polo.id, "jean": jean.id, "vestido": vestido.id}


def test_busqueda_por_imagen_agrupa_fotos_por_producto(
    sesiones, tienda, tienda_con_fotos, codificador_imagen
):
    (vector,) = codificador_imagen.codificar([foto(3, ruido=10)])
    with sesiones() as s:
        r = productos_por_imagen(s, tienda, vector, codificador_imagen.nombre, 5, -1.0)
    ids = [x.ref_id for x in r]
    assert ids[0] == tienda_con_fotos["vestido"]
    assert len(ids) == len(set(ids)) == 3


def test_eliminar_foto_la_quita_del_indice(sesiones, tienda, tienda_con_fotos, catalogo):
    from app.datos.modelos import FragmentoIndexado

    with sesiones() as s:
        negocio = s.get(Negocio, tienda)
        imagen = negocio.productos[0].imagenes[0]
        catalogo.eliminar_imagen(s, negocio, imagen.id)
        s.commit()
        tipos = s.scalars(
            select(FragmentoIndexado.ref_id).where(FragmentoIndexado.tipo == "imagen")
        ).all()
        assert imagen.id not in tipos and len(tipos) == 3


# Componente de visión ---------------------------------------------------------------------
@pytest.mark.parametrize(
    ("estrategia", "con_descripcion", "con_vector"),
    [("clip", False, True), ("descripcion", True, False), ("fusion", True, True)],
)
def test_componente_segun_estrategia(config, codificador_imagen, estrategia, con_descripcion,
                                     con_vector):  # fmt: skip
    v = config.vision.model_copy(update={"estrategia": estrategia})
    proveedor = ProveedorFalso()
    analisis = ComponenteVision(v, AnalizadorLLM(config, proveedor), codificador_imagen).analizar(
        foto(1), "image/png"
    )
    assert (analisis.descripcion is not None) == con_descripcion
    assert (analisis.vector is not None) == con_vector
    assert len(proveedor.llamadas_imagen) == int(con_descripcion)


def test_componente_registra_error_y_sigue(config, codificador_imagen):
    class Falla(ProveedorFalso):
        def generar_json_con_imagen(self, *a, **kw):
            raise ErrorProveedor("cuota")

    analisis = ComponenteVision(
        config.vision, AnalizadorLLM(config, Falla()), codificador_imagen
    ).analizar(foto(1), "image/png")
    assert analisis.descripcion is None and analisis.vector is not None
    assert "cuota" in analisis.errores[0]


# Motor con foto ---------------------------------------------------------------------------
@pytest.fixture
def crear_motor(config, sesiones, recuperador, codificador_imagen, tmp_path):
    def crear(proveedor=None, **vision):
        cfg = config.model_copy(update={"vision": config.vision.model_copy(update=vision)})
        proveedor = proveedor or ProveedorFalso()
        componente = ComponenteVision(cfg.vision, AnalizadorLLM(cfg, proveedor), codificador_imagen)
        motor = MotorConversacional(
            cfg, proveedor, sesiones, recuperador, componente, tmp_path / "medios"
        )
        return motor, proveedor

    return crear


def _registro(sesiones):
    with sesiones() as s:
        return s.scalars(select(RegistroRespuesta).order_by(RegistroRespuesta.id.desc())).first()


def test_consulta_con_foto_en_modo_fusion(sesiones, tienda, tienda_con_fotos, crear_motor):
    motor, proveedor = crear_motor(estrategia="fusion")
    motor.responder(tienda, "", "web", imagen=foto(1, ruido=5))

    sistema = proveedor.llamadas[-1]["sistema"]
    assert "Descripción automática de la foto: Polo negro de manga corta" in sistema
    assert proveedor.llamadas[-1]["turnos"][-1].texto == MARCA_FOTO
    reg = _registro(sesiones)
    assert reg.tiene_imagen and reg.estrategia_vision == "fusion"
    assert reg.t_imagen_ms is not None and reg.t_imagen_ms <= reg.t_total_ms
    assert reg.tokens_entrada_vision == 529 and reg.tokens_salida_vision == 40
    assert reg.tokens_entrada > 529  # visión + generación
    assert set(reg.vision_detalle["rutas"]) == {"texto", "clip"}
    assert reg.vision_detalle["rutas"]["clip"][0] == tienda_con_fotos["polo"]
    # El polo está primero en ambas rutas, así que encabeza la fusión.
    assert reg.fragmentos_recuperados[0]["ref_id"] == tienda_con_fotos["polo"]


def test_motor_busca_por_imagen_a_traves_de_la_interfaz(
    config, sesiones, tienda, tienda_con_fotos, codificador_imagen, tmp_path
):
    """El motor no depende de la búsqueda concreta en pgvector (D1.2): un recuperador con la
    misma interfaz recibe la consulta por imagen."""

    class RecuperadorEspia:
        nombre_modelo = "falso"

        def __init__(self):
            self.por_imagen = []

        def recuperar(self, sesion, negocio_id, consulta, tipo, top_k, umbral):
            return []

        def recuperar_por_imagen(self, sesion, negocio_id, vector, modelo, top_k, umbral):
            self.por_imagen.append((negocio_id, modelo, top_k))
            return [Recuperado("producto", tienda_con_fotos["jean"], 0.9)]

    espia = RecuperadorEspia()
    cfg = config.model_copy(
        update={"vision": config.vision.model_copy(update={"estrategia": "clip"})}
    )
    proveedor = ProveedorFalso()
    componente = ComponenteVision(cfg.vision, AnalizadorLLM(cfg, proveedor), codificador_imagen)
    motor = MotorConversacional(cfg, proveedor, sesiones, espia, componente, tmp_path / "m")
    motor.responder(tienda, "", "web", imagen=foto(2, ruido=5))
    assert espia.por_imagen == [(tienda, codificador_imagen.nombre, cfg.vision.candidatos_por_ruta)]
    assert _registro(sesiones).fragmentos_recuperados[0]["ref_id"] == tienda_con_fotos["jean"]


def test_estrategia_clip_busca_solo_por_imagen(sesiones, tienda, tienda_con_fotos,
                                                crear_motor):  # fmt: skip
    motor, proveedor = crear_motor(estrategia="clip")
    # El texto genérico coincide con el vestido en la ruta de texto; no debe influir.
    motor.responder(tienda, "¿tienen un vestido floral así?", "web", imagen=foto(2, ruido=5))
    assert FOTO_SIN_DESCRIPCION in proveedor.llamadas[-1]["sistema"]
    assert proveedor.llamadas_imagen == []
    reg = _registro(sesiones)
    assert list(reg.vision_detalle["rutas"]) == ["clip"]
    assert reg.fragmentos_recuperados[0]["ref_id"] == tienda_con_fotos["jean"]
    assert reg.tokens_entrada_vision == 0


def test_interruptor_apagado_ignora_la_foto(sesiones, tienda, tienda_con_fotos, crear_motor):
    motor, proveedor = crear_motor(habilitada=False)
    motor.responder(tienda, "¿tienen algo así?", "web", imagen=foto(1))
    assert proveedor.llamadas_imagen == []
    assert FOTO_NO_VISIBLE in proveedor.llamadas[-1]["sistema"]
    reg = _registro(sesiones)
    assert reg.tiene_imagen and not reg.vision_habilitada
    assert reg.estrategia_vision is None and reg.t_imagen_ms is None
    assert reg.vision_detalle is None


def test_fotos_de_clientes_se_guardan_solo_si_la_config_lo_permite(sesiones, tienda,
                                                                    crear_motor):  # fmt: skip
    motor, _ = crear_motor()
    motor.responder(tienda, "hola", "web", imagen=foto(1))
    motor_sin, _ = crear_motor(guardar_imagenes_clientes=False)
    motor_sin.responder(tienda, "hola", "web", imagen=foto(1))
    with sesiones() as s:
        rutas = [m.imagen_ruta for m in s.scalars(select(Mensaje).where(Mensaje.tiene_imagen))]
    assert rutas[0].startswith(f"consultas/{tienda}/") and rutas[0].endswith(".png")
    assert (motor.dir_medios / rutas[0]).read_bytes() == foto(1)
    assert rutas[1] is None


def test_foto_invalida(tienda, crear_motor):
    motor, _ = crear_motor()
    with pytest.raises(ImagenInvalida):
        motor.responder(tienda, "hola", "web", imagen=b"GIF89a...")


def test_historial_marca_los_mensajes_con_foto(tienda, tienda_con_fotos, crear_motor):
    motor, proveedor = crear_motor()
    r = motor.responder(tienda, "mira", "web", imagen=foto(1))
    motor.responder(tienda, "¿en talla M?", "web", r.conversacion_id)
    turnos = proveedor.llamadas[-1]["turnos"]
    assert turnos[0].texto == f"mira\n{MARCA_FOTO}"


def test_falla_de_vision_no_impide_responder(sesiones, tienda, tienda_con_fotos, crear_motor):
    class Falla(ProveedorFalso):
        def generar_json_con_imagen(self, *a, **kw):
            raise ErrorProveedor("cuota agotada")

    motor, _ = crear_motor(Falla())
    r = motor.responder(tienda, "", "web", imagen=foto(1))
    assert r.registro.resultado == "ok"
    reg = _registro(sesiones)
    assert "cuota agotada" in reg.vision_detalle["errores"][0]
    assert list(reg.vision_detalle["rutas"]) == ["clip"]


def test_estrategia_clip_usa_el_texto_si_clip_falla(sesiones, tienda, crear_motor, config,
                                                     recuperador, tmp_path):  # fmt: skip
    class ClipRoto:
        nombre = "roto"

        def precargar(self):
            pass

        def codificar(self, imagenes):
            raise RuntimeError("sin modelo")

    cfg = config.model_copy(
        update={"vision": config.vision.model_copy(update={"estrategia": "clip"})}
    )
    proveedor = ProveedorFalso()
    motor = MotorConversacional(
        cfg, proveedor, sesiones, recuperador,
        ComponenteVision(cfg.vision, AnalizadorLLM(cfg, proveedor), ClipRoto()), tmp_path,
    )  # fmt: skip
    motor.responder(tienda, "vestido floral", "web", imagen=foto(1))
    reg = _registro(sesiones)
    assert list(reg.vision_detalle["rutas"]) == ["texto"]
    assert "sin modelo" in reg.vision_detalle["errores"][0]
