from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select

from app.catalogo.servicio import ErrorValidacion
from app.cuentas import servicio as cuentas
from app.datos.modelos import Negocio, SesionPanel, Usuario
from app.main import crear_app
from app.motor.falso import ProveedorFalso
from tests.test_web import CLAVE, PNG, ingresar, token_csrf


# Contraseñas ------------------------------------------------------------------------------
def test_hash_de_clave():
    guardada = cuentas.hashear_clave("mi clave secreta")
    assert guardada.startswith("scrypt$") and "mi clave secreta" not in guardada
    assert cuentas.verificar_clave("mi clave secreta", guardada)
    assert not cuentas.verificar_clave("otra clave", guardada)
    # Misma clave, otra sal: hashes distintos.
    assert cuentas.hashear_clave("mi clave secreta") != guardada


@pytest.mark.parametrize("guardada", ["", "texto-plano", "bcrypt$1$2$3$x$y", "scrypt$a$b$c$d$e"])
def test_hash_malformado_no_valida(guardada):
    assert not cuentas.verificar_clave("x", guardada)


# Registro ---------------------------------------------------------------------------------
def test_registro_crea_negocio_y_cuenta(sesiones, catalogo):
    with sesiones() as s:
        cuenta = cuentas.registrar(s, catalogo, "Calzado Lima", " Ana@Correo.PE ", CLAVE, CLAVE)
        s.commit()
        assert cuenta.usuario == "ana@correo.pe" and cuenta.negocio.slug == "calzado-lima"
        assert cuentas.autenticar(s, "ANA@correo.pe", CLAVE) is not None
        assert cuentas.autenticar(s, "ana@correo.pe", "incorrecta") is None
        assert cuentas.autenticar(s, "nadie", CLAVE) is None


@pytest.mark.parametrize(
    ("usuario", "clave", "confirmacion", "mensaje"),
    [
        ("ab", CLAVE, CLAVE, "3 a 60 caracteres"),
        ("con espacio", CLAVE, CLAVE, "3 a 60 caracteres"),
        ("ana", "corta", "corta", "al menos 8"),
        ("ana", CLAVE, CLAVE + "x", "no coinciden"),
    ],
)
def test_registro_valida_credenciales(sesiones, catalogo, usuario, clave, confirmacion, mensaje):
    with sesiones() as s, pytest.raises(ErrorValidacion, match=mensaje):
        cuentas.registrar(s, catalogo, "Tienda", usuario, clave, confirmacion)


def test_usuario_repetido(sesiones, catalogo):
    with sesiones() as s:
        cuentas.registrar(s, catalogo, "Tienda A", "ana", CLAVE, CLAVE)
        s.commit()
        with pytest.raises(ErrorValidacion, match="ya está registrado"):
            cuentas.registrar(s, catalogo, "Tienda B", "ANA", CLAVE, CLAVE)


def test_slug_reservado(sesiones, catalogo):
    with sesiones() as s:
        assert catalogo.crear_negocio(s, "Registro").slug == "registro-2"
        assert catalogo.crear_negocio(s, "Ingresar").slug == "ingresar-2"


# Panel con sesión -------------------------------------------------------------------------
@pytest.fixture
def cliente(config, sesiones, codificador, tmp_path):
    return TestClient(crear_app(config, ProveedorFalso(), sesiones, codificador, tmp_path))


@pytest.fixture
def dos_negocios(sesiones, catalogo):
    with sesiones() as s:
        for nombre, usuario in [("Tienda A", "ana"), ("Tienda B", "beto")]:
            cuentas.registrar(s, catalogo, nombre, usuario, CLAVE, CLAVE)
        s.commit()


def test_panel_sin_sesion_redirige_al_ingreso(cliente, dos_negocios):
    for metodo, url in [("get", "/panel"), ("get", "/panel/tienda-a"),
                        ("post", "/panel/tienda-a/tono")]:  # fmt: skip
        r = getattr(cliente, metodo)(url, follow_redirects=False)
        assert r.status_code == 303 and r.headers["location"] == "/panel/ingresar", url
    assert "Ingresa a tu panel" in cliente.get("/panel/tienda-a").text


def test_ingreso_incorrecto(cliente, dos_negocios):
    r = cliente.post("/panel/ingresar", data={"usuario": "ana", "clave": "incorrecta"})
    assert r.status_code == 401 and "incorrectos" in r.text and 'value="ana"' in r.text
    assert "vende_sesion" not in r.cookies


