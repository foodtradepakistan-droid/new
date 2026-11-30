import json, court_script as s
tl=json.load(open('court_timeline.json'))
shots={}
for l in tl['lines']:
    sid=l['shot'];shots.setdefault(sid,dict(type='title' if sid=='c0_title' else 'court'))
open('court_data.js','w').write('window.DATA='+json.dumps(dict(tl=tl,C=s.C,STATS={},ORDER=[],SHOTS=shots,GEO={},ENT={},JOIN={},CAP={},CARDS=s.CARDS),separators=(',',':'))+';')
