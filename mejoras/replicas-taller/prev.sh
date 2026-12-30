#!/bin/bash
# prev.sh <episodio> <dir>: vista previa + partes de la hoja
cd /home/claude/disaster-autopilot; export REMOTION_BROWSER_EXECUTABLE=/usr/bin/google-chrome; rm -rf $2
python3 -m cutaway.engine.preview episodes/$1.json --out $2 2>&1 | grep "Revisión\|ERROR\|Error" | cut -c1-300
python3 - $2 <<'P'
import sys,json
from PIL import Image
d=sys.argv[1]; im=Image.open(d+'/sheet.jpg'); w,h=im.size
for i in range((h+2199)//2200): im.crop((0,i*2200,w,min(h,(i+1)*2200))).save(f'{d}/part{i}.jpg',quality=78)
p=json.load(open(d+'/props.json')); print(round(p['total_frames']/p['fps'],1),'s',(h+2199)//2200,'partes')
P
