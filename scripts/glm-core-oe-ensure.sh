#!/bin/sh
# Ensure CORE OE stacks (BIGBRO). Substrate: energycapitalx0/glm
set -eu
echo "GLM-REPO CORE OE ensure BEGIN $(date -u +%Y-%m-%dT%H:%M:%SZ)"
if ! command -v docker >/dev/null 2>&1; then
  echo "docker absent — run on BIGBRO host"
  exit 0
fi
for c in traefik-traefik-1 \
         authentik-lqhe-redis-1 authentik-lqhe-postgresql-1 \
         authentik-lqhe-authentik-worker-1 authentik-lqhe-authentik-server-1 \
         globexdata-appstack-db-1 globexdata-appstack-wp-1 \
         perplexica-xlet-tinyauth-1 perplexica-xlet-perplexica-1; do
  if docker ps -a --format '{{.Names}}' | grep -qx "$c"; then
    docker start "$c" >/dev/null 2>&1 || true
    st=$(docker inspect -f '{{.State.Running}}' "$c" 2>/dev/null || echo false)
    echo "STACK_CONTAINER $c running=$st"
  else
    echo "ABSENT $c"
  fi
done
echo "GLM-REPO CORE OE ensure END $(date -u +%Y-%m-%dT%H:%M:%SZ)"
