#!/bin/bash
cd /home/claude/work2; export REMOTION_BROWSER_EXECUTABLE=/usr/bin/google-chrome
while [ ! -f /tmp/al-a ] || [ ! -f /tmp/al-c ]; do sleep 3; done
for q in "goose-lawyer 2" "bathtub-yacht 3" "drunk-best-friend 1" "free-birthday-cake 4" "wrong-house-dad 5" "dad-real-quick 6" "got-the-ring 7" "mall-paranoia 8" "taxi-horizon 9" "guy-following 10" "cop-game-show 11"; do set -- $q; [ "$(grep -c '^ronda' /tmp/aleja-$2.txt)" -ge 1 ] && ! grep -q Traceback /tmp/aleja-$2.txt || python3 aleja.py $1 $2 3 >/tmp/aleja-$2.txt 2>&1; done; echo fin >/tmp/al-z
