import json
open('flip_data.js','w').write('window.DATA='+json.dumps(json.load(open('flip_timeline.json')),separators=(',',':'))+';')