def test_cookie_de_sesion(cliente, sesiones, dos_negocios):
    r = cliente.post(
        "/panel/ingresar", data={"usuario": "ana", "clave": CLAVE}, follow_redirects=False
    )
    assert r.status_code == 303 and r.headers["location"] == "/panel/tienda-a"
    cookie = r.headers["set-cookie"].lower()
    assert "httponly" in cookie and "samesite=lax" in cookie and "path=/panel" in cookie
    token = r.cookies["vende_sesion"]
    with sesiones() as s:
        # La base guarda el hash del token, no el token.
        assert s.scalar(select(SesionPanel.token_hash)) != token


def test_no_entra_al_negocio_de_otro(cliente, dos_negocios):
    ingresar(cliente, "ana")
    assert cliente.get("/panel/tienda-a").status_code == 200
    assert cliente.get("/panel/tienda-b").status_code == 404
    assert cliente.post("/panel/tienda-b/tono", data={"tono": "x"}).status_code == 404
    assert cliente.get("/panel", follow_redirects=False).headers["location"] == "/panel/tienda-a"


def test_post_sin_token_csrf_es_rechazado(cliente, sesiones, dos_negocios):
    ingresar(cliente, "ana")
    token = cliente.headers.pop("X-CSRF-Token")
    r = cliente.post("/panel/tienda-a/tono", data={"tono": "intruso"})
    assert r.status_code == 403
    r = cliente.post("/panel/tienda-a/tono", data={"tono": "intruso", "csrf": "otro"})
    assert r.status_code == 403
    # Con el token en el formulario (como lo envía el navegador) sí guarda.
    r = cliente.post("/panel/tienda-a/tono", data={"tono": "cercano", "csrf": token})
    assert r.status_code == 200
    with sesiones() as s:
        assert s.scalar(select(Negocio.tono).where(Negocio.slug == "tienda-a")) == "cercano"


def test_token_csrf_en_formulario_con_archivo(cliente, dos_negocios):
    ingresar(cliente, "ana")
    token = cliente.headers.pop("X-CSRF-Token")
    r = cliente.post(
        "/panel/tienda-a/productos/desde-foto",
        data={"csrf": token},
        files={"archivo": ("p.png", PNG + b"\x01" * 100, "image/png")},
    )
    assert r.status_code == 200 and "La IA propuso" in r.text


def test_salir_cierra_la_sesion(cliente, sesiones, dos_negocios):
    ingresar(cliente, "ana")
    token = cliente.cookies["vende_sesion"]
    r = cliente.post("/panel/salir", follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"] == "/panel/ingresar"
    with sesiones() as s:
        assert s.scalar(select(func.count()).select_from(SesionPanel)) == 0
    # El token anterior ya no sirve aunque alguien lo haya copiado.
    cliente.cookies.set("vende_sesion", token, path="/panel")
    assert cliente.get("/panel/tienda-a", follow_redirects=False).status_code == 303


def test_sesion_vencida(cliente, sesiones, dos_negocios):
    ingresar(cliente, "ana")
    with sesiones() as s:
        abierta = s.scalars(select(SesionPanel)).one()
        abierta.expira_en = datetime.now(UTC) - timedelta(minutes=1)
        s.commit()
    assert cliente.get("/panel/tienda-a", follow_redirects=False).status_code == 303


def test_registro_desde_el_panel(cliente, sesiones):
    pagina = cliente.get("/panel/registro")
    assert pagina.status_code == 200 and "Crear cuenta" in pagina.text
    datos = {"nombre": "Bisutería Sol", "usuario": "sol", "clave": CLAVE, "confirmacion": "otra"}
    r = cliente.post("/panel/registro", data=datos)
    assert r.status_code == 422 and "no coinciden" in r.text and 'value="sol"' in r.text
    with sesiones() as s:
        # El negocio no queda creado a medias.
        assert s.scalar(select(func.count()).select_from(Negocio)) == 0

    datos["confirmacion"] = CLAVE
    r = cliente.post("/panel/registro", data=datos)
    assert r.status_code == 200 and "Bisutería Sol" in r.text and token_csrf(r.text)
    with sesiones() as s:
        assert s.scalar(select(Usuario.usuario)) == "sol"
