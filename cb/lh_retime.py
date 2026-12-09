import json, numpy as np, soundfile as sf
tl = json.load(open('lh_timeline_raw.json')); v, sr = sf.read('lh_voice_raw.wav', dtype='float32')
EX = 1.5; shift = 0.0; prev = None; chunks = []
for l in tl['lines']:
    if prev and prev.get('verdict'): shift += EX
    a = v[int(l['start'] * sr):int(l['end'] * sr)].copy()
    for k in ('start', 'end'): l[k] = round(l[k] + shift, 3)
    for w in l['words']: w['t'] = round(w['t'] + shift, 3); w['e'] = round(w['e'] + shift, 3)
    chunks.append((l['start'], a)); prev = l
tl['end'] = round(tl['end'] + shift, 3)
out = np.zeros(int(tl['end'] * sr) + sr, np.float32)
for s, a in chunks: i = int(s * sr); out[i:i + len(a)] += a
sf.write('lh_voice.wav', out, sr); json.dump(tl, open('lh_timeline.json', 'w')); print('END', tl['end'])
