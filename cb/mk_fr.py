import json, fr_script as s
tl = json.load(open('fr_timeline.json'))
open('fr_data.js', 'w').write('window.DATA=' + json.dumps(dict(tl=tl, C=s.C, STATS={}, ORDER=[], SHOTS={}, GEO={}, ENT={}, JOIN={}, CAP={}), separators=(',', ':')) + ';')
h = open('bday.html').read().replace('bday_data.js', 'fr_data.js').replace('<script src="bday_body.js"></script>', '<script src="bday_body.js"></script><script src="fr_body.js"></script><script src="fr_hq.js"></script>')
open('fr.html', 'w').write(h)
