"""Varios productos a la vez: subida de varias fotos, revisión conjunta y guardado."""

import re

from sqlalchemy import select

from app.datos.modelos import Producto
from app.panel.rutas import MAX_FOTOS_LOTE, datos_desde_propuesta
from tests.test_web import PNG, cliente, panel  # noqa: F401 (fixtures)

BASE = "/panel/tienda-prueba/productos"


def _fotos(n: int, contenido: bytes = PNG) -> list[tuple]:
    return [("archivos", (f"f{i}.png", contenido + bytes([i]), "image/png")) for i in range(n)]


def _subir(panel, n: int = 3):  # noqa: F811
    r = panel.post(f"{BASE}/desde-fotos", files=_fotos(n), follow_redirects=False)
    assert r.status_code == 303, r.text
    return panel.get(r.headers["location"]).text


def _ids(html: str) -> list[str]:
    return re.findall(r'name="fotos" value="([^"]+)"', html)


def test_varias_fotos_quedan_para_revisar(panel):  # noqa: F811
    pagina = _subir(panel, 3)
    assert len(_ids(pagina)) == 3
    # Propuesta del proveedor falso: polo negro.
    assert pagina.count('value="Polo negro básico"') == 3 and 'value="negro"' in pagina
    assert "3 fotos por revisar" in panel.get(BASE).text


def test_guarda_los_que_tienen_precio_y_deja_los_demas(panel, sesiones):  # noqa: F811
    ids = _ids(_subir(panel, 3))
    datos = {"fotos": ids}
    for i, f in enumerate(ids):
        datos |= {f"nombre-{f}": f"Polo {i}", f"categoria-{f}": "polos",
                  f"tallas-{f}": "S, M", f"colores-{f}": "negro", f"stock-{f}": "3"}  # fmt: skip
    datos |= {f"precio-{ids[0]}": "39.90", f"precio-{ids[1]}": "45"}
    r = panel.post(f"{BASE}/revisar", data=datos)
    assert r.status_code == 200 and "Se guardaron 2 productos" in r.text
    # El tercero sigue pendiente, con lo que el dueño ya escribió.
    assert _ids(r.text) == [ids[2]] and 'value="Polo 2"' in r.text
    with sesiones() as s:
        polo = s.scalar(select(Producto).where(Producto.nombre == "Polo 0"))
        assert str(polo.precio) == "39.90" and len(polo.imagenes) == 1
        assert {(v.talla, v.color, v.stock) for v in polo.variantes} == {
            ("S", "negro", 3), ("M", "negro", 3),
        }  # fmt: skip
        # Descripción y características propuestas por la IA.
        assert polo.atributos == {"manga": "corta"} and "Polo negro" in polo.descripcion

    # Con el último, no quedan pendientes y vuelve al catálogo.
    datos = {"fotos": [ids[2]], f"nombre-{ids[2]}": "Polo 2", f"precio-{ids[2]}": "20",
             f"stock-{ids[2]}": "1"}  # fmt: skip
    r = panel.post(f"{BASE}/revisar", data=datos, follow_redirects=False)
    assert r.status_code == 303 and "guardado=lote" in r.headers["location"]
    assert "por revisar" not in panel.get(BASE).text


def test_precio_invalido_se_muestra_sin_perder_datos(panel, sesiones):  # noqa: F811
    ids = _ids(_subir(panel, 2))
    datos = {"fotos": ids, f"nombre-{ids[0]}": "Polo raro", f"precio-{ids[0]}": "abc"}
    r = panel.post(f"{BASE}/revisar", data=datos)
    assert r.status_code == 422 and 'value="Polo raro"' in r.text and 'value="abc"' in r.text
    with sesiones() as s:
        assert s.scalar(select(Producto).where(Producto.nombre == "Polo raro")) is None


def test_descartar_una_foto(panel):  # noqa: F811
    ids = _ids(_subir(panel, 2))
    r = panel.post(f"{BASE}/revisar/{ids[0]}/descartar", data={"fotos": ids})
    assert r.status_code == 200 and _ids(r.text) == [ids[1]]
    assert panel.post(f"{BASE}/revisar/../../x/descartar").status_code == 404
    assert panel.post(f"{BASE}/revisar/no-es-una-foto.png/descartar").status_code == 404


def test_una_sola_foto_sigue_el_flujo_de_un_producto(panel):  # noqa: F811
    r = panel.post(f"{BASE}/desde-fotos", files=_fotos(1))
    assert r.status_code == 200 and 'name="imagen_pendiente"' in r.text


def test_limites_del_lote(panel):  # noqa: F811
    r = panel.post(f"{BASE}/desde-fotos", files=_fotos(MAX_FOTOS_LOTE + 1))
    assert r.status_code == 422 and f"hasta {MAX_FOTOS_LOTE} fotos" in r.text
    # Un archivo que no es imagen se rechaza; el resto se analiza.
    archivos = _fotos(2) + [("archivos", ("x.txt", b"hola", "text/plain"))]
    r = panel.post(f"{BASE}/desde-fotos", files=archivos)
    assert len(_ids(r.text)) == 2 and "no era una imagen válida" in r.text


def test_si_falla_el_analisis_se_completa_a_mano(panel):  # noqa: F811
    def falla(*a, **k):
        raise RuntimeError("sin red")

    panel.app.state.analizador.proponer_producto = falla
    pagina = _subir(panel, 2)
    assert pagina.count("No se pudo analizar esta foto") == 2 and len(_ids(pagina)) == 2


def test_variantes_por_talla_y_color():
    propuesta = {"descripcion": "d", "atributos": {"tela": "lino"}}
    datos = datos_desde_propuesta(
        {"nombre": "Blusa", "precio": "50", "tallas": "S, M, S", "colores": "", "stock": "2"},
        propuesta,
    )
    assert [(v.talla, v.color, v.stock) for v in datos.variantes] == [("S", "", 2), ("M", "", 2)]
    assert datos.atributos == {"tela": "lino"}
