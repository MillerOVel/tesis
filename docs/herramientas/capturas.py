"""Captura pantallas del PMV en ejecución para las figuras de la tesis.

    uv run --group embeddings python docs/herramientas/capturas.py \
        [--url http://localhost:8000] [--negocio moda-demo]

Requiere la aplicación corriendo (docker compose up) y el usuario de demostración
(VENDE_DEMO_CLAVE en .env). Abre Chrome sin interfaz, inicia sesión con una cookie de sesión
obtenida por la API del panel y guarda las capturas en docs/tesis/figuras/ (modo claro).
Una captura envía una consulta real al asistente, que llama al modelo configurado, y la de la
revisión en lote sube tres fotos de datos_demo/consultas_imagen si no hay fotos pendientes.
La pantalla de Avisos muestra los avisos que haya en el negocio (se generan desde el chat).
"""

import argparse
import asyncio
import base64
import json
import os
import re
import subprocess
import tempfile
import time
from pathlib import Path

import httpx
import websockets

RAIZ = Path(__file__).resolve().parents[2]
SALIDA = RAIZ / "docs" / "tesis" / "figuras"
CHROME = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/usr/bin/google-chrome",
]
PUERTO = 9333


def clave_demo() -> str:
    for linea in (RAIZ / ".env").read_text(encoding="utf-8").splitlines():
        if linea.startswith("VENDE_DEMO_CLAVE="):
            return linea.split("=", 1)[1].strip()
    raise SystemExit("Falta VENDE_DEMO_CLAVE en .env")


class Pestaña:
    def __init__(self, ws):
        self.ws = ws
        self.id = 0

    async def enviar(self, metodo: str, **parametros):
        self.id += 1
        mio = self.id
        await self.ws.send(json.dumps({"id": mio, "method": metodo, "params": parametros}))
        while True:
            mensaje = json.loads(await self.ws.recv())
            if mensaje.get("id") == mio:
                if "error" in mensaje:
                    raise RuntimeError(f"{metodo}: {mensaje['error']}")
                return mensaje.get("result", {})

    async def ir(self, url: str, espera: float = 2.5) -> None:
        await self.enviar("Page.navigate", url=url)
        await asyncio.sleep(espera)

    async def capturar(self, nombre: str) -> None:
        datos = await self.enviar("Page.captureScreenshot", format="png")
        (SALIDA / f"{nombre}.png").write_bytes(base64.b64decode(datos["data"]))
        print(f"  {nombre}.png")

    async def tamaño(self, ancho: int, alto: int, escala: float = 1.25, movil: bool = False):
        await self.enviar(
            "Emulation.setDeviceMetricsOverride",
            width=ancho, height=alto, deviceScaleFactor=escala, mobile=movil,
        )  # fmt: skip


