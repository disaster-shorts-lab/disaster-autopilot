#!/bin/bash
# st.sh <dir> 'bg:t,t;bg:t' -> /tmp/st_sheet.jpg
python3 - "$1" "$2" <<'P'
import json,sys
p=json.load(open(sys.argv[1]+'/props.json')); fps=p['fps']; W={a.split(':')[0]:[float(x) for x in a.split(':')[1].split(',')] for a in sys.argv[2].split(';')}
fr=[]
for s in p['scenes']:
    for b in s['visual']['beats']:
        for t in W.get(b['bg'].replace('toon_',''),[]): fr.append(int(s['start']+(b['at']+t)*fps))
open('/tmp/fr.txt','w').write(','.join(map(str,fr)))
P
cd /home/claude/disaster-autopilot/cutaway/render; export REMOTION_BROWSER_EXECUTABLE=/usr/bin/google-chrome; rm -rf /tmp/st; node tools/stills.mjs $1/props.json /tmp/st $(cat /tmp/fr.txt) 2>&1 | tail -1 | cut -c1-80
python3 - <<'P'
import glob
from PIL import Image
f=sorted(glob.glob('/tmp/st/*')); c=min(9,len(f)); s=Image.new('RGB',(c*270,480*((len(f)+c-1)//c)))
for i,x in enumerate(f): s.paste(Image.open(x).convert('RGB').resize((270,480)),((i%c)*270,(i//c)*480))
s.save('/tmp/st_sheet.jpg',quality=80)
P
