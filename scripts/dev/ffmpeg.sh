#!/usr/bin/env bash
# ffmpeg.sh pide | espera — en GitHub: instala FFmpeg por detrás mientras se bajan los demás paquetes, y espera a que esté antes de usarlo.
# Tardaba de 17 a 35 s en cada máquina sin hacer nada más a la vez (29-12-2026).
set -u; done=/tmp/ffmpeg.listo; log=/tmp/ffmpeg.log
command -v ffmpeg > /dev/null && command -v ffprobe > /dev/null && exit 0
put() { sudo rm -f /var/lib/man-db/auto-update; sudo apt-get update -q && sudo apt-get install -y -q --no-install-recommends ffmpeg; }
if [ "${1:-}" = pide ]; then rm -f $done; (put > $log 2>&1; echo $? > $done) > /dev/null 2>&1 & disown; exit 0; fi
for _ in $(seq 180); do [ -f $done ] && break; sleep 1; done
command -v ffmpeg > /dev/null && exit 0
tail -5 $log 2> /dev/null; put   # si por detrás falló, a la vista y esperando
