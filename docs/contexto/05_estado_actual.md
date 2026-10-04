# Estado actual del PMV y siguientes pasos

Documento de traspaso entre sesiones de trabajo. Actualizarlo al cerrar cada sprint. Las
razones de cada decisión están en `04_historial_decisiones.md`.

Última actualización: 4 de octubre de 2026, sprint 3 implementado en la rama `sprint-3`
(pendiente de PR).

## Qué está hecho

| Sprint | Entregado | PR |
|---|---|---|
| 0 | Stack (Python, FastAPI, HTMX, Postgres + pgvector, Docker Compose); configuración versionada en `config/` con huella SHA-256; registro de métricas por respuesta (tiempos por etapa, tokens, costo en S/, modelo, versión); chat web; CI | MillerOVel/tesis#1 |
| 1 | Catálogo multinegocio (producto, variante, imagen, política, tono); RAG de texto con multilingual-E5 y búsqueda exacta en pgvector; precio y stock se leen vigentes al responder; panel mínimo; catálogo ficticio de demostración | MillerOVel/tesis#2 |
| 2 | Componente de visión: foto del cliente → CLIP (imagen contra fotos del catálogo) y descripción con Gemini (buscada con E5), fusionadas con RRF; estrategias `clip`, `descripcion`, `fusion`; interruptor `habilitada` (D3.3); producto desde foto en el panel; precarga de modelos; 38 fotos de catálogo y 9 consultas con imagen de prueba | MillerOVel/tesis#3 |
| 3 | Inicio de sesión y registro abierto en el panel (scrypt, sesiones en la base, CSRF); bot de Telegram (servicio aparte) y API JSON de mensajes; panel en secciones (Productos, Stock, Mi negocio, Probar) con stock rápido, búsqueda, ayudas y diseño para celular; cargador y validación del corpus, partición 20/80 estratificada y corpus sintético; adaptador GPT-4o; arnés de evaluación y selección con variantes | rama `sprint-3` |

Pruebas automatizadas: 167 (SQLite y Postgres con pgvector). No llaman a ninguna API ni
descargan modelos (proveedores y codificadores falsos); `tests/test_e5.py` usa E5 real con
`VENDE_PROBAR_E5=1`.

## Configuración vigente

- Generación y análisis de imagen: `gemini-3.5-flash-lite` (versión `3.5-flash-lite-07-2026`),
  temperatura 0. Provisional hasta la selección con el subconjunto de desarrollo del corpus real.
- Precios verificados: Gemini 3.5 Flash-Lite US$ 0.30 / 2.50 por millón de tokens de entrada /
  salida (nivel de pago); `gpt-4o-2024-11-20` US$ 2.50 / 10.00; `gpt-4o-mini-2024-07-18`
  US$ 0.15 / 0.60. Tipo de cambio SBS venta S/ 3.442 (3 oct 2026). Actualizar antes de medir.
- Recuperación: E5 base, top-k 5, políticas siempre en el contexto.
- Visión: `fusion`, resolución media, CLIP ViT-B/32.
- Evaluación (`config/evaluacion.yaml`): partición 0.2 con semilla 20261004; 5 repeticiones.
- Candidatas para la selección: `config/variantes_seleccion.yaml`.

## Resultados obtenidos hasta ahora (preliminares, no son la evaluación de la tesis)

- Texto: respuestas correctas con stock, variantes agotadas y precio de variante; 1.8–2.4 s en
  el equipo del autor (generación ≈ 95 % del tiempo).
- Imagen (9 consultas, sprint 2): `descripcion` 9/9, `clip` 8/9 (7/9 respuestas correctas),
  `fusion` 9/9. `clip` cuesta la mitad y es más rápida, pero no conoce el color de la foto.
- Arnés con el corpus sintético (10 consultas de desarrollo, 1 repetición, nivel gratuito):
  `fusion` 2.37 s y S/ 0.00225 por respuesta; `clip` 1.77 s y S/ 0.00184; ambas con un
  producto esperado recuperado en 10/10. Se vio una respuesta incorrecta (la talla 36 dorada
  "agotada" en lugar de ofrecer la plateada): la calificación humana debe detectarlas.

