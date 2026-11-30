import json, importlib, ip_script as s
tl=json.load(open('ip_timeline.json'));geo=json.load(open('geo/southasia.json'))
open('ip_data.js','w').write('window.DATA='+json.dumps(dict(tl=tl,C=s.C,STATS={},ORDER=[],SHOTS=s.SHOTS,GEO=geo,ENT={},JOIN={},CAP=s.CAP,KLAT=25,IC=s.IC,PC=s.PC,BC=s.BC,RC=s.RC,KASHMIR=s.KASHMIR,LOCZONE=s.LOCZONE,INDUS=s.INDUS),separators=(',',':'))+';')
