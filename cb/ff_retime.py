"""Insert dramatic holds after key lines (no re-synthesis)."""
import json, numpy as np, soundfile as sf
tl = json.load(open('ff_timeline_raw.json')); v, sr = sf.read('ff_voice_raw.wav', dtype='float32')
HOLD = {"Someone flipped every flag in the world": 1.0, "Who am I?!": 0.6, "Click. Flip. Next.": 1.6, "Every single one, hanging": 0.8,
        "very, very serious": 0.8, "Nothing to see here": 0.3, "autumn came early": 0.8, "orange, white, green.": 0.6, "Then who am I": 0.6,
        "nobody knows who is who": 0.8, "keeping my hat": 0.8, "Most people can't even tell": 0.8, "a little stressed": 0.8,
        "It's going to matter": 1.0, "not much order that morning": 0.8, "looks like it's sinking": 0.8,
        "in times of war": 1.2, "had just declared war": 1.0, "had to apologise": 0.6, "help me first": 0.8,
        "who flipped the flags?": 1.3, "has an alibi": 0.8, "From down under.": 1.4, "to look at Australia": 1.6,
        "It was me!": 0.4, "You are.": 0.8, "Peace was restored": 0.8, "who wants karaoke": 1.4, "Australia, no!": 1.2}
shift = 0.0; chunks = []; used = set()
for l in tl['lines']:
    a = v[int(l['start'] * sr):int(l['end'] * sr)].copy()
    for k in ('start', 'end'): l[k] = round(l[k] + shift, 3)
    for w in l['words']: w['t'] = round(w['t'] + shift, 3); w['e'] = round(w['e'] + shift, 3)
    chunks.append((l['start'], a))
    for k, d in HOLD.items():
        if k in l['text']: shift += d; used.add(k)
print('unused holds:', set(HOLD) - used)
tl['end'] = round(tl['end'] + shift, 3)
out = np.zeros(int(tl['end'] * sr) + sr, np.float32)
for s, a in chunks: i = int(s * sr); out[i:i + len(a)] += a
sf.write('ff_voice.wav', out, sr); json.dump(tl, open('ff_timeline.json', 'w')); print('END', tl['end'], 'added', round(shift, 1))
