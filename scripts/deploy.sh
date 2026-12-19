#!/usr/bin/env bash
set -euo pipefail

IMAGE="${1:?image with tag required}"
NAME="api"

run() {                       # print instead of execute when DRY_RUN=1
  if [ "${DRY_RUN:-0}" = "1" ]; then echo "[dry-run] $*"; else "$@"; fi
}

PREV="$(docker inspect --format '{{.Config.Image}}' "$NAME" 2>/dev/null || true)"
echo "Previous version: ${PREV:-none}"

run docker pull "$IMAGE"
run docker rm -f "$NAME" || true
run docker run -d --name "$NAME" --restart unless-stopped -p 8000:8000 "$IMAGE"

if [ "${DRY_RUN:-0}" = "1" ]; then
  echo "[dry-run] would health check http://localhost:8000/health"
  echo "[dry-run] on failure would roll back to: ${PREV:-none}"
  exit 0
fi

for i in $(seq 1 20); do
  if curl -fsS http://localhost:8000/health >/dev/null; then
    echo "Healthy: $IMAGE"
    exit 0
  fi
  sleep 2
done

echo "Health check failed" >&2
if [ -n "$PREV" ]; then
  echo "Rolling back to $PREV"
  docker rm -f "$NAME" || true
  docker run -d --name "$NAME" --restart unless-stopped -p 8000:8000 "$PREV"
fi
exit 1
