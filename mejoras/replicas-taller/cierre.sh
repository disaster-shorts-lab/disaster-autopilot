#!/bin/bash
cd /home/claude/work2; rm -f /tmp/cierre.txt; while ! grep -q TODO_OK /tmp/final.txt; do sleep 3; done
for q in "1 drunk-best-friend" "4 free-birthday-cake" "5 wrong-house-dad" "10 guy-following"; do set -- $q; ./prev.sh 2026-12-31-$2-01-en /tmp/pv$1 >>/tmp/cierre.txt 2>&1; done
echo "== chk todos" >>/tmp/cierre.txt; for p in zp mc db zf zg zd zq; do ./chk.sh $p 400 2>&1 | grep -v "^ok" | cut -c1-250 >>/tmp/cierre.txt; done
cd /home/claude/disaster-autopilot; cat scripts/dev/pruebas.sh | head -5 >/dev/null; echo "== pruebas" >>/tmp/cierre.txt; bash scripts/dev/pruebas.sh todas >/tmp/pruebas.txt 2>&1; tail -25 /tmp/pruebas.txt >>/tmp/cierre.txt; echo TODO_OK >>/tmp/cierre.txt
