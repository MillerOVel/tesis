FROM python:3.12-slim

RUN pip install --no-cache-dir "uv>=0.8,<0.9"
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PROJECT_ENVIRONMENT=/opt/venv \
    PATH="/opt/venv/bin:$PATH" PYTHONUNBUFFERED=1

WORKDIR /srv
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

# Embeddings (multilingual-E5 y CLIP): PyTorch solo para CPU, sin las librerías CUDA (~4 GB menos).
# Versiones alineadas con uv.lock (grupo "embeddings").
ARG TORCH_VERSION=2.14.1
ARG SENTENCE_TRANSFORMERS_VERSION=6.1.0
ARG PILLOW_VERSION=12.3.0
RUN uv pip install --python /opt/venv/bin/python \
        --index-url https://download.pytorch.org/whl/cpu "torch==${TORCH_VERSION}" \
 && uv pip install --python /opt/venv/bin/python \
        "sentence-transformers==${SENTENCE_TRANSFORMERS_VERSION}" "pillow==${PILLOW_VERSION}"
# Los modelos (E5 y CLIP) se descargan al primer arranque y se guardan en un volumen.
ENV HF_HOME=/cache/huggingface VENDE_MEDIOS_DIR=/datos/medios

COPY alembic.ini ./
COPY migraciones ./migraciones
COPY config ./config
COPY datos_demo ./datos_demo
COPY scripts ./scripts
COPY app ./app

EXPOSE 8000
CMD ["sh", "-c", "alembic upgrade head && uvicorn app.main:crear_app --factory --host 0.0.0.0 --port 8000"]
