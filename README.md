# vende-pmv

PMV funcional de la tesis "Diseño de una plataforma para la creación de agentes conversacionales
de ventas personalizados con capacidades multimodales para microemprendimientos en redes sociales"
(Miller Obispo, FIIS-UNI, 2026).

- Contexto para Claude Code: `CLAUDE.md` y `docs/contexto/`.
- Tesis: `docs/tesis/`.

## Estado

Sprint 0: chat web que responde con Gemini y registra, por cada respuesta, tiempos por etapa,
tokens, costo en S/, modelo, versión y huella de la configuración (tabla `registro_respuesta`).

## Ejecutar con Docker (recomendado)

```bash
cp .env.example .env        # y escribir tu GEMINI_API_KEY (el .env no se sube al repositorio)
docker compose up --build
```

Abrir <http://localhost:8000>. Las migraciones se aplican solas al arrancar.

Ver las métricas registradas:

```bash
docker compose exec db psql -U vende -c "select t_total_ms, t_generacion_ms, tokens_entrada, tokens_salida, costo_pen, modelo, resultado from registro_respuesta order by id desc limit 10"
```

## Desarrollo sin Docker

Requiere Python 3.11+, [uv](https://docs.astral.sh/uv/) y un Postgres local.

```bash
uv sync
export DATABASE_URL=postgresql+psycopg://vende:vende@localhost:5432/vende
export GEMINI_API_KEY=...
uv run alembic upgrade head
uv run uvicorn app.main:crear_app --factory --reload
```

Pruebas y estilo (no llaman a la API; usan un proveedor falso y SQLite en memoria):

```bash
uv run pytest
uv run ruff check . && uv run ruff format --check .
```

## Estructura

| Ruta | Contenido |
|---|---|
| `config/` | Configuración versionada: modelo y temperatura, precios por token y tipo de cambio, recuperación, interruptor de visión, prompts. Cambiarla cambia la huella registrada. |
| `app/motor/` | Motor conversacional e interfaz `ProveedorLLM` con adaptadores (Gemini, falso). |
| `app/recuperacion/`, `app/vision/` | Interfaces de recuperación (sprint 1) y visión (sprint 2). |
| `app/metricas/` | Cronómetro por etapa y cálculo de costo. |
| `app/canales/web/` | Chat web (FastAPI + HTMX). |
| `app/datos/`, `migraciones/` | Modelo de datos (SQLAlchemy) y migraciones (Alembic). |
| `tests/` | Pruebas automatizadas. |
