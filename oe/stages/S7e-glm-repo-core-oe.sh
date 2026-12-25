#!/bin/sh
# S7e — CORE OE bind from glm substrate repo (model/LLM plane)
set -eu
ECXIOSX_PREFIX="${ECXIOSX_PREFIX:-/opt/ecxiosx}"
LOG_DIR="${ECXIOSX_LOG:-/var/lib/ecxiosx/log}"
mkdir -p "$LOG_DIR" "$ECXIOSX_PREFIX/core" "$ECXIOSX_PREFIX/var-run" "$ECXIOSX_PREFIX/glm" 2>/dev/null || true
TS=$(date -u +%Y-%m-%dT%H:%M:%SZ)
echo "$TS STAGE S7e BEGIN glm-repo-core-oe" | tee -a "$LOG_DIR/boot.log"
for s in traefik authentik-lqhe globexdata-appstack perplexica-xlet; do
  echo "$TS STAGE S7e CORE_STACK=$s substrate=glm" | tee -a "$LOG_DIR/boot.log"
done
printf '%s\n' '{"core_oe_required":true,"substrate":"energycapitalx0/glm","stacks":["traefik","authentik-lqhe","globexdata-appstack","perplexica-xlet"]}' \
  > "$ECXIOSX_PREFIX/var-run/core-oe-glm-repo.json" 2>/dev/null || true
REG_SRC="$(dirname "$0")/../core/CORE-OE-STACKS.json"
if [ -f "$REG_SRC" ]; then
  cp -a "$REG_SRC" "$ECXIOSX_PREFIX/core/CORE-OE-STACKS-GLM.json" 2>/dev/null || true
  cp -a "$REG_SRC" "$ECXIOSX_PREFIX/glm/CORE-OE-STACKS.json" 2>/dev/null || true
fi
echo "$TS STAGE S7e OK" | tee -a "$LOG_DIR/boot.log"