## Pendientes abiertos (dependen de Miller)

1. **Corpus real M2** (mínimo 482 consultas, 122 con imagen), anonimizado, con respuestas de
   referencia confirmadas por el dueño y el catálogo de cada negocio cargado en el PMV. Va en
   `datos_locales/corpus/`. Validar con `scripts.corpus validar --catalogo` y particionar una
   sola vez.
2. **Clave de Gemini:** crear una nueva y borrar la expuesta **antes** de activar la
   facturación (con facturación, una clave expuesta genera cargos).
3. **Nivel de pago** de Gemini para la selección, la evaluación y la prueba de carga. No pasar
   el corpus real por el nivel gratuito (según los términos de la API, Google puede usar ese
   contenido; verificar los vigentes).
4. Opcional: `OPENAI_API_KEY` para comparar la familia GPT-4o; sin ella esas variantes se omiten.
5. Fuentes de las fotos de demostración (`datos_demo/fotos/fuentes.csv`).

## Cómo correrlo

```bash
cp .env.example .env            # GEMINI_API_KEY, VENDE_DEMO_CLAVE, TELEGRAM_BOT_TOKEN
docker compose up --build -d    # app, db y bot de Telegram (si hay token)
docker compose exec app python -m scripts.cargar_demo
# Panel: http://localhost:8000/panel (usuario moda-demo, clave VENDE_DEMO_CLAVE)
# Chat:  http://localhost:8000/chat/moda-demo · Telegram: /start al bot
docker compose exec app python -m scripts.evaluar datos_demo/corpus_sintetico/consultas_particionado.csv \
  --variantes config/variantes_seleccion.yaml --solo flash-lite-fusion --repeticiones 1 --pausa 8
```

Pruebas: `uv run pytest` y `uv run ruff check . && uv run ruff format --check .` (ver README).

## Lecciones prácticas

- Cada consulta con foto hace dos llamadas al modelo (análisis + respuesta): en el nivel
  gratuito usar `--pausa` en los scripts.
- El aviso "unauthenticated requests to the HF Hub" es inofensivo (descarga anónima de modelos).
- Las comparaciones de estrategias deben medir una sola ruta a la vez: por eso `clip` no mezcla
  el texto genérico del cliente en la búsqueda.
- Antes de fijar versiones de modelo o precios, verificar la documentación vigente del proveedor.
- En Windows, `git` convierte fines de línea: los CSV del corpus van con `eol=lf`
  (`.gitattributes`) para que las huellas SHA-256 del manifiesto coincidan.
- Una prueba que dependía de cuándo se liberaban objetos de la sesión de SQLAlchemy falló al
  agregar modelos: los precios ahora se redondean a céntimos también en memoria.

## Plan propuesto del sprint 4 (pendiente de confirmar con Miller)

Objetivo: resultados D1 y D3 con el corpus real.

1. **Selección de modelo y estrategia** con el subconjunto de desarrollo real (nivel de pago);
   pasar la ganadora a `config/` y registrar la decisión.
2. **Cálculo de indicadores desde las planillas:** kappa de Cohen entre evaluadores (≥ 0.61),
   lista de desacuerdos para consenso, D3.1, D3.2 y D3.3 (con y sin visión) por repetición,
   con media y desviación estándar; con pruebas de las fórmulas de `02_requisitos_pmv.md`.
3. **Prueba de carga (D1.4):** script con conversaciones simultáneas por la API (canal
   `carga`), que registre tiempos, conversaciones atendidas y consumo; demanda pico L = λ·W con
   datos de M1/M2.
4. **D1.5:** costo por conversación desde el registro y comparación con el costo de atención
   manual (fórmula de `02_requisitos_pmv.md`).
5. **Evaluación final** (una sola vez) con y sin visión, y exportación para el Capítulo IV.
