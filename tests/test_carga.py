from pathlib import Path

from sqlalchemy import func, select

from app.catalogo.carga import cargar_catalogo
from app.datos.modelos import FragmentoIndexado

DEMO = Path(__file__).resolve().parent.parent / "datos_demo" / "tienda_ropa.yaml"


def test_carga_el_catalogo_demo_y_es_idempotente(sesiones, catalogo, recuperador):
    with sesiones() as s:
        negocio = cargar_catalogo(s, catalogo, DEMO)
        s.commit()
        assert negocio.slug == "moda-demo" and len(negocio.productos) == 20
        assert {p.tipo for p in negocio.politicas} == {"envio", "horario", "pago", "cambios"}
        casaca = next(p for p in negocio.productos if p.nombre.startswith("Casaca cortavientos"))
        assert [str(v.precio) for v in casaca.variantes] == ["None", "None", "159.00"]

        negocio = cargar_catalogo(s, catalogo, DEMO)
        s.commit()
        assert len(negocio.productos) == 20
        n = s.scalar(select(func.count()).select_from(FragmentoIndexado))
        assert n == 24  # 20 productos + 4 políticas, sin duplicados

        r = recuperador.recuperar(s, negocio.id, "zapatillas blancas", "producto", 1, 0.0)
        assert s.get(type(casaca), r[0].ref_id).nombre == "Zapatillas urbanas blancas"
