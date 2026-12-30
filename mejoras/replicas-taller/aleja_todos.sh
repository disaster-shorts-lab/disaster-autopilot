#!/bin/bash
cd /home/claude/work2; export REMOTION_BROWSER_EXECUTABLE=/usr/bin/google-chrome
run(){ python3 aleja.py $1 $2 3 > /tmp/aleja-$2.txt 2>&1; }
(run goose-lawyer 2; run bathtub-yacht 3; run drunk-best-friend 1; run free-birthday-cake 4; run wrong-house-dad 5; echo fin >/tmp/al-a) &
(run dad-real-quick 6; run got-the-ring 7; run mall-paranoia 8; run taxi-horizon 9; run guy-following 10; run cop-game-show 11; echo fin >/tmp/al-c) &
wait
