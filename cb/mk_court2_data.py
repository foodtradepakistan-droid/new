import json, court2_script as s
tl=json.load(open('court2_timeline.json'))
shots={}
for l in tl['lines']:
    sid=l['shot'];shots.setdefault(sid,dict(type='title' if sid=='c0_title' else 'court'))
open('court2_data.js','w').write('window.DATA='+json.dumps(dict(tl=tl,C=s.C,STATS={},ORDER=[],SHOTS=shots,GEO={},ENT={},JOIN={},CAP={},CARDS=s.CARDS,EP=s.EP),separators=(',',':'))+';')
