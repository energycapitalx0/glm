# ECXIOSX CORE OE — glm repo bind — 20261225

Repo: https://github.com/energycapitalx0/glm
Plane: PRODUCTIZATION-ECXIOSX-ECXIBOT-CORE-OE-GLM-REPO-WIRE-20261225
Floor: /opt/data/ECXIOSX-ECXIBOT-CORE-OE-GLM-REPO-WIRE-20261225

## Role
**glm** = GLM-5.3 Abliterated agent-config / model plane substrate.
**ecxiosx** = Daylight OS · **ecxiosk** = kiosk tools · **ecxi-runbooks** = doctrine.
All bind the same CORE OE stacks on BIGBRO.

## CORE stacks (required)
| Stack | Role | Boot |
|-------|------|------|
| traefik | edge_ingress_tls | 10 |
| authentik-lqhe | identity_sso | 20 |
| globexdata-appstack | content_cms | 30 |
| perplexica-xlet | research_rag_ui | 40 |

## Additive paths in glm
- `estate-bind/ECXIOSX-CORE-OE-GLM-*`
- `oe/core/` · `oe/compose/` · `oe/stages/S7e-*`
- `scripts/glm-core-oe-ensure.sh` · `scripts/glm-core-oe-verify.py`
- `tests/test_glm_core_oe_wire.py` · `CORE-OE.md`

Upstream `configs/` · `examples/` · `scripts/verify.mjs` · `README.md` **not** modified.
No API keys in-repo.

## ECXIBOT
Runtime depends on the same four CORE stacks; glm plane is model-client substrate only.

POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC
