import json
from script import C, STATS, ORDER
tl=json.load(open('timeline.json'))
open('data.js','w').write('window.DATA='+json.dumps(dict(tl=tl,C=C,STATS=STATS,ORDER=ORDER))+';')
