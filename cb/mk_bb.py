import json, bb_script as s
tl = json.load(open('bb_timeline.json'))
open('bb_data.js', 'w').write('window.DATA=' + json.dumps(dict(tl=tl, C=s.C, STATS={}, ORDER=[], SHOTS={}, GEO={}, ENT={}, JOIN={}, CAP={}), separators=(',', ':')) + ';')
h = open('bday.html').read().replace('bday_data.js', 'bb_data.js').replace('<script src="bday_body.js"></script>', '<script src="bday_body.js"></script><script src="bb_body.js"></script>')
open('bb.html', 'w').write(h)
