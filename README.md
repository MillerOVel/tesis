# vende-pmv

PMV funcional de la tesis "Diseño de una plataforma para la creación de agentes conversacionales
de ventas personalizados con capacidades multimodales para microemprendimientos en redes sociales"
(Miller Obispo, FIIS-UNI, 2026).

- Contexto para Claude Code: `CLAUDE.md` y `docs/contexto/`.
- Tesis: `docs/tesis/`.

## Estado

- Sprint 0: chat web con Gemini y registro, por cada respuesta, de tiempos por etapa, tokens,
  costo en S/, modelo, versión y huella de la configuración (tabla `registro_respuesta`).
- Sprint 1: panel mínimo para cargar el catálogo (productos, variantes, fotos), políticas y
  tono; agente con RAG sobre el catálogo (multilingual-E5 + pgvector).

## Ejecutar con Docker (recomendado)

```bash
cp .env.example .env        # y escribir tu GEMINI_API_KEY (el .env no se sube al repositorio)
docker compose up --build
```

Las migraciones se aplican solas al arrancar. Cargar el catálogo ficticio de demostración
(la primera vez descarga el modelo E5, ~1 GB, que queda en un volumen):

```bash
docker compose exec app python -m scripts.cargar_demo
```

- Panel: <http://localhost:8000/panel/moda-demo>
- Chat: <http://localhost:8000/chat/moda-demo>

Ver las métricas registradas:

```bash
docker compose exec db psql -U vende -c "select t_total_ms, t_recuperacion_ms, t_generacion_ms, tokens_entrada, tokens_salida, costo_pen, modelo, fragmentos_recuperados, resultado from registro_respuesta order by id desc limit 10"
```

## Desarrollo sin Docker

Requiere Python 3.11+, [uv](https://docs.astral.sh/uv/) y un Postgres local.

Requiere Postgres con la extensión pgvector (la forma simple: `docker compose up -d db`).

```bash
uv sync --group embeddings          # incluye sentence-transformers y PyTorch para E5
export DATABASE_URL=postgresql+psycopg://vende:vende@localhost:5432/vende
export GEMINI_API_KEY=...
uv run alembic upgrade head
uv run python -m scripts.cargar_demo
uv run uvicorn app.main:crear_app --factory --reload
```

Pruebas y estilo (no llaman a la API ni descargan E5; usan un proveedor y un codificador falsos
y SQLite en memoria):

```bash
uv run pytest
uv run ruff check . && uv run ruff format --check .
TEST_DATABASE_URL=postgresql+psycopg://vende:vende@localhost:5432/vende_pruebas uv run pytest  # con pgvector
VENDE_PROBAR_E5=1 uv run pytest tests/test_e5.py                                                # E5 real
```

Para comparar modelos de embeddings (p. ej., `multilingual-e5-small`), cambiar
`modelo_embeddings_texto` en `config/recuperacion.yaml` y ejecutar
`uv run python -m scripts.reindexar`; cada modelo guarda su propio índice.

## Estructura

| Ruta | Contenido |
|---|---|
| `config/` | Configuración versionada: modelo y temperatura, precios por token y tipo de cambio, recuperación (top-k, umbral, políticas, modelo de embeddings), interruptor de visión, prompts. Cambiarla cambia la huella registrada. |
| `app/motor/` | Motor conversacional (RAG), armado del contexto e interfaz `ProveedorLLM` con adaptadores (Gemini, falso). |
| `app/recuperacion/` | Codificadores de texto (E5, falso), indexador y recuperador vectorial (pgvector). |
| `app/vision/` | Interfaz del componente de visión (sprint 2). |
| `app/catalogo/`, `app/panel/` | Lógica del catálogo y panel sin código (FastAPI + HTMX). |
| `datos_demo/`, `scripts/` | Catálogo ficticio de demostración y scripts de carga y reindexación. |
| `app/metricas/` | Cronómetro por etapa y cálculo de costo. |
| `app/canales/web/` | Chat web (FastAPI + HTMX). |
| `app/datos/`, `migraciones/` | Modelo de datos (SQLAlchemy) y migraciones (Alembic). |
| `tests/` | Pruebas automatizadas. |
