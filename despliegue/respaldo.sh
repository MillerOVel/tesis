#!/usr/bin/env bash
# Respaldo diario de la base de datos del PMV (catálogo, conversaciones y métricas).
# Guarda un volcado comprimido en ~/respaldos y conserva los últimos 14.
# Uso (cron, todos los días a las 03:30):
#   30 3 * * * /home/vende/tesis/despliegue/respaldo.sh >> /home/vende/respaldos/respaldo.log 2>&1
set -euo pipefail

cd "$(dirname "$0")/.."
destino="$HOME/respaldos"
mkdir -p "$destino"
archivo="$destino/vende-$(date +%F-%H%M).sql.gz"

docker compose -f docker-compose.yml -f docker-compose.prod.yml exec -T db \
  pg_dump -U vende --no-owner vende | gzip > "$archivo"
echo "$(date '+%F %T') respaldo creado: $archivo ($(du -h "$archivo" | cut -f1))"

ls -1t "$destino"/vende-*.sql.gz | tail -n +15 | xargs -r rm --
