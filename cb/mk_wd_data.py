import json, wd_script as s
tl = json.load(open('wd_timeline.json'))
open('wd_data.js', 'w').write('window.DATA=' + json.dumps(dict(tl=tl, C=s.C, STATS={}, ORDER=[], SHOTS=s.SHOTS, GEO={}, ENT={}, JOIN={}, CAP={}, KLAT=12), separators=(',', ':')) + ';')
