# Prototipo navegable del panel

Prototipo de alta fidelidad del panel de configuración (sección 3.3.2 de la tesis): permite
recorrer el flujo completo del microemprendedor sin servidor y sin funcionalidad, con datos de
ejemplo.

- Abrir `index.html` en un navegador (doble clic). La navegación usa enlaces `#pantalla`:
  `#registro`, `#inicio`, `#desde-foto`, `#analizando`, `#propuesta`, `#productos`, `#stock`,
  `#negocio` y `#probar`.
- Usa los mismos estilos, íconos e ilustraciones que el PMV (`app/static/css/` y
  `app/plantillas_comunes/`), por lo que debe abrirse desde el repositorio.
- `plantilla.html` es la fuente; `index.html` se genera con:

  ```bash
  python docs/prototipo/construir.py
  ```

- Con `?captura` en la dirección se oculta el aviso de prototipo y se fuerza el modo claro. Las
  figuras de la tesis se capturaron así con Chrome sin interfaz (ancho de 500 px):

  ```bash
  chrome --headless=new --hide-scrollbars --force-device-scale-factor=1.5 --window-size=500,1000 --virtual-time-budget=4000 --screenshot=docs/tesis/figuras/prototipo_inicio.png "file:///<ruta>/docs/prototipo/index.html?captura#inicio"
  ```
