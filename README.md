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
- Sprint 2: componente de visión. El cliente puede enviar una foto en el chat; se buscan
  productos parecidos con CLIP (foto contra fotos del catálogo) y con la descripción que genera
  el modelo multimodal, fusionadas con RRF. Interruptor `habilitada` en `config/vision.yaml`
  (D3.3). En el panel, "Agregar desde una foto": la IA propone los datos y el dueño corrige.
- Derivación al dueño: cuando el cliente quiere comprar o necesita a una persona, el agente
  marca su respuesta (prompt `sistema_v4.md`), el cliente recibe el WhatsApp del negocio con su
  código del pedido ya escrito, y el dueño recibe un aviso con el resumen (sección "Avisos" del
  panel y, si lo conecta, su Telegram). Configuración en `derivacion` de `config/agente.yaml`.
- Fotos y catálogo web: el agente marca los productos que presenta (prompt `sistema_v5.md`) y el
  cliente recibe sus fotos (tarjetas en el chat web, álbum en Telegram); si pide el catálogo,
  recibe el enlace a `/catalogo/{slug}`, que se genera con los productos del panel y se puede
  guardar como PDF. Configuración en `catalogo` de `config/agente.yaml`.

## Interfaz

- **Panel** (`/panel`): inicio con indicadores, productos, stock, avisos (con la conversación
  completa de cada uno), mi negocio y probar asistente;
  responsivo, con modo oscuro. Estilos en `app/static/css/vende.css` (tokens de diseño en
  `:root`), comportamiento en `app/static/js/panel.js`.
- **Chat del cliente** (`/chat/{slug}`): `app/static/css/chat.css` y `app/static/js/chat.js`.
- **Catálogo web** (`/catalogo/{slug}`, público): `app/static/css/catalogo.css`.
  Con `?metricas=1` (vista previa del panel) muestra tiempo, tokens y costo de cada respuesta.

## Ejecutar con Docker (recomendado)

```bash
cp .env.example .env        # y escribir tu GEMINI_API_KEY (el .env no se sube al repositorio)
docker compose up --build
```

Las migraciones se aplican solas al arrancar y los modelos E5 y CLIP se cargan antes de
atender al primer cliente (la primera vez se descargan, ~1.7 GB, y quedan en un volumen).
Cargar el catálogo ficticio de demostración (con las fotos de `datos_demo/fotos/`, si existen):

```bash
docker compose exec app python -m scripts.cargar_demo
```

- Panel: <http://localhost:8000/panel> (usuario `moda-demo`, contraseña `VENDE_DEMO_CLAVE` del
  `.env`; sin esa variable, `cargar_demo` no crea la cuenta). Cada negocio nuevo se registra
  en <http://localhost:8000/panel/registro>.
- Chat: <http://localhost:8000/chat/moda-demo> (público: es el canal del cliente)
- Catálogo web: <http://localhost:8000/catalogo/moda-demo> (público)

### Bot de Telegram

Con `TELEGRAM_BOT_TOKEN` en `.env` (token de @BotFather), `docker compose up` inicia también el
servicio `telegram`, que atiende el negocio `TELEGRAM_NEGOCIO` (por defecto `moda-demo`) y
responde por la API de la aplicación. Sin token, el servicio termina sin error. `/start`
empieza una conversación nueva. Registros: `docker compose logs -f telegram`.

Telegram admite un solo lector por token: no levantes el bot en local con el mismo token que usa
el servidor (los dos se quitan los mensajes). Para trabajar en local sin bot:
`docker compose up -d app db`.

El mismo bot envía los avisos al dueño. En el panel, "Avisos → Conectar mi Telegram" genera un
enlace de un solo uso (vence en 30 minutos) que registra el chat del dueño. Los enlaces de los
avisos apuntan a `VENDE_URL_PUBLICA`. Para comprobar con el modelo real que la derivación se
marca solo cuando corresponde: `docker compose exec app python -m scripts.probar_derivacion`;
para las marcas de fotos y de catálogo: `docker compose exec app python -m
scripts.probar_fotos_respuestas`.

