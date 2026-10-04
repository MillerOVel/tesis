# Estado actual del PMV y siguientes pasos

Documento de traspaso entre sesiones de trabajo (nube → equipo local). Actualizarlo al cerrar
cada sprint. Las razones de cada decisión están en `04_historial_decisiones.md`.

Última actualización: 4 de octubre de 2026, al cerrar el sprint 2.

## Qué está hecho (en `main`)

| Sprint | Entregado | PR |
|---|---|---|
| 0 | Stack (Python, FastAPI, HTMX, Postgres + pgvector, Docker Compose); configuración versionada en `config/` con huella SHA-256; registro de métricas por respuesta (tiempos por etapa, tokens, costo en S/, modelo, versión); chat web; CI | MillerOVel/tesis#1 |
| 1 | Catálogo multinegocio (producto, variante, imagen, política, tono); RAG de texto con multilingual-E5 y búsqueda exacta en pgvector; precio y stock se leen vigentes al responder; panel mínimo; catálogo ficticio de demostración | MillerOVel/tesis#2 |
| 2 | Componente de visión: foto del cliente → CLIP (imagen contra fotos del catálogo) y descripción con Gemini (buscada con E5), fusionadas con RRF; estrategias `clip`, `descripcion`, `fusion`; interruptor `habilitada` (D3.3); producto desde foto en el panel; precarga de modelos; 38 fotos de catálogo y 9 consultas con imagen de prueba | MillerOVel/tesis#3 |

Pruebas automatizadas: 90 (SQLite y Postgres con pgvector). Las pruebas no llaman a la API ni
descargan modelos (proveedor y codificadores falsos); `tests/test_e5.py` usa E5 real con
`VENDE_PROBAR_E5=1`.

## Configuración vigente

- Generación y análisis de imagen: `gemini-3.5-flash-lite` (versión `3.5-flash-lite-07-2026`),
  temperatura 0. Provisional hasta la selección del sprint 3.
- Precios verificados (nivel de pago): US$ 0.30 / 2.50 por millón de tokens de entrada / salida.
  Tipo de cambio SBS venta S/ 3.442 (3 oct 2026). Actualizar antes de cada evaluación.
- Recuperación: E5 base, top-k 5, políticas siempre en el contexto.
- Visión: `fusion`, resolución media (529 tokens por imagen), CLIP ViT-B/32.

## Resultados obtenidos hasta ahora (preliminares, no son la evaluación de la tesis)

- Texto: respuestas correctas con stock, variantes agotadas y precio de variante; 1.8–2.4 s en
  el equipo del autor (generación ≈ 95 % del tiempo).
- Imagen (9 consultas): `descripcion` 9/9, `clip` 8/9 (7/9 respuestas correctas), `fusion` 9/9.
  `clip` cuesta la mitad y es más rápida, pero no conoce el color de la foto.
- Nivel gratuito de la API: picos de latencia (hasta 12.8 s en el análisis de imagen) y error
  429 al encadenar consultas. La evaluación, la selección de modelos y la prueba de carga deben
  correr en el **nivel de pago**.

## Pendientes abiertos

1. Clave de la API de Gemini: la primera clave quedó expuesta en una conversación; crear una
   nueva y borrar la anterior. La clave va solo en `.env` (nunca en el repositorio).
2. Fuentes de las fotos de demostración: completar `datos_demo/fotos/fuentes.csv` (sitio, URL,
   autor, licencia) antes de usarlas en la tesis.
3. Corpus M2 anonimizado (mínimo 482 consultas, 122 con imagen) y su partición 20/80.
4. Habilitar facturación en la API de Gemini (nivel de pago) antes de medir.

## Cómo correrlo

```bash
cp .env.example .env            # GEMINI_API_KEY=...
docker compose up --build -d
docker compose exec app python -m scripts.cargar_demo
# Panel: http://localhost:8000/panel/moda-demo · Chat: http://localhost:8000/chat/moda-demo
docker compose exec app python -m scripts.probar_fotos --pausa 8   # consultas con foto
```

Pruebas: `uv run pytest` y `uv run ruff check . && uv run ruff format --check .` (ver README).

## Lecciones prácticas

- Cada consulta con foto hace dos llamadas al modelo (análisis + respuesta): en el nivel
  gratuito usar `--pausa` en los scripts.
- El aviso "unauthenticated requests to the HF Hub" es inofensivo (descarga anónima de modelos).
- Las comparaciones de estrategias deben medir una sola ruta a la vez: por eso `clip` no mezcla
  el texto genérico del cliente en la búsqueda.
- Antes de fijar versiones de modelo o precios, verificar la documentación vigente del proveedor.

## Plan propuesto del sprint 3 (pendiente de confirmar con Miller)

Objetivo: PMV funcional completo (panel con inicio de sesión, bot de Telegram) y elección de
modelo y estrategia de visión con el subconjunto de desarrollo.

1. **Inicio de sesión del panel**: un usuario por negocio, contraseña con hash, sesión por
   cookie; protección de formularios. Necesario antes de la prueba de usabilidad con M1.
2. **Bot de Telegram**: servicio aparte en Docker Compose (`python-telegram-bot`, sondeo largo);
   texto y foto → `MotorConversacional.responder(canal="telegram")`; una conversación por chat.
   Requiere el token de @BotFather en `.env`.
3. **Panel completo para la prueba de usabilidad (D2)**: revisar que todos los parámetros
   requeridos (catálogo, precios, envío, tono) se configuren sin código (D2.1); edición rápida
   de stock, búsqueda de productos, mensajes de ayuda y diseño para celular.
4. **Corpus y partición**: cargador y validación del formato de `02_requisitos_pmv.md`;
   partición 20/80 estratificada por tipo de consulta con semilla fija (Raschka, 2018), con
   pruebas.
5. **Selección de modelos con el subconjunto de desarrollo**: adaptador para GPT-4o (la tesis
   compara las familias Gemini y GPT-4o); script que corre el subconjunto de desarrollo con
   varias configuraciones (modelo × estrategia de visión × resolución) y reporta acierto de
   recuperación (productos esperados en el top-k), tiempo y costo medios, y exporta una planilla
   para calificar las respuestas. La decisión se registra en el historial.

Insumos que dependen de Miller: corpus de desarrollo (≈ 97 consultas anonimizadas), token del bot
de Telegram, facturación de Gemini activa y, si se compara GPT-4o, una clave de OpenAI.
