#!/usr/bin/env bash
# Lanza el render de un episodio en Actions SOLO si las pruebas pasan con el código tal como está ahora (2-12-2026:
# el render del Ralston falló por un cambio en el backlog hecho después de la última pasada de pruebas).
# Uso: scripts/dev/launch_render.sh episodes/<id>.json
set -euo pipefail
ep="$1"
python3 -m pytest cutaway/tests -q -x 2>&1 | tail -3
git diff --quiet && git diff --cached --quiet || { echo "Hay cambios sin commit: súbelos antes de renderizar"; exit 1; }
[ "$(git rev-parse HEAD)" = "$(git rev-parse origin/main 2>/dev/null || echo x)" ] || git push -q origin HEAD:main
gh api -X POST repos/disaster-shorts-lab/disaster-autopilot/actions/workflows/cutaway-render.yml/dispatches -f ref=main -f "inputs[episode]=$ep"
sleep 5; gh run list -R disaster-shorts-lab/disaster-autopilot -w cutaway-render.yml -L 1 --json databaseId,status