Ver las métricas registradas:

```bash
docker compose exec db psql -U vende -c "select t_total_ms, t_recuperacion_ms, t_generacion_ms, tokens_entrada, tokens_salida, costo_pen, modelo, fragmentos_recuperados, resultado from registro_respuesta order by id desc limit 10"
```

## Despliegue en un servidor

Para dejar la plataforma disponible todo el día con HTTPS en un VPS, ver
[`docs/despliegue.md`](docs/despliegue.md) (usa `docker-compose.prod.yml`).

## Ejecutar en GitHub Codespaces (sin Docker en el equipo)

Útil si el equipo no puede correr Docker. El repositorio trae la configuración en
`.devcontainer/`: Python 3.12, uv y Docker dentro de una máquina de 2 núcleos y 8 GB.

1. Una sola vez, guardar los secretos en GitHub (*Settings → Codespaces → Secrets*, con acceso
   a este repositorio): `GEMINI_API_KEY` y `VENDE_DEMO_CLAVE`; opcionales
   `TELEGRAM_BOT_TOKEN` y `OPENAI_API_KEY`. Al crear el codespace, `preparar.sh` escribe el
   `.env` con ellos (sin mostrarlos). Si el codespace ya existía, completar el `.env` a mano.
2. En el repositorio: *Code → Codespaces → Create codespace on main*.
3. En la terminal del codespace, los mismos comandos de Docker:

   ```bash
   docker compose up --build
   docker compose exec app python -m scripts.cargar_demo   # en otra terminal, la primera vez
   ```

4. Abrir el puerto 8000 desde la pestaña *Ports* (dirección `https://…-8000.app.github.dev`) y
   entrar a `/panel` o `/chat/moda-demo`. El puerto es privado: para que otra persona use el
   chat, cambiar su visibilidad a *Public* mientras dure la prueba.

El plan gratuito incluye 120 horas-núcleo y 15 GB-mes de almacenamiento al mes (unas 60 horas
con esta máquina). El codespace se detiene tras 30 minutos sin uso y, mientras no se elimine,
conserva el catálogo, las fotos y los modelos descargados, pero ocupa almacenamiento: detenerlo
al terminar y eliminarlo desde <https://github.com/codespaces> si no se usará por varias semanas.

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

Prueba rápida de las consultas con foto de `datos_demo/consultas_imagen/` (muestra los
productos encontrados y la respuesta de cada una):

```bash
docker compose exec app python -m scripts.probar_fotos --pausa 8          # configuración actual
docker compose exec app python -m scripts.probar_fotos --estrategia clip --pausa 8
docker compose exec app python -m scripts.probar_fotos --sin-vision --pausa 8
```

### Corpus de consultas

El corpus real (M2) va en `datos_locales/corpus/`, que no se sube al repositorio. Mientras se
reúne, `datos_demo/corpus_sintetico/` tiene 60 consultas ficticias para desarrollo.

```bash
uv run python -m scripts.corpus validar datos_demo/corpus_sintetico/consultas.csv --catalogo
uv run python -m scripts.corpus particionar datos_locales/corpus/consultas.csv
```

`validar` revisa el formato y, con `--catalogo`, que los negocios y productos esperados existan
en la base. `particionar` aplica la partición 20/80 estratificada por tipo con la semilla de
`config/evaluacion.yaml` y guarda un manifiesto con las huellas SHA-256; no rehace una partición.

### Arnés de evaluación y selección de modelos

```bash
# Selección con el subconjunto de desarrollo (variantes de config/variantes_seleccion.yaml):
docker compose exec app python -m scripts.evaluar datos_demo/corpus_sintetico/consultas_particionado.csv   --variantes config/variantes_seleccion.yaml --solo flash-lite-fusion flash-lite-clip --pausa 8
# Evaluación final (una sola vez, con la configuración de config/; repetir con --sin-vision --solo-tipo imagen para D3.3):
docker compose exec app python -m scripts.evaluar datos_locales/corpus/consultas_particionado.csv   --particion evaluacion --evaluacion-final
```

