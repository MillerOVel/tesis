from sqlalchemy import select

from app.datos.modelos import FragmentoIndexado, Negocio, Producto
from app.recuperacion.codificadores import CodificadorFalso
from app.recuperacion.indexador import Indexador, texto_producto
from app.recuperacion.vectorial import RecuperadorVectorial


def _nombres(s, recuperados):
    return [s.get(Producto, r.ref_id).nombre for r in recuperados]


def test_texto_indexado_no_incluye_precio_ni_stock(sesiones, tienda):
    with sesiones() as s:
        polo = s.scalar(select(Producto).where(Producto.nombre.like("Polo%")))
        texto = texto_producto(polo)
    assert "Polo básico cuello redondo" in texto
    assert "Categoría: polos" in texto and "material: algodón" in texto
    assert "Colores: negro, blanco" in texto and "Tallas: M, L, S" in texto
    assert "39.90" not in texto and "stock" not in texto.lower()


def test_recupera_el_producto_mas_parecido_primero(sesiones, tienda, recuperador):
    with sesiones() as s:
        r = recuperador.recuperar(s, tienda, "¿tienen jeans skinny azul?", "producto", 3, 0.0)
        assert _nombres(s, r)[0] == "Jean skinny tiro alto"
        assert r[0].puntaje >= r[-1].puntaje


def test_respeta_top_k_y_umbral(sesiones, tienda, recuperador):
    with sesiones() as s:
        assert len(recuperador.recuperar(s, tienda, "polo", "producto", 1, -1.0)) == 1
        assert len(recuperador.recuperar(s, tienda, "polo", "producto", 10, -1.0)) == 3
        # Con umbral alto solo pasa el producto que comparte palabras con la consulta.
        r = recuperador.recuperar(s, tienda, "vestido floral", "producto", 10, 0.3)
        assert _nombres(s, r) == ["Vestido floral de verano"]


def test_no_mezcla_catalogos_de_negocios(sesiones, tienda, catalogo, recuperador):
    from tests.conftest import _producto

    with sesiones() as s:
        otro = catalogo.crear_negocio(s, "Otra Tienda")
        catalogo.guardar_producto(
            s, otro, _producto("Polo oversize negro", "50", "polos", "Polo ancho", [])
        )
        s.commit()
        ids_tienda = {p.id for p in s.get(Negocio, tienda).productos}
        r = recuperador.recuperar(s, tienda, "polo oversize negro", "producto", 10, -1.0)
        assert {x.ref_id for x in r} <= ids_tienda
        r_otro = recuperador.recuperar(s, otro.id, "polo", "producto", 10, -1.0)
        assert [x.ref_id for x in r_otro] == [otro.productos[0].id]


def test_recupera_politicas(sesiones, tienda, recuperador):
    with sesiones() as s:
        r = recuperador.recuperar(s, tienda, "¿hacen envíos a Lima?", "politica", 1, 0.0)
        negocio = s.get(Negocio, tienda)
        envio = next(p for p in negocio.politicas if p.tipo == "envio")
        assert [x.ref_id for x in r] == [envio.id]


def test_al_editar_se_reindexa_y_al_eliminar_se_quita(sesiones, tienda, catalogo, recuperador):
    from tests.conftest import _producto

    with sesiones() as s:
        negocio = s.get(Negocio, tienda)
        vestido = next(p for p in negocio.productos if p.nombre.startswith("Vestido"))
        catalogo.guardar_producto(
            s, negocio, _producto("Casaca impermeable", "120", "casacas", "Para lluvia", []),
            vestido.id,
        )  # fmt: skip
        s.commit()
        r = recuperador.recuperar(s, tienda, "casaca para lluvia", "producto", 1, 0.0)
        assert [x.ref_id for x in r] == [vestido.id]

        catalogo.eliminar_producto(s, negocio, vestido.id)
        s.commit()
        quedan = s.scalars(
            select(FragmentoIndexado.ref_id).where(FragmentoIndexado.tipo == "producto")
        ).all()
        assert vestido.id not in quedan and len(quedan) == 2


def test_no_recodifica_si_el_texto_no_cambia(sesiones, tienda):
    class Contador(CodificadorFalso):  # mismo nombre ("falso") que el índice de la tienda
        def __init__(self):
            super().__init__()
            self.llamadas = 0

        def codificar_pasajes(self, textos):
            self.llamadas += 1
            return super().codificar_pasajes(textos)

    contador = Contador()
    indexador = Indexador(contador)
    with sesiones() as s:
        negocio = s.get(Negocio, tienda)
        indexador.reindexar_negocio(s, negocio)
        assert contador.llamadas == 0
        negocio.productos[0].descripcion = "Polo de algodón pima"
        indexador.reindexar_negocio(s, negocio)
        assert contador.llamadas == 1


def test_cada_modelo_de_embeddings_tiene_su_indice(sesiones, tienda):
    class OtroModelo(CodificadorFalso):
        nombre = "otro-modelo"

    with sesiones() as s:
        # Sin indexar con "otro-modelo", ese recuperador no encuentra nada.
        r = RecuperadorVectorial(OtroModelo()).recuperar(s, tienda, "polo", "producto", 5, -1.0)
        assert r == []
        Indexador(OtroModelo()).reindexar_negocio(s, s.get(Negocio, tienda))
        r = RecuperadorVectorial(OtroModelo()).recuperar(s, tienda, "polo", "producto", 5, -1.0)
        assert len(r) == 3
