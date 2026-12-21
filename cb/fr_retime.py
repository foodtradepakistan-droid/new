"""Pacing for Welcome to France: quiz pauses, beats after punchlines, rule slams."""
import json, subprocess, os
raw = 'fr_timeline_raw.json' if os.path.exists('fr_timeline_raw.json') else 'fr_timeline.json'
import fr_script
T = json.load(open(raw))
for l in T['lines']:
    if l['text'] in fr_script.PUNCH: l['punch'] = fr_script.PUNCH[l['text']]
json.dump(T, open(raw, 'w'))
L = T['lines']
d = {"^(r[1-9bn]|end)_": 0.6, "title_card": 1.4, "outro_end": 4.0, "end_ph": 1.0}
for i, l in enumerate(L):
    k = str(i)
    if l.get("rnd"): d[k] = d.get(k, 0) + 1.4
    if l.get('reveal'): d[k] = d.get(k, 0) + 3.2
    if l.get('gag') in ('faint', 'kick', 'board', 'ship', 'balut', 'mano', 'kiss'): d[k] = d.get(k, 0) + 0.8
    if i and L[i - 1].get("punch"): d[k] = d.get(k, 0) + 0.9
subprocess.run(['python3', 'retime.py', 'fr_', json.dumps(d)], check=True)
