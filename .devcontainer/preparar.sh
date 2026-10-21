#!/usr/bin/env bash
# Prepara el entorno de Codespaces: crea .env con los secretos del usuario (GEMINI_API_KEY,
# VENDE_DEMO_CLAVE, TELEGRAM_BOT_TOKEN, OPENAI_API_KEY) e instala uv. Los secretos se
# configuran en GitHub (Settings > Codespaces > Secrets) y llegan como variables de entorno;
# nunca se escriben en el repositorio (.env está en .gitignore).
set -euo pipefail

if [ -f .env ]; then
  echo ".env ya existe; no se modifica."
else
  cp .env.example .env
  for var in GEMINI_API_KEY VENDE_DEMO_CLAVE TELEGRAM_BOT_TOKEN OPENAI_API_KEY; do
    valor="${!var:-}"
    if [ -n "$valor" ]; then
      # Reemplaza la línea "VAR=" del .env sin mostrar el valor en la terminal.
      VALOR="$valor" python3 - "$var" <<'PY'
import os, pathlib, sys
var = sys.argv[1]
ruta = pathlib.Path(".env")
lineas = [f"{var}={os.environ['VALOR']}" if l.startswith(f"{var}=") else l
          for l in ruta.read_text(encoding="utf-8").splitlines()]
ruta.write_text("\n".join(lineas) + "\n", encoding="utf-8")
PY
      echo "$var: tomado de los secretos de Codespaces."
    else
      echo "$var: sin secreto; complétalo en .env si lo necesitas."
    fi
  done
  chmod 600 .env
fi

pip install --quiet --user "uv>=0.8,<0.9"
echo "Listo. Levanta la app con: docker compose up --build"
