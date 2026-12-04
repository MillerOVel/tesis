import re
import shutil
from pathlib import Path

import pytest
from pydantic import ValidationError

from app.config import cargar_configuracion

CONFIG = Path(__file__).resolve().parent.parent / "config"


@pytest.fixture
def copia_config(tmp_path):
    destino = tmp_path / "config"
    shutil.copytree(CONFIG, destino)
    return destino


def test_carga_configuracion_del_repositorio():
    c = cargar_configuracion(CONFIG)
    assert c.generacion.temperatura == 0
    assert c.generacion.modelo in c.precios.modelos
    assert c.prompt_sistema
    assert len(c.huella) == 64


def test_huella_estable_si_no_cambia_nada(copia_config):
    assert cargar_configuracion(copia_config).huella == cargar_configuracion(copia_config).huella


def test_huella_cambia_si_cambia_el_prompt(copia_config):
    antes = cargar_configuracion(copia_config).huella
    prompt = copia_config / cargar_configuracion(copia_config).agente.prompt_sistema
    prompt.write_text(prompt.read_text(encoding="utf-8") + "\nSé más breve.", encoding="utf-8")
    assert cargar_configuracion(copia_config).huella != antes


def test_huella_cambia_si_cambia_el_interruptor_de_vision(copia_config):
    antes = cargar_configuracion(copia_config).huella
    ruta = copia_config / "vision.yaml"
    ruta.write_text(
        ruta.read_text(encoding="utf-8").replace("habilitada: true", "habilitada: false"),
        encoding="utf-8",
    )
    c = cargar_configuracion(copia_config)
    assert c.vision.habilitada is False
    assert c.huella != antes


def test_rechaza_temperatura_fuera_de_rango(copia_config):
    ruta = copia_config / "modelos.yaml"
    ruta.write_text(
        ruta.read_text(encoding="utf-8").replace("temperatura: 0", "temperatura: 5"),
        encoding="utf-8",
    )
    with pytest.raises(ValidationError):
        cargar_configuracion(copia_config)


def test_falla_si_el_modelo_no_tiene_precio(copia_config):
    ruta = copia_config / "modelos.yaml"
    texto = ruta.read_text(encoding="utf-8")
    texto = re.sub(r"(?m)^(\s+modelo:) .+$", r"\1 modelo-sin-precio", texto, count=1)
    ruta.write_text(texto, encoding="utf-8")
    with pytest.raises(ValueError, match="sin-precio"):
        cargar_configuracion(copia_config)


def test_huella_incluye_los_prompts_de_vision(copia_config):
    antes = cargar_configuracion(copia_config).huella
    prompt = copia_config / cargar_configuracion(copia_config).vision.prompt_descripcion
    prompt.write_text(prompt.read_text(encoding="utf-8") + "\nSé breve.", encoding="utf-8")
    assert cargar_configuracion(copia_config).huella != antes


def test_huella_no_depende_del_fin_de_linea(copia_config):
    antes = cargar_configuracion(copia_config).huella
    for ruta in copia_config.rglob("*"):
        if ruta.is_file() and ruta.suffix in {".yaml", ".md"}:
            ruta.write_bytes(ruta.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
    assert cargar_configuracion(copia_config).huella == antes
