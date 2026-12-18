"""Build naeu.html (North America vs Europe) from battle.html + naeu_overrides.js."""
import re
s = open('battle.html').read()
s = s.split('// =================================================================== THUMBNAILS / COVERS')[0] + '</script></body></html>'
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
R('battle_data.js', 'naeu_data.js')
R("const TA=['chn','ind','jpn','pak'],TF=['nga','egy','zaf','ken'];", "const TA=['usa','can','mex','jam'],TF=['gbr','fra','deu','ita'];")
s = re.sub(r"const NM=\{[^}]*\};", "const NM={usa:'USA',can:'CANADA',mex:'MEXICO',jam:'JAMAICA',gbr:'UK',fra:'FRANCE',deu:'GERMANY',ita:'ITALY',chn:'CHINA',nga:'NIGERIA'};", s)
s = re.sub(r"const RD=\{.*?\};\n", "const RD={1:{a:'jam',b:'deu',nm:'SPEED',ic:'⚡'},2:{a:'mex',b:'ita',nm:'POWER',ic:'💪'},3:{a:'can',b:'fra',nm:'FIREPOWER',ic:'🔥'},4:{a:'usa',b:'gbr',nm:'THE CAPTAINS',ic:'👑'},5:{nm:'FINAL ROUND',ic:'☠️'}};\n", s, flags=re.S)
R("const SCORE=[[S(7),'F'],[S(12),'A'],[S(17),'F'],[S(22),'A']];", "const SCORE=[[S(7),'F'],[S(12),'A'],[S(17),'A'],[S(22),'F']];")
s = re.sub(r"const AFTER=\{[^}]*\};", "", s)
# hook: captains clash
hook = re.search(r"function sHook\(t,sc\)\{.*?\n\}\n", s, flags=re.S).group(0)
h2 = hook.replace("'pak'", "'usa'").replace("'nga'", "'gbr'")
h2 = h2.replace("txt('ASIA',W*.2,y,96,'#ff6a4a',{scale:eB(q),sw:16,rot:-.05});txt('VS',W*.455,y+6,80,", "txt('N. AMERICA',W*.27,y,74,'#ff6a4a',{scale:eB(q),sw:13,rot:-.05});txt('VS',W*.575,y+6,62,")
h2 = h2.replace("txt('AFRICA',W*.74,y,96,", "txt('EUROPE',W*.8,y,82,")
s = s.replace(hook, h2)
# team texts
R("txt('ASIA',70,y+3,58,'#fff',{align:'left',sw:9});txt('AFRICA',W-70,y+3,58,", "txt('N. AMERICA',70,y+3,44,'#fff',{align:'left',sw:8});txt('EUROPE',W-70,y+3,56,")
R("'TEAM ASIA',W*.73", "'TEAM N. AMERICA',W*.73"); R("'TEAM AFRICA',W*.29", "'TEAM EUROPE',W*.29")
R("txt('TEAM ASIA',W/2,H*.27,104,", "txt('TEAM N. AMERICA',W/2,H*.27,fitSize('TEAM N. AMERICA',104,W*.92),")
R("txt('TEAM AFRICA',W/2,H*.8,104,", "txt('TEAM EUROPE',W/2,H*.8,104,")
# final: captains + eagle vs bull
tl = re.search(r"function teamLine\(t,o\)\{.*?function beam\(", s, flags=re.S).group(0)
s = s.replace(tl, tl.replace("'chn'", "TA[0]").replace("'nga'", "TF[0]"))
R("ctx.scale(-1,1);ctx.filter='hue-rotate(-110deg) saturate(1.6) brightness(1.1)';", "ctx.scale(-1,1);")
R("ctx.fillText('🐉',0,0)", "ctx.scale(-1,1);ctx.fillText('🦅',0,0)"); R("ctx.fillText('🦁',0,0)", "ctx.fillText('🐂',0,0)")
R("txt('🐉 DRAGON',W*.3,H*.25,78", "txt('🦅 EAGLE',W*.3,H*.25,78"); R("wt(LN[27],'Dragon')", "wt(LN[27],'Eagle')")
R("txt('LION 🦁',W*.7,H*.35,78", "txt('BULL 🐂',W*.7,H*.35,78"); R("wt(LN[27],'Lion')", "wt(LN[27],'Bull')")
# green -> blue (Europe)
for a, b in [('#1FAF5A', '#2B6CE0'), ('#0b5a2c', '#0d2a6e'), ('#2fd36f', '#4a8dff'), ('#053a1c', '#061a4a'), ('#4dff8a', '#5aa8ff'), ('#5dff9a', '#7ab8ff'),
             ('#1aff6a', '#3a8aff'), ('rgba(31,175,90', 'rgba(43,108,224'), ('#c8ffd8', '#cfe0ff'), ('#10c050', '#1a5ae0'), ('#9dff60', '#9fd0ff'),
             ('#20ff70', '#3a8aff'), ('#6dffa0', '#8ab8ff'), ('#7dffb0', '#9cc8ff')]:
    s = s.replace(a, b)