async def capturar(url: str, negocio: str) -> None:
    sesion = httpx.post(
        f"{url}/panel/ingresar",
        data={"usuario": negocio, "clave": clave_demo()},
        follow_redirects=False,
    )
    token = sesion.cookies.get("vende_sesion")
    if not token:
        raise SystemExit("No se pudo iniciar sesión con el usuario de demostración.")
    productos = httpx.get(f"{url}/panel/{negocio}/productos", cookies={"vende_sesion": token}).text
    producto = re.search(rf"/panel/{negocio}/productos/(\d+)", productos).group(1)
    preparar_lote(url, negocio, token)

    ejecutable = next(c for c in CHROME if Path(c).exists())
    perfil = tempfile.mkdtemp(prefix="capturas-")
    chrome = subprocess.Popen(
        [ejecutable, "--headless=new", f"--remote-debugging-port={PUERTO}", "--hide-scrollbars",
         f"--user-data-dir={perfil}", "--no-first-run", "about:blank"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )  # fmt: skip
    try:
        for _ in range(50):
            try:
                paginas = httpx.get(f"http://127.0.0.1:{PUERTO}/json").json()
                pagina = next(p for p in paginas if p["type"] == "page")
                break
            except (httpx.HTTPError, StopIteration):
                time.sleep(0.2)
        async with websockets.connect(pagina["webSocketDebuggerUrl"], max_size=None) as ws:
            t = Pestaña(ws)
            await t.enviar("Page.enable")
            await t.enviar("Network.enable")
            await t.enviar(
                "Emulation.setEmulatedMedia",
                features=[{"name": "prefers-color-scheme", "value": "light"}],
            )
            await t.enviar(
                "Network.setCookie", name="vende_sesion", value=token, domain="localhost",
                path="/panel", httpOnly=True,
            )  # fmt: skip
            await t.tamaño(1366, 860)
            panel = f"{url}/panel/{negocio}"
            for nombre, ruta in [
                ("panel_inicio", ""), ("panel_productos", "/productos"),
                ("panel_producto", f"/productos/{producto}"), ("panel_stock", "/stock"),
                ("panel_negocio", "/negocio"), ("panel_desde_foto", "/productos/desde-foto"),
                ("panel_avisos", "/avisos"), ("panel_revisar", "/productos/revisar"),
            ]:  # fmt: skip
                await t.ir(panel + ruta)
                await t.capturar(nombre)

            # Catálogo web público del negocio (RF10).
            await t.ir(f"{url}/catalogo/{negocio}")
            await t.capturar("catalogo_web")

            # Pantalla de ingreso (sin sesión: otra ruta que no lleva la cookie).
            await t.ir(f"{url}/panel/registro")
            await t.capturar("panel_registro")

            # Chat del cliente con una consulta real.
            await t.tamaño(1100, 760)
            await t.ir(f"{url}/chat/{negocio}?metricas=1")
            await t.enviar(
                "Runtime.evaluate",
                expression=(
                    "const t = document.getElementById('texto');"
                    "t.value = '¿Tienen casacas para la lluvia? ¿Cuánto cuestan?';"
                    "t.dispatchEvent(new Event('input'));"
                    "document.getElementById('redactor').requestSubmit();"
                ),
            )
            await asyncio.sleep(12)
            await t.capturar("chat_cliente")
    finally:
        chrome.terminate()


def preparar_lote(url: str, negocio: str, token: str) -> None:
    """Deja fotos pendientes de revisión para la captura del alta en lote. Si no hay ninguna, sube
    tres fotos de consultas de demostración (el componente multimodal las analiza con el modelo)."""
    cookies = {"vende_sesion": token}
    revisar = httpx.get(f"{url}/panel/{negocio}/productos/revisar", cookies=cookies).text
    if "/descartar" in revisar:
        return
    pagina = httpx.get(f"{url}/panel/{negocio}/productos/desde-foto", cookies=cookies).text
    csrf = re.search(r'name="csrf" value="([^"]+)"', pagina).group(1)
    fotos = [RAIZ / "datos_demo" / "consultas_imagen" / f"{k}.jpg" for k in (1, 2, 3)]
    archivos = [("archivos", (f.name, f.read_bytes(), "image/jpeg")) for f in fotos]
    respuesta = httpx.post(
        f"{url}/panel/{negocio}/productos/desde-fotos", cookies=cookies, files=archivos,
        headers={"x-csrf-token": csrf}, timeout=120,
    )  # fmt: skip
    if respuesta.status_code >= 400:
        raise SystemExit(f"No se pudieron subir las fotos del lote: {respuesta.status_code}")


def recortar_chat() -> None:
    """chat_cliente_recorte.png: columna del chat sin el espacio vacío entre los mensajes y el
    cuadro de texto, con la proporción de las capturas del panel (figura del Capítulo III)."""
    from PIL import Image

    imagen = Image.open(SALIDA / "chat_cliente.png").convert("RGB")
    ancho, alto = imagen.size
    x0, x1, corte, pie = 150, 1225, 606, 70
    recorte = Image.new("RGB", (x1 - x0, corte + pie))
    recorte.paste(imagen.crop((x0, 0, x1, corte)), (0, 0))
    recorte.paste(imagen.crop((x0, alto - pie, x1, alto)), (0, corte))
    recorte.save(SALIDA / "chat_cliente_recorte.png", optimize=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--url", default="http://localhost:8000")
    parser.add_argument("--negocio", default="moda-demo")
    args = parser.parse_args()
    SALIDA.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("NO_PROXY", "localhost,127.0.0.1")
    asyncio.run(capturar(args.url, args.negocio))
    recortar_chat()


if __name__ == "__main__":
    main()
