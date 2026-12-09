import json
tl = json.load(open('wd_timeline.json')); C = __import__('wd_script').C
def ts(x): h, m, s = int(x // 3600), int(x % 3600 // 60), x % 60; return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"
out, n = [], 0
for l in tl['lines']:
    who = '' if l['spk'] == 'n' else C[l['spk']]['name'].title().replace('Usa', 'USA') + ': '
    cur = []
    for i, w in enumerate(l['words']):
        cur.append(w)
        if (len(' '.join(x['w'] for x in cur)) > 38 and w['w'][-1] in '.,!?') or len(' '.join(x['w'] for x in cur)) > 52 or i == len(l['words']) - 1:
            out.append([cur[0]['t'], cur[-1]['e'] + .15, who + ' '.join(x['w'] for x in cur)]); cur = []
for i in range(len(out) - 1): out[i][1] = min(out[i][1], out[i + 1][0] - .02)
open('What_If_USA_Died_Every_Country_Reacts.srt', 'w').write('\n'.join(f"{i+1}\n{ts(a)} --> {ts(b)}\n{s}\n" for i, (a, b, s) in enumerate(out)))
for l in tl['lines']:
    if l is [z for z in tl['lines'] if z['shot']==l['shot']][0]:
        s = l['start'] - .8; print(f"{int(s // 60)}:{int(s % 60):02d}", l['text'])