# SFX events
ev_old = re.search(r"// =================================================================== SFX events\n\(function\(\)\{.*?BG=makeBG\(\);FL=makeFloor\(\);\}\)\(\);", s, flags=re.S).group(0)
ev_new = r"""// =================================================================== SFX events
(function(){
  ev('whoosh',0,1);ev('slam',TC,1.1);ev('boom',TC,.8);ev('thud',TC+.91,.9);ev('cheer',TC+.2,.5);hitAt(TC,48,.8);hitAt(TC+.91,14,.4);
  const l2=LN[2];const t0=wt(l2,'Eight')-.1,t1=wt(l2,'countryballs')+.35;for(let i=0;i<8;i++)ev('pop',t0+i*(t1-t0)/8+.02,.9);
  [0,1,2,3].forEach(i=>ev('tick',wt(l2,'Four')+i*.12,1));ev('ding',wt(l2,'Only'),1);ev('riser',S(3)-.1,.8);
  const l3=LN[3];['North','versus','Europe'].forEach((w,i)=>{ev(i===1?'slam':'hit',wt(l3,w)-.03,1);ev('swoosh',wt(l3,w)-.15,.8)});ev('thunder',wt(l3,'versus'),.7);bolt(wt(l3,'versus'),W*.5);bolt(S(2)+.1,W*.8);
  SC.forEach(s=>{if(s[1]>0)ev('swoosh',s[1]-.1,.6);if(s[0]==='card'){ev('bell',s[1]+.05,1);ev('whoosh',s[1],.8);ev('slam',s[1]+.34,1);hitAt(s[1]+.34,18,.4)}});
  ev('engine',A1-.1,1);ev('go',A1,1);for(let k=0;k<6;k++)ev('whoosh',A1+.2+k*.33,.45);ev('shutter',TF1,1);ev('cheer',S(7)+.2,.8);ev('hit',wt(LN[7],'Germany')-.05,.6);
  ev('riser',A2+.85,.8);ev('rumble',A2+.3,.7);ev('whoosh',A2+.9,.8);ev('slam',A2+1.55,1.1);ev('splat',A2+1.55,1);ev('cheer',S(12)+.1,.8);ev('hit',S(12)-.05,.6);hitAt(A2+1.55,45,.9);hitAt(A2+.35,6,.6);
  ev('fire',A3+.4,1);ev('swoosh',A3+.45,1);ev('whoosh',A3+.6,.6);ev('stick',A3+.95,1);ev('swoosh',A3+1.0,1);ev('slam',A3+1.35,.9);ev('cheer',S(17)+.1,.8);ev('slam',A3+1.42,.6);hitAt(A3+.95,14,.4);hitAt(A3+1.35,28,.6);
  ev('eagle',A4+.05,1);ev('eagle',A4+.5,.7);ev('riser',A4+1.3,.9);ev('whoosh',A4+.9,1);ev('slam',A4+1.3,1.3);ev('boom',A4+1.3,1.2);ev('bong',A4+1.33,1);ev('rumble',A4+1.32,1);ev('cheer',S(22)+.1,.8);ev('hit',wt(LN[22],'Two')-.05,.6);hitAt(A4+1.3,70,1.2);
  ev('charge',S(25)-.05,1);ev('charge',S(26)-.05,1);ev('thunder',S(25)+.05,.6);ev('thunder',S(26)+.05,.6);
  ev('beam',AF,1);ev('slam',AF+.35,1);for(let k=0;k<Math.floor((XP-AF-.4)/.25);k++)hitAt(AF+.35+k*.25,8,.3);ev('riser',XP,1.1);ev('nuke',XP,1.3);hitAt(XP,90,1.5);
  ev('slam',wt(LN[28],'draw')-.05,.7);ev('whoosh',S(29)-.45,.8);ev('thud',S(29)+.05,.9);ev('whoosh',S(30)-.45,.8);ev('thud',S(30)+.05,.9);
  const l=LN[31];ev('pop',wt(l,'North')-.08,1);ev('pop',wt(l,'Europe')-.08,1);ev('ding',wt(l,'follow')-.05,1);
  EV.sort((a,b)=>a.t-b.t);window.EVENTS=EV;window.END=END;
  BG=makeBG();FL=makeFloor();})();"""
s = s.replace(ev_old, ev_new)
s = s.replace('</script></body></html>', open('naeu_overrides.js').read() + '\n</script></body></html>')

# thumbnails: helpers from battle.html (recoloured) + new compositions
th = open('battle.html').read().split('// =================================================================== THUMBNAILS / COVERS')[1].split('window.THUMB=')[0]
for a, b in [('rgba(47,211,111', 'rgba(74,141,255'), ('rgba(5,58,28', 'rgba(6,26,74')]: th = th.replace(a, b)
s = s.replace('</script></body></html>', th + open('naeu_thumbs_code.js').read() + '\n</script></body></html>')
open('naeu.html', 'w').write(s)
print('naeu.html ok', len(s))
