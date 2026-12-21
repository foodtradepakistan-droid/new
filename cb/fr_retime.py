"""Pacing for Welcome to France: quiz pauses, beats after punchlines, rule slams."""
import json, subprocess, os
raw = 'fr_timeline_raw.json' if os.path.exists('fr_timeline_raw.json') else 'fr_timeline.json'
L = json.load(open(raw))['lines']
d = {"^(r[1-9]|end)_": 0.4, "title_card": 0.8, "outro_end": 1.2}
for i, l in enumerate(L):
    k = str(i)
    if l.get('rnd'): d[k] = d.get(k, 0) + 0.8
    if l.get('reveal'): d[k] = d.get(k, 0) + 3.2
    if l.get('gag') in ('faint', 'kick', 'board', 'ship', 'balut'): d[k] = d.get(k, 0) + 0.8
    if i and L[i - 1].get('punch'): d[k] = d.get(k, 0) + 0.7
subprocess.run(['python3', 'retime.py', 'fr_', json.dumps(d)], check=True)
