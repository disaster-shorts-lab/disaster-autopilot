#!/usr/bin/env bash
# Descarga Lemo-Opuscar (99 estilos de película + código de sus cortos) en vendor/lemo-opuscar/, fijado a la versión revisada.
# No se sube al repo (público): sus guías son CC BY-NC y solo se pueden usar para hacer nuestros vídeos, no compartirlas.
# Ver cutaway/engine/opuscar.py. Uso: scripts/dev/fetch_opuscar.sh
set -euo pipefail
cd "$(dirname "$0")/../.."
PIN=$(python3 -c "from cutaway.engine.opuscar import PIN; print(PIN)")
DEST=vendor/lemo-opuscar
if [ ! -d "$DEST/.git" ]; then
  mkdir -p vendor
  git clone --filter=blob:none --no-checkout https://github.com/lemomo-ai/lemo-opuscar "$DEST"
fi
git -C "$DEST" fetch --depth 1 origin "$PIN"
git -C "$DEST" checkout -q "$PIN"
echo "Lemo-Opuscar listo en $DEST ($PIN). Estilos: python -m cutaway.engine.opuscar list"
