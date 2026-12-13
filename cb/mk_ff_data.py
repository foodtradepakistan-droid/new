import json, os, ff_script as s
tl = json.load(open('ff_timeline.json'))
import math
KX = math.cos(math.radians(12))
geo = {}
for k, v in json.load(open('geo/phl.json')).items():
    if '@' in k: continue
    k = k.split(':')[0]
    geo.setdefault(k, []).extend([[round(p[0] / KX, 2), round(-p[1], 2)] for p in r] for r in v)
C = dict(s.C)
for c in s.FLIPPABLE: C[c + '_f'] = dict(s.C[c])
C['irl_m'] = dict(s.C['irl'])
def cen(iso):
    r = max(geo[iso], key=len); xs = [p[0] for p in r]; ys = [p[1] for p in r]
    return [round((min(xs) + max(xs)) / 2, 2), round((min(ys) + max(ys)) / 2, 2)]
for k in geo:
    for r in geo[k]:
        xs = [p[0] for p in r]
        if max(xs) - min(xs) > 180:
            for p in r:
                if p[0] < 0: p[0] += 360
codes = sorted(f[:-4] for f in os.listdir('flags') if f.endswith('.png') and len(f) == 7)
PINS = [[c, c.upper()] for c in codes if c.upper() in geo and c not in ('ger', 'rom', 'irn', 'irq')]
CENT = {iso: cen(iso) for _, iso in PINS}
CENT['USA'] = [-98, 39]; CENT['RUS'] = [95, 61]; CENT['CAN'] = [-105, 57]; CENT['NOR'] = [9, 61]; CENT['FRA'] = [2.5, 46.5]; CENT['CHL'] = [-71, -33]
open('ff_data.js', 'w').write('window.DATA=' + json.dumps(dict(tl=tl, C=C, STATS={}, ORDER=[], SHOTS=s.SHOTS, GEO=geo, ENT={}, JOIN={}, CAP={}, KLAT=12, FLIPPABLE=s.FLIPPABLE, PINS=PINS, CENT=CENT), separators=(',', ':')) + ';')
print(len(PINS), [p[0] for p in PINS])
