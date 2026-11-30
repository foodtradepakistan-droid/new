import json, au_script as s
tl=json.load(open('au_timeline.json'));geo=json.load(open('geo/aus.json'))
open('au_data.js','w').write('window.DATA='+json.dumps(dict(tl=tl,C=s.C,STATS={},ORDER=[],SHOTS=s.SHOTS,GEO=geo,ENT={},JOIN={},CAP=s.CAP,KLAT=27,STATES=s.STATES,ROUTE=s.ROUTE,FACTS=s.FACTS),separators=(',',':'))+';')
