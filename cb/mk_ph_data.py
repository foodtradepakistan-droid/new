import json, ph_script as s
tl=json.load(open('ph_timeline.json'));geo=json.load(open('geo/phl.json'))
open('ph_data.js','w').write('window.DATA='+json.dumps(dict(tl=tl,C=s.C,STATS={},ORDER=[],SHOTS=s.SHOTS,GEO=geo,ENT={},JOIN={},CAP=s.CAP,KLAT=12,ROUTE=s.ROUTE,GALLEON=s.GALLEON,FACTS=s.FACTS),separators=(',',':'))+';')
