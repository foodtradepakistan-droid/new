"""Insert extra silence before chosen lines: rebuild PFX_voice.wav + PFX_timeline.json from the original."""
import json, sys, numpy as np, soundfile as sf, os
PFX, extra = sys.argv[1], json.loads(sys.argv[2])  # {"shotprefix_or_index": seconds}
if not os.path.exists(PFX + 'timeline_raw.json'):
    os.rename(PFX + 'timeline.json', PFX + 'timeline_raw.json'); os.rename(PFX + 'voice.wav', PFX + 'voice_raw.wav')
tl = json.load(open(PFX + 'timeline_raw.json')); a, sr = sf.read(PFX + 'voice_raw.wav', dtype='float32')
out = np.zeros(len(a) + sr * 200, np.float32); shift = 0.0; prev_shot = None
for i, l in enumerate(tl['lines']):
    add = 0.0
    for k, v in extra.items():
        if (k.isdigit() and int(k) == i) or (not k.isdigit() and l['shot'] != prev_shot and __import__('re').match(k, l['shot'])):
            add += v
    prev_shot = l['shot']; shift += add
    s0, e0 = int(l['start'] * sr), int(l['end'] * sr)
    seg = a[s0:e0]; ns = int((l['start'] + shift) * sr); out[ns:ns + len(seg)] += seg
    l['start'] = round(l['start'] + shift, 3); l['end'] = round(l['end'] + shift, 3)
    for w in l['words']: w['t'] = round(w['t'] + shift, 3); w['e'] = round(w['e'] + shift, 3)
tl['end'] = round(tl['end'] + shift, 3)
sf.write(PFX + 'voice.wav', out[:int((tl['end'] + 1) * sr)], sr); json.dump(tl, open(PFX + 'timeline.json', 'w'))
print('total shift', shift, 'end', tl['end'])
