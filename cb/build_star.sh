#!/bin/bash
# The Christmas Star That Vanished (3D). usage: build_star.sh page | audio | render W H GW TAG
set -e
cd /home/user/new/cb
N3=${N3:-/tmp/claude-0/s/682309274411/scratchpad/npm3}
[ -d $N3/node_modules/three ] || (mkdir -p $N3 && cd $N3 && npm init -y >/dev/null && npm i three@0.170.0 esbuild >/dev/null)
python3 star_retime.py
python3 - <<'PY'
import json, star_script as s
ph = json.load(open('geo/phl.json')); tl = json.load(open('star_timeline.json'))
open('star_data.js', 'w').write('window.DATA=' + json.dumps(dict(tl=tl, C=s.C, PH={k: ph[k] for k in ('PHL:L', 'PHL:V', 'PHL:M')}), separators=(',', ':')) + ';')
open('star.html', 'w').write('''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Lilita;src:url(star/fonts/lilita.woff2)}@font-face{font-family:Fred;font-weight:500;src:url(star/fonts/fredoka500.woff2)}@font-face{font-family:Fred;font-weight:600;src:url(star/fonts/fredoka600.woff2)}@font-face{font-family:Fred;font-weight:700;src:url(star/fonts/fredoka700.woff2)}@font-face{font-family:Hand;src:url(star/fonts/hand.woff2)}
html,body{margin:0;background:#000}canvas{display:block}</style><script src="star_data.js"></script></head><body><canvas id="c"></canvas><script src="star_bundle.js"></script></body></html>''')
PY
NODE_PATH=$N3/node_modules $N3/node_modules/.bin/esbuild star/main.js --bundle --minify --outfile=star_bundle.js --log-level=error
[ "$1" == "page" ] && exit 0
node render3d.js info 1920 1080 > star_info.json
if [ "$1" == "audio" ]; then python3 star_audio.py; exit 0; fi
