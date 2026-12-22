#!/bin/bash
cd /home/user/new/cb; N3=${N3:-/tmp/claude-0/s/682309274411/scratchpad/npm3}; cat star/main.js star/thumb_extra.js > star/_t.js; NODE_PATH=$N3/node_modules $N3/node_modules/.bin/esbuild star/_t.js --bundle --minify --outfile=star_thumb.js --log-level=error; rm star/_t.js; sed 's/star_bundle.js/star_thumb.js/' star.html > star_thumb.html
PAGE=star_thumb.html GW=2560 node render3d.js stills 1280 720 1,2,3; i=1; for n in A_WhoTookTheStar B_MamaFollowTheStar C_TheyCanFly; do cp stills/star_$i.jpg Thumb_STAR_$n.jpg; i=$((i+1)); done; rm star_thumb.js star_thumb.html
python3 -c "
from PIL import Image
m=Image.new('RGB',(1920,360));[m.paste(Image.open(f'stills/star_{i+1}.jpg').resize((640,360)),(i*640,0)) for i in range(3)];m.save('/tmp/claude-0/s/682309274411/scratchpad/th.jpg')"
