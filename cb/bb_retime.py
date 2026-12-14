"""Pacing for the Basketball Battle: tight gaps + quiz pauses before points + beats after punchlines."""
import json, subprocess, os
raw = 'bb_timeline_raw.json' if os.path.exists('bb_timeline_raw.json') else 'bb_timeline.json'
L = json.load(open(raw))['lines']
d = {"^(r[1-6]|fin|ver)_": 0.35, "^(r[1-7]|fin)_intro": 2.0, "title_card": 0.8, "outro_end": 1.2}
for i, l in enumerate(L):
    k = str(i)
    if l.get('point'): d[k] = d.get(k, 0) + 2.4
    if l.get('gag') in ('dunk', 'fall', 'layup', 'score', 'crown', 'dinner'): d[k] = d.get(k, 0) + 1.2
    if i and L[i - 1].get('punch'): d[k] = d.get(k, 0) + 0.7
subprocess.run(['python3', 'retime.py', 'bb_', json.dumps(d)], check=True)
