"""Visual beats that dialogue timing alone would skip."""
import json, os, subprocess
raw = 'star_timeline_raw.json' if os.path.exists('star_timeline_raw.json') else 'star_timeline.json'
L = json.load(open(raw))['lines']; d = {}
beat = {'title_card': 1.2, 'fly_one': 1.0, 'pam_wow': 2.4, 'ceb_beach': .8, 'dav_wow': .8, 'hil_jun': .8, 'lit_map': 2.0, 'lit_plane': 1.6, 'hom_door': 1.4, 'hom_hug': 2.2, 'noc_table': .8, 'noc_ita': 1.5, 'out_end': 2.4, 'noc_star': 1.0, 'hil_cry': .8, 'rac_fly': 1.2, 'dav_truth': 1.0, 'vil_parol': 1.2}
prev = None
for i, l in enumerate(L):
    x = beat.get(l['shot'], .25) if l['shot'] != prev else 0; prev = l['shot']
    if i and L[i - 1].get('punch'): x += .45
    if i and L[i - 1].get('clue'): x += 1.7
    if x: d[str(i)] = round(x, 2)
subprocess.run(['python3', 'retime.py', 'star_', json.dumps(d)], check=True)
