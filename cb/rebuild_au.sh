#!/bin/bash
set -e
cd /home/user/new/cb
./build_au.sh
python3 - <<'PY'
import json, subprocess, re
tl=json.load(open('au_timeline.json'));L=tl['lines']
def shot_start(sid):
    idx=[i for i,l in enumerate(L) if l['shot']==sid][0]
    return L[idx-1]['end']+.15 if idx else 0
cut=[(0,shot_start('c1_card')),(shot_start('c5_card'),shot_start('c6_card')),(shot_start('c10_poll'),tl['end'])]
src='Australia_Explained_9x16.mp4';parts=[]
for i,(a,b) in enumerate(cut):
    o=f'seg/au_cut_{i}.mp4';parts.append(o)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',f'{a:.3f}','-i',src,'-t',f'{b-a:.3f}','-af',f'afade=t=in:d=0.05,afade=t=out:st={b-a-0.2:.3f}:d=0.2','-c:v','libx264','-preset','medium','-b:v','7M','-maxrate','8M','-bufsize','16M','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000',o],check=True)
open('seg/au_cut.txt','w').write(''.join(f"file '{p.split('/')[1]}'\n" for p in parts))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','seg/au_cut.txt','-c','copy','-movflags','+faststart','Australia_Flag_Explained_Short_9x16.mp4'],check=True)
from au_script import C
def ts(x):
    ms=int(round(x*1000));h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000);return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
out=[];n=1
for l in L:
    ws=l['words'];pre='' if l['spk']=='n' else f"[{C[l['spk']]['name'].title()}] ";cur=[];first=True
    for w in ws+[None]:
        if w: cur.append(w)
        if cur and (w is None or len(' '.join(x['w'] for x in cur))>38 or w['w'][-1] in '.?!:'):
            out.append(f"{n}\n{ts(cur[0]['t'])} --> {ts(cur[-1]['e']+.15)}\n{pre if first else ''}{' '.join(x['w'] for x in cur)}\n");n+=1;cur=[];first=False
open('Australia_Explained.srt','w').write('\n'.join(out))
names={'c0':"Why is the UK flag on Australia's flag?",'c1':'Ch.1 The first Australians (60,000+ years)','c2':'Ch.2 Dutch explorers & Captain Cook','c3':'Ch.3 The First Fleet & convicts (1788)','c4':'Ch.4 Gold rush & Federation (1901)','c5':'Ch.5 THE FLAG EXPLAINED','c6':'Ch.6 Anzacs & WW2','c7':'Ch.7 The Emu War 🐦','c8':'Ch.8 Modern Australia','c9':'Ch.9 10 mind-blowing facts','c10':'Keep the flag or change it?'}
first={}
for l in L:
    if l['block'] not in first: first[l['block']]=0 if l['block']=='c0' else l['start']-.6
tt=lambda x:f"{int(x)//60}:{int(x)%60:02d}"
ch='\n'.join(f"{tt(t)} {names[b]}" for b,t in first.items())
for kit in ['POSTING_KIT_AUSTRALIA_ALL_PLATFORMS.md','POSTING_KIT_AUSTRALIA.md']:
    k=open(kit).read();k=re.sub(r"0:00 Why is the UK flag on Australia.s flag\?\n(?:\d+:\d\d [^\n]+\n)+",ch+"\n",k)
    dur=tl['end'];k=k.replace('7:20',f"{int(dur)//60}:{int(dur)%60:02d}");open(kit,'w').write(k)
print(ch)
PY
echo ALLDONE
