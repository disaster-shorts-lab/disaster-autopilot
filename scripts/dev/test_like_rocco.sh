#!/usr/bin/env bash
# Pasa los tests del motor TAL COMO los pasa la sincronización de Rocco Raccoon: copia del motor exportada a una copia limpia de su repo,
# sin NORMAS.md ni nada que no viaje, sin node_modules y con SUS episodios. (24-12-2026: un test que leía NORMAS.md paró la copia del motor
# a Rocco; aquí pasaba porque el archivo sí está.) Uso: bash scripts/dev/test_like_rocco.sh [repo de Rocco] [argumentos de pytest]
set -euo pipefail
here="$(cd "$(dirname "$0")/../.." && pwd)"; rocco="${1:-$here/../orynax}"; shift || true
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
git clone -q --depth 1 "file://$(cd "$rocco" && pwd)" "$tmp/r"
python3 "$here/scripts/dev/install_motor.py" "$tmp/r" > /dev/null
cd "$tmp/r/motor" && rm -rf cutaway/render/node_modules && python3 -m pytest cutaway/tests -q -p no:cacheprovider "$@"
