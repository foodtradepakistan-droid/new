import json, xmas_script as s
tl = json.load(open('xmas_timeline.json'))
open('xmas_data.js', 'w').write('window.DATA=' + json.dumps(dict(tl=tl, C=s.C, STATS={}, ORDER=[], SHOTS={}, GEO={}, ENT={}, JOIN={}, CAP={}), separators=(',', ':')) + ';')
h = open('bday.html').read().replace('bday_data.js', 'xmas_data.js').replace('<script src="bday_body.js"></script>', '<script src="bday_body.js"></script><script src="xmas_body.js"></script>')
open('xmas.html', 'w').write(h)