Cada consulta se ejecuta 5 veces (`config/evaluacion.yaml`), en conversaciones nuevas. Por
variante se guardan `ejecuciones.csv`, `resumen.json` (tiempo y costo: media, desviación
estándar, mínimo y máximo; acierto de la recuperación por repetición) y una planilla de
calificación por evaluador, en `datos_locales/evaluaciones/` dentro del contenedor
(`docker compose cp app:/srv/datos_locales/evaluaciones .` para copiarlas). Las variantes de
GPT-4o necesitan `OPENAI_API_KEY`; sin ella se omiten.

### Indicadores D3 y prueba de carga (D1.4, D1.5)

```bash
# Tras calificar las planillas de una corrida del arnés (y la corrida sin visión, para D3.3):
uv run python -m scripts.indicadores datos_locales/evaluaciones/<corrida> --sin-vision datos_locales/evaluaciones/<corrida-sin-vision>
# Prueba de carga (nivel de pago de la API); λ, W y el tiempo de atención salen de M1/M2:
docker compose exec app python -m scripts.carga datos_locales/corpus/consultas_particionado.csv   --llegadas-hora 12 --duracion-min 8 --minutos-atencion 6 --infra-pen-mes 40
```

`scripts.indicadores` calcula κ de Cohen y, si hay desacuerdos, genera `desacuerdos.csv` para
resolverlos por consenso (`consenso.csv`); luego D3.1, D3.2 y D3.3 por repetición con media y
desviación estándar. `scripts.carga` sube de nivel de conversaciones simultáneas por escenario
(`config/evaluacion.yaml`) y reporta D1.4, tiempos bajo carga y D1.5.

Para comparar modelos de embeddings (p. ej., `multilingual-e5-small`), cambiar
`modelo_embeddings_texto` en `config/recuperacion.yaml` (o `modelo_embeddings_imagen` en
`config/vision.yaml`) y ejecutar `uv run python -m scripts.reindexar`; cada modelo guarda su
propio índice. La estrategia de visión (`clip`, `descripcion`, `fusion`), la resolución de
imagen y el interruptor se cambian en `config/vision.yaml`.

## Estructura

| Ruta | Contenido |
|---|---|
| `config/` | Configuración versionada: modelo y temperatura, precios por token y tipo de cambio, recuperación (top-k, umbral, políticas, modelo de embeddings), interruptor de visión, prompts. Cambiarla cambia la huella registrada. |
| `app/motor/` | Motor conversacional (RAG), armado del contexto e interfaz `ProveedorLLM` con adaptadores (Gemini, falso). |
| `app/recuperacion/` | Codificadores de texto (E5, falso), indexador (texto y fotos), recuperador vectorial (pgvector) y fusión RRF. |
| `app/vision/` | Componente de visión: análisis de fotos con el modelo multimodal (descripción y propuesta de producto), codificadores de imagen (CLIP, falso) y validación de imágenes. |
| `app/catalogo/`, `app/panel/` | Lógica del catálogo y panel sin código (FastAPI + HTMX). |
| `datos_demo/`, `scripts/` | Catálogo ficticio de demostración y scripts de carga y reindexación. |
| `app/metricas/` | Cronómetro por etapa y cálculo de costo. |
| `app/avisos/` | Derivación al dueño: lectura de la marca del modelo, avisos e interfaz `Notificador` (Telegram en `app/canales/telegram/notificador.py`). |
| `app/canales/web/`, `app/canales/telegram/`, `app/canales/api/` | Chat web (FastAPI + HTMX), bot de Telegram y API de mensajes. |
| `app/datos/`, `migraciones/` | Modelo de datos (SQLAlchemy) y migraciones (Alembic). |
| `tests/` | Pruebas automatizadas. |
