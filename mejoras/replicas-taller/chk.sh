#!/bin/bash
cd /home/claude/disaster-autopilot; export REMOTION_BROWSER_EXECUTABLE=/usr/bin/google-chrome
node cutaway/render/tools/check_sets.mjs --only $(python3 -c "
import json,sys;print(','.join('toon_'+p['name'] for p in json.load(open('cutaway/render/src/kit_places.json'))['places'] if p['name'].startswith('$1')))") 2>&1 | tail -${2:-14} | cut -c1-260
