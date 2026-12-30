#!/bin/bash
cd /home/claude/work2; rm -f /tmp/final.txt
for n in 1 2 3 4 5 6 7 8 9 10 11; do python3 v$n.py >/dev/null; done
for q in "1 drunk-best-friend" "3 bathtub-yacht" "5 wrong-house-dad" "8 mall-paranoia" "4 free-birthday-cake" "6 dad-real-quick" "7 got-the-ring" "9 taxi-horizon" "10 guy-following" "11 cop-game-show" "2 goose-lawyer"; do set -- $q; echo "== $1 $2" >>/tmp/final.txt; ./prev.sh 2026-12-31-$2-01-en /tmp/pv$1 >>/tmp/final.txt 2>&1; done
echo "== chk" >>/tmp/final.txt; for p in gz zq zp mc db zb zc zd ze zf zg; do echo "-- $p" >>/tmp/final.txt; ./chk.sh $p 2>&1 | tail -6 | cut -c1-300 >>/tmp/final.txt; done
echo TODO_OK >>/tmp/final.txt
