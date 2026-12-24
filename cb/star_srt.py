"""star_timeline.json -> English .srt (same timing for 16:9 and 9:16)"""
import json,re
L=json.load(open('star_timeline.json'))['lines'];C=[];J=lambda p:' '.join(x['w'] for x in p)
for l in L:
    pg=[[]]
    for w in l['words']:
        cur=J(pg[-1])
        if pg[-1] and (len(cur)+len(w['w'])>76 or (len(cur)>38 and re.search(r'[.!?…]$',cur))): pg.append([])
        pg[-1].append(w)
    if len(pg)>1 and len(pg[-1])<3 and len(J(pg[-2]+pg[-1]))<=84: x=pg.pop(); pg[-1]+=x
    for i,p in enumerate(pg):
        a=l['start'] if i==0 else p[0]['t']; b=l['end']+.3 if i==len(pg)-1 else pg[i+1][0]['t']-.02
        C.append([a,b,J(p)])
for i in range(len(C)-1): C[i][1]=min(max(C[i][1],C[i][0]+.9),C[i+1][0]-.02)
def f(t): m=round(t*1000);return f"{m//3600000:02d}:{m//60000%60:02d}:{m//1000%60:02d},{m%1000:03d}"
def wrap(s):
    if len(s)<=42:return s
    k=min((i for i,c in enumerate(s) if c==' '),key=lambda i:abs(i-len(s)/2));return s[:k]+'\n'+s[k+1:]
open('The_Christmas_Star_That_Vanished_EN.srt','w',encoding='utf-8').write('\n'.join(f"{i+1}\n{f(a)} --> {f(b)}\n{wrap(s)}\n" for i,(a,b,s) in enumerate(C)))
print(len(C),'cues; short:',[c for c in C if c[1]-c[0]<.5],'last',f(C[-1][1]))
print('text match',' '.join(w['w'] for l in L for w in l['words'])==' '.join(c[2] for c in C),'maxline',max(len(x) for c in C for x in wrap(c[2]).split('\n')))
