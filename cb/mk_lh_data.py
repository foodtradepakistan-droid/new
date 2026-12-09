import json, lh_script as s
tl = json.load(open('lh_timeline.json')); geo = json.load(open('geo/phl.json'))
open('lh_data.js', 'w').write('window.DATA=' + json.dumps(dict(tl=tl, C=s.C, STATS={}, ORDER=[], SHOTS=s.SHOTS, GEO=geo, ENT={}, JOIN={}, CAP=s.CAP, KLAT=12, T=s.T, RANK=s.RANK, MANILA=s.MANILA), separators=(',', ':')) + ';')
