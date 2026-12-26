#!/usr/bin/env bash
# Las pruebas del motor en dos velocidades (Luis, 25-12-2026: «hacer las tandas más amplias y solo hacer las pruebas al final»).
#   bash scripts/dev/pruebas.sh            rápidas, entre mejora y mejora: todo menos los 627 sitios (los que han cambiado y uno de cada doce)
#   bash scripts/dev/pruebas.sh todas      una vez, al cerrar la tanda y antes de subir: todo, y además tal como las pasa el canal de Rocco
set -uo pipefail
export TMPDIR="$(mktemp -d)"; trap 'rm -rf "$TMPDIR"' EXIT   # cada prueba dejaba su carpeta en /tmp: en una noche, 34 GB (26-12-2026)
here="$(cd "$(dirname "$0")/../.." && pwd)"; cd "$here"; python3 -c "import xdist" 2>/dev/null || pip install -q --break-system-packages pytest-xdist > /dev/null 2>&1
if [ "${1:-}" = "todas" ]; then
  bash scripts/dev/test_like_rocco.sh "${2:-$here/../orynax}" -n 2 2>&1 | grep -E "^FAILED|^ERROR|passed|failed"; a=${PIPESTATUS[0]}
  python3 -m pytest -q cutaway/tests -p no:cacheprovider -n 2 2>&1 | grep -E "^FAILED|^ERROR|^E  |passed|failed"; exit $(( a + PIPESTATUS[0] ))
fi
PRUEBAS=rapidas python3 -m pytest -q cutaway/tests -p no:cacheprovider -n 2 2>&1 | grep -E "^FAILED|^ERROR|^E  |passed|failed"; exit "${PIPESTATUS[0]}"
