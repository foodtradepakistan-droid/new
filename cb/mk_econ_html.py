s=open('index.html').read()
def rep(a,b,cnt=1):
    global s
    assert a in s, 'MISSING: '+a[:90]
    s=s.replace(a,b,cnt)
rep("pak:['#01411C','#ffffff']};","pak:['#01411C','#ffffff'],deu:['#DD0000','#FFCE00'],bra:['#009C3B','#FFDF00'],aus:['#012169','#E4002B'],phl:['#0038A8','#CE1126'],lie:['#002B7F','#CE1126']};")
rep('<script src="data.js"></script>','<script>window.THEME="econ";window.PLABEL="GDP 2026";</script>\n<script src="econ_data.js"></script>')
# flags for per-capita chart
rep("window.READY=()=>","(DATA.PERCAP||[]).forEach(([c])=>{if(!IMG['flag_'+c])load('flag_'+c,`flags/${c}.png`)});\nwindow.READY=()=>")
# ---- icons
ICONS=r"""
 else if(k==='person'){ctx.beginPath();ctx.arc(0,-18,16,0,7);ctx.fill();ctx.beginPath();ctx.moveTo(-30,30);ctx.quadraticCurveTo(-30,2,0,2);ctx.quadraticCurveTo(30,2,30,30);ctx.fill()}
 else if(k==='growth'){ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(-40,-40);ctx.lineTo(-40,38);ctx.lineTo(44,38);ctx.stroke();ctx.lineWidth=9;ctx.beginPath();ctx.moveTo(-30,24);ctx.lineTo(-10,4);ctx.lineTo(6,14);ctx.lineTo(32,-22);ctx.stroke();poly([[40,-34],[18,-28],[36,-10]])}
 else if(k==='factory'){poly([[-46,40],[-46,-6],[-26,-20],[-26,-6],[-6,-20],[-6,-6],[14,-20],[14,-6],[46,-6],[46,40]]);ctx.fillRect(26,-40,12,36);ctx.globalAlpha=.6;[[32,-50,8],[40,-62,10],[50,-74,12]].forEach(([a,b,r])=>{ctx.beginPath();ctx.arc(a+Math.sin(t*2)*3,b,r,0,7);ctx.fill()});ctx.globalAlpha=1}
 else if(k==='car'){poly([[-50,10],[-44,-6],[-22,-10],[-8,-26],[22,-26],[36,-10],[50,-6],[50,10]]);ctx.fillStyle='#000';ctx.globalAlpha=.55;[-28,28].forEach(x=>{ctx.beginPath();ctx.arc(x,12,11,0,7);ctx.fill()});ctx.globalAlpha=1}
 else if(k==='flame'){const f=1+.06*Math.sin(t*12);ctx.scale(f,1/f);ctx.beginPath();ctx.moveTo(0,-46);ctx.bezierCurveTo(28,-14,36,6,30,22);ctx.arc(0,18,30,.2,Math.PI-.2);ctx.bezierCurveTo(-36,6,-22,-10,-10,-22);ctx.bezierCurveTo(-8,-8,4,-6,0,-46);ctx.fill()}
 else if(k==='plane'){rr(-48,-6,96,14,7,col);poly([[30,-4],[48,-2],[44,4]]);poly([[-44,-4],[-34,-4],[-46,-26],[-52,-26]]);poly([[-8,0],[10,0],[-12,28],[-22,28]]);poly([[-6,-2],[8,-2],[-8,-18],[-14,-18]])}
 else if(k==='bank'){poly([[-48,-14],[0,-42],[48,-14]]);ctx.fillRect(-46,32,92,10);for(let i=0;i<5;i++)ctx.fillRect(-40+i*19,-10,9,40)}
 else if(k==='coffee'){rr(-30,-14,52,50,10,col);ctx.lineWidth=7;ctx.beginPath();ctx.arc(26,8,13,-1.4,1.4);ctx.stroke();ctx.lineWidth=5;ctx.globalAlpha=.7;[-16,-2,12].forEach((x,i)=>{ctx.beginPath();ctx.moveTo(x,-22);ctx.bezierCurveTo(x+8,-30,x-8,-38,x+Math.sin(t*3+i)*4,-48);ctx.stroke()});ctx.globalAlpha=1}
 else if(k==='pickaxe'){ctx.lineWidth=9;ctx.beginPath();ctx.moveTo(-30,40);ctx.lineTo(24,-24);ctx.stroke();ctx.beginPath();ctx.moveTo(-14,-40);ctx.quadraticCurveTo(28,-40,46,-4);ctx.lineWidth=11;ctx.stroke()}
 else if(k==='cargo'){poly([[-54,0],[54,0],[44,16],[-46,16]]);const cs=['#c0392b','#2980b9','#27ae60','#f39c12'];for(let r=0;r<2;r++)for(let i=0;i<7;i++){ctx.fillStyle=col==='#05080d'?col:cs[(i+r)%4];ctx.fillRect(-40+i*11,-10-r*9,10,8)}ctx.fillStyle=col;poly([[34,0],[46,0],[44,-20],[36,-20]])}
 else if(k==='truck'){rr(-50,-24,64,34,4,col);poly([[16,-14],[36,-14],[48,0],[48,10],[16,10]]);ctx.fillStyle='#000';ctx.globalAlpha=.55;[-36,-16,32].forEach(x=>{ctx.beginPath();ctx.arc(x,13,8,0,7);ctx.fill()});ctx.globalAlpha=1}
 else if(k==='crop'){ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(0,44);ctx.lineTo(0,-40);ctx.stroke();for(let i=0;i<5;i++){[-1,1].forEach(sd=>{ctx.beginPath();ctx.ellipse(sd*9,-30+i*13,7,12,sd*.5,0,7);ctx.fill()})}}
 else if(k==='shop'){rr(-36,-16,72,58,8,col);ctx.lineWidth=7;ctx.beginPath();ctx.arc(0,-16,18,Math.PI,0);ctx.stroke()}
 else if(k==='chip'){rr(-28,-28,56,56,8,col);ctx.lineWidth=5;for(let i=-2;i<=2;i++){[[i*11,-30,i*11,-44],[i*11,30,i*11,44],[-30,i*11,-44,i*11],[30,i*11,44,i*11]].forEach(([a,b,c_,d])=>{ctx.beginPath();ctx.moveTo(a,b);ctx.lineTo(c_,d);ctx.stroke()})}ctx.fillStyle='#000';ctx.globalAlpha=.4;ctx.fillRect(-14,-14,28,28);ctx.globalAlpha=1}
"""
a=s.index(" else if(k==='road')");b=s.index('\n',a)
s=s[:b]+ICONS+s[b:]
# ---- econ env pieces
ENVX=r"""
function coinsFloat(t,gy){ctx.save();for(let i=0;i<16;i++){const sp=.03+rnd(i*4.4)*.05;const y=gy-((t*sp+rnd(i*2.7))%1)*gy*1.05;const x=W*rnd(i*9.3)+Math.sin(t+i)*20;const r=(V?12:14)+10*rnd(i*1.1);const w=Math.abs(Math.cos(t*2+i));
  ctx.globalAlpha=.55;ctx.fillStyle='#e9b52f';ctx.strokeStyle='#8a6410';ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(x,y,r*Math.max(.15,w),r,0,0,7);ctx.fill();ctx.stroke();if(w>.5){ctx.fillStyle='#8a6410';ctx.font=`${r*1.2}px B`;ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText('$',x,y+1)}}ctx.restore()}
function planes(t,gy,seed){for(let i=0;i<2;i++){const per=11+i*4,ph=((t+seed*1.7+i*5)%per)/per;const dir=i%2?-1:1;const y=gy*(.16+.14*i);const x=dir>0?lerp(-W*.12,W*1.12,ph):lerp(W*1.12,-W*.12,ph);const s=(V?90:120)*(1-.2*i);
  ctx.save();const g=ctx.createLinearGradient(x-dir*W*.3,0,x,0);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(255,255,255,.3)');ctx.strokeStyle=g;ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(x-dir*W*.3,y);ctx.lineTo(x-dir*s*.45,y);ctx.stroke();ctx.translate(x,y);ctx.scale(dir,1);icon('plane',0,0,s,'#0a0d12');ctx.restore()}}
function trucks(t,gy,seed){for(let i=0;i<3;i++){const ph=((t*.035+i*.33+seed*.07)%1);const x=lerp(W*1.1,-W*.1,ph);const s=V?70:95;icon('truck',x,gy-s*.12,s,'#04060a')}}
function ticker(t){const h=V?50:44,y=H-h;ctx.save();ctx.fillStyle='rgba(0,0,0,.78)';ctx.fillRect(0,y,W,h);ctx.fillStyle=GOLD;ctx.fillRect(0,y,W,3);
  const items=(DATA.TICK||[]);const s=items.join('     ');ctx.font=`${V?28:26}px X`;const w=ctx.measureText(s+'     ').width;let x=-(t*90%w);ctx.textBaseline='middle';ctx.textAlign='left';
  while(x<W){let xx=x;items.forEach(it=>{const up=it.includes('▲');ctx.fillStyle=up?'#5fd1a6':'#ff7b6b';ctx.fillText(it,xx,y+h/2+2);xx+=ctx.measureText(it+'     ').width});x+=w}ctx.restore()}
"""
rep("// full environment: palette + layers + camera push",ENVX+"// full environment: palette + layers + camera push")
rep("  flak(t,gy,seed);searchlights(t,gy,'#ffe6b0');jets(t,gy,seed,V?2:3);","  if(window.THEME==='econ'){coinsFloat(t,gy);searchlights(t,gy,'#ffe6b0');planes(t,gy,seed)}else{flak(t,gy,seed);searchlights(t,gy,'#ffe6b0');jets(t,gy,seed,V?2:3)}")
rep("  if(!naval)tanksRoll(t,gy,seed);","  if(!naval){if(window.THEME==='econ')trucks(t,gy,seed);else tanksRoll(t,gy,seed)}")
rep("const ships=[['carrier',.0,1],['ship',.45,.7],['ship',.75,.55]];","const ships=window.THEME==='econ'?[['cargo',.0,1],['cargo',.45,.7],['cargo',.75,.55]]:[['carrier',.0,1],['ship',.45,.7],['ship',.75,.55]];")
# hud: radar -> stock chart widget + ticker
a=s.index("  // radar");b=s.index("  // scan line")
radar=s[a:b]
chart=r"""  if(window.THEME==='econ'){const bw=V?200:230,bh=V?110:120,bx=V?W-bw-40:W-bw-50,byy=V?H*.885:H*.80;ctx.globalAlpha=.9;rr(bx,byy,bw,bh,14,'rgba(0,20,12,.6)','rgba(95,209,166,.6)',2);
    ctx.strokeStyle='#5fd1a6';ctx.lineWidth=3;ctx.beginPath();const n=24;let lx,ly;for(let i=0;i<=n;i++){const u=i/n;const v=.15+.6*u+.12*Math.sin(u*9+Math.floor(t*2)*.0)+.05*Math.sin(u*31+t*3);lx=bx+12+u*(bw-24);ly=byy+bh-14-v*(bh-40);i?ctx.lineTo(lx,ly):ctx.moveTo(lx,ly)}ctx.stroke();
    ctx.fillStyle='#8cffc8';ctx.beginPath();ctx.arc(lx,ly,5+2*Math.sin(t*6),0,7);ctx.fill();ctx.font='22px X';ctx.textAlign='left';ctx.textBaseline='top';ctx.fillText('WORLD GDP ▲',bx+12,byy+8)}else{
"""+radar+"  }\n"
s=s[:a]+chart+s[b:]
rep("  // scan line","  if(window.THEME==='econ')ticker(t);\n  // scan line")
# labels
rep("const lab='POWER INDEX',val=C[code].pwr;","const lab=window.PLABEL||'POWER INDEX',val=C[code].pwr;")
rep("txt('POWER INDEX',x+40,y+82,40,'#9fb8c8',{align:'left',font:'X',stroke:false});","txt(window.PLABEL||'POWER INDEX',x+40,y+82,40,'#9fb8c8',{align:'left',font:'X',stroke:false});")
# fact card generic illustration
rep("    else if(l.icon==='nuke'){ctx.save();ctx.translate(ix,iy);ctx.rotate(t*.6);icon('nuke',0,0,S*.75,GOLD);ctx.restore()}}",
    "    else if(l.icon==='nuke'){ctx.save();ctx.translate(ix,iy);ctx.rotate(t*.6);icon('nuke',0,0,S*.75,GOLD);ctx.restore()}\n    else{for(let i=0;i<10;i++){const xx=x+60+((i*97+t*40)%(w-120)),yy=y+60+((t*60*(.5+rnd(i))+i*70)%(h*.45));ctx.globalAlpha=.6;ctx.fillStyle='#e9b52f';ctx.beginPath();ctx.ellipse(xx,yy,9*Math.abs(Math.cos(t*3+i))+2,11,0,0,7);ctx.fill()}ctx.globalAlpha=1;icon(l.icon,ix,iy+Math.sin(t*2)*8,S*.62,GOLD,t)}}")
# hook brawl: no explosions in econ, money rain instead
rep("    for(let i=0;i<5;i++)explosion(t,.2+i*1.7,W*rnd(i*3+1),gy-40-rnd(i)*90,V?200:260);",
    "    for(let i=0;i<26;i++){const y=((t*(260+rnd(i)*200)+rnd(i*3)*H*1.3)%(H*1.3))-H*.15,x=W*rnd(i*7.7)+Math.sin(t*2+i)*40;ctx.save();ctx.translate(x,y);ctx.rotate(t*2+i);ctx.globalAlpha=.85;rr(-34,-17,68,34,4,'#4f8a3c','#1f3d17',3);ctx.fillStyle='#cfe8b8';ctx.font='22px B';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText('$',0,1);ctx.restore()}")
rep("env(t,{key:'hook',ac:'#d2481e',ac2:'#ffb347',gy","env(t,{key:'hook',ac:'#1e8a4a',ac2:'#ffd27a',gy")
rep("const L=BLOCKS.hook;const br=L.filter(l=>l.phase==='brawl')","const L=BLOCKS.hook;const br=L.filter(l=>l.phase==='brawl')")
rep("mood:l.spk==='usa'?'normal':l.spk==='rus'?'smug':'angry'","mood:l.spk==='usa'?'normal':l.spk==='deu'?'smug':'angry'")
# stakes
rep("const items=[['145','COUNTRIES',WHITE],['60+','FACTORS',TEAL],['1','RANKING',GOLD]];","const items=[['$128T','WORLD ECONOMY',GOLD],['10','COUNTRIES',WHITE],['2/3','OF IT ALL',TEAL]];")
# gap faceoff
rep("ball('usa',lerp(-W*.3,x1,eO(p)),gy-R,R,{look:'r',gy},t);ball('rus',lerp(W*1.3,x2,eO(p)),gy-R,R,{look:'l',mood:'smug',gy},t);",
    "ball('usa',lerp(-W*.3,x1,eO(p)),gy-R,R,{look:'r',gy},t);ball('chn',lerp(W*1.3,x2,eO(p)),gy-R,R,{look:'l',mood:'angry',gy},t);")
rep("env(t,{key:'gap',ac:'#b3261e',ac2:'#ff5a3d'","env(t,{key:'gap',ac:'#1e5aa8',ac2:'#ffc83d'")
rep("txt('#1  0.0741',x1,ty,V?60:66,GOLD);txt('#2  0.0791',x2,ty,V?60:66,'#bcd');","txt('#1  $32.6T',x1,ty,V?60:66,GOLD);txt('#2  $21.5T',x2,ty,V?60:66,'#bcd');")
rep("const tf=wt(gap,'five')-.05;const q2=P(t,tf,.3);if(q2>0){txt('GAP: 0.005',","const tf=wt(gap,'quarter')-.05;const q2=P(t,tf,.3);if(q2>0){txt('25% OF THE WORLD',")
rep("V?110:120,RED,{scale:lerp(2,1,eO(q2)),alpha:q2,glow:'rgba(255,60,40,.9)'})}","V?84:110,GOLD,{scale:lerp(2,1,eO(q2)),alpha:q2,glow:'rgba(255,200,60,.9)'})}")
rep("flash(t,tf,.2,'255,80,60');shock(t,tf,W/2,H*.32,RED);return}","flash(t,tf,.2,'255,220,120');shock(t,tf,W/2,H*.32,GOLD);return}")
# tease bonus
a=s.index("    const tb=wt(tease,'bonus')-.05;");b=s.index("    return}\n  sceneTitle(t,tt)}")
s=s[:a]+r"""    const ta=wt(tease,'Australia')-.1;const qa=P(t,ta,.35);if(qa>0){const y=V?H*.73:H*.45,R2=V?80:85;[['aus',-1],['phl',1]].forEach(([c,sd],i)=>{const q=P(t,ta+i*.35,.35);if(q<=0)return;ball(c,W/2+sd*(V?W*.22:W*.12),y-R2-(1-eB(q))*60,R2,{look:'c',mood:'happy',shadow:false,alpha:q},t)});
      txt('+ BONUS',W/2,y+(V?40:30),V?56:50,GOLD,{alpha:qa})}
    const tp=wt(tease,'per')-.05;const q=P(t,tp,.35);if(q>0){const x=V?W/2:W*.84,y=V?H*.13:H*.45,R2=V?70:80;const g=.5+.5*Math.sin(t*8);
      ctx.save();ctx.translate(x,y);ctx.scale(eB(q),eB(q));ctx.shadowColor=GOLD;ctx.shadowBlur=40+30*g;ctx.fillStyle='#111';ctx.beginPath();ctx.arc(0,0,R2,0,7);ctx.fill();ctx.shadowBlur=0;ctx.strokeStyle=GOLD;ctx.lineWidth=6;ctx.stroke();txt('?',0,4,R2*1.2,GOLD,{stroke:false});ctx.restore();
      txt('RICHEST PER PERSON?',x,y+R2+40,V?44:34,GOLD,{alpha:q})}
"""+s[b:]
# title text
rep("const l2=V?['STRONGEST','MILITARIES']:['STRONGEST MILITARIES'];","const l2=V?['RICHEST','COUNTRIES']:['RICHEST COUNTRIES'];")
# explain replaced
a=s.index("function sceneExplain(t){");b=s.index("// ---------- country block ----------")
s=s[:a]+r"""function sceneExplain(t){const g=ph('explain','gauge'),f=ph('explain','factors');
  ctx.drawImage(baseBg('dark','#0b1420','#020407','rgba(60,140,255,.18)',.5,.4),0,0);globe(t,W/2,H*.5,Math.min(W,H)*.4,'#7fc8ff',.18);embers(t,'#ffd27a',30,4);hud(t,'#7fc8ff');
  const p=P(t,g.start-.4,.5);txt('GDP = GROSS DOMESTIC PRODUCT',W/2,H*.1,fitSize('GDP = GROSS DOMESTIC PRODUCT',V?64:80,W*.9),WHITE,{alpha:p});
  txt('IMF WORLD ECONOMIC OUTLOOK · OCT 2026',W/2,V?H*.145:H*.18,fitSize('IMF WORLD ECONOMIC OUTLOOK · OCT 2026',V?34:40,W*.9),'#9fb8c8',{alpha:p,font:'X',stroke:false});
  if(t<f.start-.2){const cx=V?W/2:W*.36,cy=V?H*.45:H*.55,r=V?W*.34:H*.3;
    const sl=[['usa',32642,'#3C3B6E','USA 25%'],['chn',21546,'#DE2910','CHINA 17%'],['top',29913,'#FFC83D','REST OF TOP 10: 23%'],['row',43903,'#3a4a5a','REST OF WORLD: 34%']];
    let a0=-Math.PI/2;const tot=128004;sl.forEach(([k,v,col,lab],i)=>{const q=eO(P(t,g.start+.4+i*.5,.6));const a1=a0+v/tot*Math.PI*2*q;ctx.save();const mid=(a0+a1)/2,pop=k==='usa'?14:0;ctx.translate(Math.cos(mid)*pop,Math.sin(mid)*pop);
      ctx.fillStyle=col;ctx.strokeStyle='#000';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(cx,cy);ctx.arc(cx,cy,r,a0,a1);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore();
      if(q>.9){const lx=V?W/2:W*.62,ly=V?H*.67+i*(V?64:0):H*(.32+i*.13);if(V)txt(lab,lx,ly,44,col==='#3a4a5a'?'#cfe3ee':col==='#3C3B6E'?'#9fb0ff':col,{sw:8,alpha:P(t,g.start+.9+i*.5,.3)});else{rr(lx,ly-36,W*.32,72,20,'rgba(0,0,0,.6)',col,4);txt(lab,lx+24,ly+2,40,WHITE,{align:'left',stroke:false})}}
      a0=a0+v/tot*Math.PI*2});
    ctx.fillStyle='#0b1420';ctx.beginPath();ctx.arc(cx,cy,r*.42,0,7);ctx.fill();txt('$128T',cx,cy-8,V?84:76,GOLD,{stroke:false});txt('WORLD 2026',cx,cy+(V?52:46),V?34:30,'#cfe3ee',{stroke:false,font:'X'});
  }else{const items=[['crop','FARMS','farms'],['factory','FACTORIES','factories'],['shop','SHOPS','shops'],['chip','TECH','tech'],['plane','TOURISM','tourism']];
    const cols=V?2:5;items.forEach(([ic,lab,w],i)=>{const st=wt(f,w)-.08;const q=P(t,st,.3);if(q<=0)return;const r=Math.floor(i/cols),c=i%cols;const n=Math.min(cols,items.length-r*cols);
      const x=W/2+(c-(n-1)/2)*(V?W*.42:W*.185),y=V?H*(.27+r*.16):H*.5;ctx.save();ctx.translate(x,y);const s_=eB(q);ctx.scale(s_,s_);
      rr(-(V?180:160),-110,V?360:320,220,30,'rgba(8,16,24,.85)',hexA(i%2?'#5fd1a6':'#ffc83d',.9),4);icon(ic,0,-30,V?110:100,i%2?TEAL:GOLD,t);txt(lab,0,62,V?44:40,WHITE,{sw:6});ctx.restore()});
    const lb=wt(f,"let's")-.1;flash(t,lb+.9,.25)}}
"""+s[b:]
# country scene generalization
rep("const rank=C[code].rank,bonus=code==='pak';","const rank=C[code].rank,bonus=!!C[code].bonus;")
rep("naval:['ita','gbr','jpn','fra','usa','chn'].includes(code)","naval:(window.THEME==='econ'?['jpn','gbr','aus','phl','chn','ita','deu']:['ita','gbr','jpn','fra','usa','chn']).includes(code)")
rep("badge(bxx,byy,V?62:78,bonus?'#14':'#'+rank,","badge(bxx,byy,V?62:78,'#'+rank,")
rep("const lab=bonus?'#14':'#'+rank;","const lab='#'+rank;")
rep("if(rank===1&&!bonus)txt('THE STRONGEST',","if(rank===1&&!bonus)txt(window.THEME==='econ'?'THE RICHEST':'THE STRONGEST',")
# top4 econ
a=s.index("function sceneTop4(t){");b=s.index("function sceneOutro(t){")
s=s[:a]+r"""function sceneTop4(t){const l=BLOCKS.top4[0];const t0=l.start-.5;const gy=V?H*.7:H*.78;env(t,{key:'t4',ac:'#8a6a1e',ac2:GOLD,gy,naval:false,seed:21,flagCode:null,t0:t0,dur:7});ctx.fillStyle='rgba(10,5,0,.35)';ctx.fillRect(0,0,W,H);
  const th=wt(l,'half')-.05;[l.start+.1,th].forEach(h=>flash(t,h,.18,'255,230,170'));embers(t,GOLD,40,21);floor(t,gy,GOLD);
  txt('TOP 4',W/2,V?H*.2:H*.18,V?240:200,WHITE,{scale:lerp(2.4,1,eO(P(t,l.start,.3))),alpha:P(t,l.start,.3),glow:'rgba(255,200,60,.8)',sw:28});
  const q2=P(t,th,.35);if(q2>0){txt('= HALF THE WORLD',W/2,V?H*.31:H*.34,fitSize('= HALF THE WORLD',V?96:90,W*.9),GOLD,{scale:eB(q2),sw:14});txt('ECONOMY',W/2,V?H*.375:H*.43,V?80:70,WHITE,{alpha:q2,sw:12})}
  ['jpn','deu','chn','usa'].forEach((c,i)=>{const q=P(t,l.start+.4+i*.35,.4);if(q<=0)return;const R=V?95:110;const x=W*(.2+i*.2),y=gy-R-(1-eB(q))*80;
    if(i<2){ball(c,x,y,R,{look:'u',mood:'happy',gy},t)}else{ctx.save();ctx.globalAlpha=q;ctx.fillStyle='#000';ctx.shadowColor=GOLD;ctx.shadowBlur=30;ctx.beginPath();ctx.arc(x,y,R,0,7);ctx.fill();ctx.restore();txt('?',x,y,R*1.1,GOLD,{stroke:false,alpha:q})}})}
function sceneTwist(t){const L_=BLOCKS.twist;const fl=ph('twist','flip'),rv=ph('twist','reveal'),li=ph('twist','lie'),au=ph('twist','aus'),au2=ph('twist','aus2');
  const gy=V?H*.74:H*.84;env(t,{key:'twist',ac:'#5b2a9e',ac2:GOLD,gy,naval:false,seed:41,flagCode:null,t0:fl.start-.5,dur:30});embers(t,GOLD,30,41);floor(t,gy,GOLD);ctx.fillStyle='rgba(0,0,0,.3)';ctx.fillRect(0,0,W,H);
  const hp=P(t,fl.start-.3,.4);txt('THE TWIST 🔄',W/2,V?H*.07:H*.08,V?90:84,GOLD,{alpha:hp,sw:14});txt('RICHEST PER PERSON',W/2,V?H*.125:H*.16,V?62:58,WHITE,{alpha:P(t,fl.start+.6,.4),sw:10});
  // flip: total-GDP lineup spins
  if(t<rv.start-.6){const q=P(t,fl.start,.5);['usa','chn','deu','jpn','gbr'].forEach((c,i)=>{const R=V?70:80;const x=W*(.14+i*.18),y=V?H*.45:H*.55;const spin=eIO(P(t,wt(fl,'flips')-.1+i*.08,.5));ball(c,x,y-(1-eB(q))*60,R,{shadow:false,rot:spin*Math.PI*2,look:'u'},t)});
    const qd=P(t,wt(fl,'Divide')-.1,.35);if(qd>0)txt('GDP ÷ PEOPLE',W/2,V?H*.62:H*.76,V?90:90,TEAL,{scale:eB(qd),sw:14});return}
  const PC=DATA.PERCAP;const out=P(t,au.start-.3,.4);
  if(out<1){ctx.save();ctx.globalAlpha=1-out;const x0=V?W*.1:W*.2,x1=V?W*.94:W*.66,y0=V?H*.18:H*.24,rh=V?H*.058:H*.075;
    PC.forEach(([c,v],i)=>{const k=PC.length-1-i;const st=rv.start-.5+k*.22;const q=P(t,st,.45);if(q<=0)return;const y=y0+i*rh;const fr=v/PC[0][1];const bw=(x1-x0-(V?250:240))*fr*eO(q);const top=i===0;
      txt('#'+(i+1),x0-(V?0:20),y+rh*.42,V?40:40,top?GOLD:WHITE,{align:V?'left':'right',sw:6});const fx=x0+(V?70:0);
      if(IMG['flag_'+c])ctx.drawImage(IMG['flag_'+c],fx,y+rh*.12,rh*1.1,rh*.72);
      rr(fx+rh*1.2,y+rh*.15,Math.max(8,bw),rh*.66,rh*.2,top?GOLD:c==='usa'?'#7fc8ff':'#5fd1a6');
      txt('$'+Math.round(v/1000)+'K',fx+rh*1.25+bw+12,y+rh*.48,V?34:36,WHITE,{align:'left',sw:6});
      if(top&&t>wt(rv,'Liechtenstein')-.1){ctx.save();ctx.globalCompositeOperation='lighter';ctx.globalAlpha=.25+.2*Math.sin(t*6);rr(fx+rh*1.2,y+rh*.15,bw,rh*.66,rh*.2,GOLD);ctx.restore()}});
    ctx.restore();
    const lq=P(t,wt(rv,'Liechtenstein')-.1,.45);if(lq>0){const R=V?100:150;const x=V?W*.78:W*.84,y=V?H*.7:H*.55;ball('lie',x,y-(1-eB(lq))*H*.4,R,{mood:t>li.start-.1?'happy':'normal',talk:talk('lie',t),shadow:false,alpha:1-out},t);
      ctx.save();ctx.globalAlpha=1-out;lineBubble(li,t,V?W*.08:W*.6,V?H*.47:H*.17,V?W*.84:W*.36,x,y-R*1.05,V?50:44);ctx.restore()}}
  if(out>0){const cmp=[['aus','#12','$75K'],['deu','#17','$66K'],['gbr','#20','$61K']];cmp.forEach(([c,rk,v],i)=>{const q=P(t,au.start+.2+i*.4,.4);if(q<=0)return;const R=V?(i?95:130):(i?100:140);const x=W*(.25+i*.25),yb=V?H*.56:H*.8;
      ball(c,x,yb-R-(1-eB(q))*80,R,{mood:c==='aus'?'happy':'sad',look:'u',talk:talk(c,t),gy:yb},t);txt(rk+'  '+v,x,yb-R*2-(V?95:60),V?46:46,c==='aus'?GOLD:WHITE,{alpha:q,sw:8})});
    const qu=P(t,wt(au,'eighth')-.1,.3);if(qu>0){ctx.save();ctx.globalAlpha=qu*(1-P(t,wt(au,'Australia')-.1,.3));ball('usa',W/2,V?H*.4:H*.5,V?110:130,{look:'u',shadow:false},t);txt('#8 USA  $95K',W/2,V?H*.26:H*.25,V?60:60,'#7fc8ff',{sw:10});ctx.restore()}
    lineBubble(au2,t,V?W*.06:W*.05,V?H*.2:H*.22,V?W*.6:W*.4,W*.25,V?H*.56-260:H*.8-280,V?50:46)}}
"""+s[b:]
# outro: bonus balls + bubbles
rep("  const lastC=c2[c2.length-1];","  {const R=V?75:70;[['aus',V?W*.13:W*.2],['phl',V?W*.87:W*.8]].forEach(([c,x],i)=>{const q=P(t,cta.start+.1+i*.15,.4);if(q<=0)return;const y=V?H*.84:H*.55;ball(c,x,y-R*.3-(1-eB(q))*60,R,{mood:'happy',talk:talk(c,t),shadow:false,look:'u'},t)})}\n  const lastC=c2[c2.length-1];")
rep("  if(b==='outro'){const c2=phs('outro','cta2');c2.forEach((l,i)=>{const x=V?W*(.3+.4*i):W*(.38+.24*i);lineBubble(l,t,x-(V?200:170),V?H*.25:H*.24,V?400:340,W/2+(i?-1:0)*(V?W*.28:W*.16)*1.02,V?H*.4:H*.5,50)})}",
    "  if(b==='outro'){const c2=phs('outro','cta2');const pos={usa:[W/2,V?H*.4:H*.5],aus:[V?W*.13:W*.2,V?H*.84-100:H*.55-100],phl:[V?W*.87:W*.8,V?H*.84-100:H*.55-100]};c2.forEach(l=>{const [tx,ty]=pos[l.spk];lineBubble(l,t,0,V?(l.spk==='usa'?H*.25:H*.735):(l.spk==='usa'?H*.24:H*.34),V?440:380,tx,ty,48)})}")
rep("else if(b==='top4')sceneTop4(t);","else if(b==='top4')sceneTop4(t);else if(b==='twist')sceneTwist(t);")
# events
a=s.index("// precompute SFX events");b=s.index("</script></body></html>")
s=s[:a]+r"""// precompute SFX events
(function(){
  LINES.filter(l=>l.block==='hook'&&l.phase==='brawl').forEach(l=>{ev('boom',l.start-.08,.45);ev('pop',l.start-.3,.6)});
  const st=ph('hook','stakes');sentStarts(st).forEach(s=>ev('hit',s-.06,.8));
  const gp=ph('hook','gap');ev('whoosh',gp.start-.2,.6);ev('hit',gp.start+.2,.6);ev('slam',wt(gp,'quarter')-.05,.8);
  const te=ph('hook','tease');for(let i=0;i<10;i++)ev('pop',te.start+i*.12,.3);ev('pop',wt(te,'Australia')-.1,.6);ev('pop',wt(te,'Australia')+.25,.6);ev('riser',wt(te,'per')-1.0,.5);ev('hit',wt(te,'per')-.05,.7);
  const tt=ph('explain','gauge').start-3.0+.25;ev('riser',tt-1.5,.6);ev('slam',tt,1);for(let i=0;i<10;i++)ev('pop',tt+.4+i*.09,.35);
  const g=ph('explain','gauge');for(let i=0;i<4;i++)ev('swoosh',g.start+.4+i*.5,.4);
  const f=ph('explain','factors');['farms','factories','shops','tech','tourism'].forEach(w=>ev('tick',wt(f,w)-.08,.6));ev('whoosh',wt(f,"let's")+.6,.7);
  [...ORDER,...(DATA.BONUS||[])].forEach(c=>{const rv=ph(c,'reveal');const t0=rv.start-1.5;ev('whoosh',t0,.8);ev('slam',t0+.45,c==='usa'?1.2:1);ev('whoosh',rv.start-.15,.5);ev('thud',rv.start+.15,.9);
    const s=ph(c,'stats');ev('swoosh',s.start-.3,.5);for(let i=0;i<4;i++)ev('tick',s.start+.6+i*.55,.5);const fc=ph(c,'fact');if(fc)ev('ding',fc.start-.3,.6);const wy=ph(c,'why');if(wy){ev('swoosh',wy.start-.3,.5);ev('tick',wy.start+.2,.5)}
    const bn=phs(c,'banter');if(bn.length){ev('swoosh',bn[0].start-.45,.5);bn.forEach(l=>ev('pop',l.start-.12,.35))}});
  const t4=BLOCKS.top4[0];ev('slam',t4.start+.1,.8);ev('ding',wt(t4,'half')-.05,.7);
  const fl=ph('twist','flip');ev('riser',fl.start-.2,.5);ev('whoosh',wt(fl,'flips')-.1,.7);ev('hit',wt(fl,'Divide')-.1,.6);const rv=ph('twist','reveal');for(let i=0;i<8;i++)ev('tick',rv.start-.5+i*.22,.4);ev('slam',wt(rv,'Liechtenstein')-.1,.9);ev('cheer',wt(rv,'Liechtenstein'),.4);
  const au=ph('twist','aus');ev('swoosh',au.start-.3,.5);for(let i=0;i<3;i++)ev('pop',au.start+.2+i*.4,.5);
  const po=ph('outro','podium');ev('cheer',po.start-.3,.6);const cta=ph('outro','cta');ev('click',wt(cta,'subscribe')+.25,.9);ev('ding',wt(cta,'subscribe')+.3,.6);
  EV.sort((a,b)=>a.t-b.t);window.EVENTS=EV;window.END=TL.end})();
"""+s[b:]
open('econ.html','w').write(s);print('ok')

# ===== trailer support =====
s=open('econ.html').read()
def rep(a,b):
    global s
    assert a in s, 'MISSING: '+a[:90]; s=s.replace(a,b,1)
rep('<script src="econ_data.js"></script>','<script>{const q=new URLSearchParams(location.search).get("s")||"";document.write(\'<script src="\'+(q.endsWith(".js")?q:"econ_data.js")+\'"><\\/script>\')}</script>')
rep("else if(b==='explain')s-=3.0;","else if(b==='explain'||b==='promo')s-=3.0;")
rep("const tt=TL.lines.find(l=>l.block==='explain').start-3.0+.25;  // title slam time","const tt=TL.lines.find(l=>l.block==='explain'||l.block==='promo').start-3.0+.25;  // title slam time")
rep("mood:l.spk==='usa'?'normal':l.spk==='deu'?'smug':'angry'","mood:l.spk==='usa'?'normal':l.spk==='deu'?'smug':(l.spk==='aus'||l.spk==='phl')?'happy':'angry'")
PROMO=r"""function scenePromo(t){const L_=BLOCKS.promo;const tl=ph('promo','title'),cta=ph('promo','cta'),c2=phs('promo','cta2');const tt=tl.start-3.0+.25;
  sceneTitle(t,tt);
  const q=P(t,cta.start-.2,.4);if(q>0){ctx.save();ctx.fillStyle=`rgba(0,0,0,${.45*q})`;ctx.fillRect(0,0,W,H);ctx.restore();
    const y=V?H*.6:H*.5;ctx.save();ctx.translate(W/2,y);ctx.scale(eB(q),eB(q));const w=V?W*.86:W*.5;rr(-w/2,-70,w,140,70,'#E8392B','#000',7);txt('FULL VIDEO · COMING SOON',0,4,fitSize('FULL VIDEO · COMING SOON',V?60:56,w-80),WHITE,{stroke:false});ctx.restore();
    const sb=P(t,wt(cta,'subscribe')-.1,.35);if(sb>0){const by=V?H*.7:H*.66;ctx.save();ctx.translate(W/2-60,by);ctx.scale(eB(sb),eB(sb));rr(-200,-55,400,110,55,'#fff','#000',6);txt('SUBSCRIBE',0,4,54,'#111',{stroke:false});ctx.restore();
      const bq=P(t,wt(cta,'bell')-.1,.3);if(bq>0){ctx.save();ctx.translate(W/2+210,by);ctx.scale(eB(bq),eB(bq));ctx.rotate(Math.sin(t*25)*.25*Math.exp(-(t-wt(cta,'bell'))*1.5));ctx.fillStyle=GOLD;ctx.strokeStyle='#000';ctx.lineWidth=6;
        ctx.beginPath();ctx.moveTo(-40,30);ctx.quadraticCurveTo(-40,-40,0,-45);ctx.quadraticCurveTo(40,-40,40,30);ctx.closePath();ctx.fill();ctx.stroke();ctx.beginPath();ctx.arc(0,40,12,0,7);ctx.fill();ctx.stroke();rr(-50,26,100,14,6,GOLD,'#000',5);ctx.restore()}}}
  const R=V?85:80;[['phl',V?W*.18:W*.12],['aus',V?W*.82:W*.88]].forEach(([c,x],i)=>{const l=c2.find(z=>z.spk===c);if(!l)return;const p=P(t,l.start-.5,.4);if(p<=0)return;const y=V?H*.84:H*.72;
    ball(c,x,y-(1-eB(p))*80,R,{mood:'happy',talk:talk(c,t),look:'u',shadow:false},t);lineBubble(l,t,V?0:(i?W*.62:W*.02),V?H*.74-120:H*.72-R-150,V?500:440,x,y-R*1.1,48)})}
"""
rep("function render(t){",PROMO+"function render(t){")
rep("else if(b==='top4')sceneTop4(t);","else if(b==='promo')scenePromo(t);else if(b==='top4')sceneTop4(t);")
rep("// precompute SFX events\n(function(){","// precompute SFX events\n(function(){\n  if(BLOCKS.promo){LINES.filter(l=>l.block==='hook'&&l.phase==='brawl').forEach(l=>{ev('boom',l.start-.08,.45);ev('pop',l.start-.3,.6)});const st=ph('hook','stakes');sentStarts(st).forEach(s=>ev('hit',s-.06,.8));const gp=ph('hook','gap');ev('whoosh',gp.start-.2,.6);ev('slam',wt(gp,'quarter')-.05,.8);const te=ph('hook','tease');for(let i=0;i<10;i++)ev('pop',te.start+i*.12,.3);ev('pop',wt(te,'Australia')-.1,.6);ev('pop',wt(te,'Australia')+.25,.6);ev('riser',wt(te,'per')-1.0,.5);ev('hit',wt(te,'per')-.05,.7);const tl=ph('promo','title');const tt=tl.start-3.0+.25;ev('riser',tt-1.5,.7);ev('slam',tt,1.1);for(let i=0;i<10;i++)ev('pop',tt+.4+i*.09,.35);const cta=ph('promo','cta');ev('slam',cta.start-.2,.8);ev('click',wt(cta,'subscribe'),.8);ev('ding',wt(cta,'bell')-.05,.9);phs('promo','cta2').forEach(l=>ev('pop',l.start-.5,.5));EV.sort((a,b)=>a.t-b.t);window.EVENTS=EV;window.END=TL.end;return}")
open('econ.html','w').write(s);print('trailer ok')

# ===== trailer: no spoilers in title lineup + landscape promo layout =====
s=open('econ.html').read()
def rep(a,b):
    global s
    assert a in s, 'MISSING: '+a[:90]; s=s.replace(a,b,1)
rep("    ball(c,x,y-(1-eB(p))*120,R,{look:'u',mood:c==='rus'||c==='chn'?'smug':'normal',gy:y+R,alpha:cl(p*2)},t)});",
    "    if(DATA.TRAILER){ctx.save();ctx.globalAlpha=cl(p*2);const yy=y-(1-eB(p))*120;ctx.fillStyle='#0b0f14';ctx.strokeStyle=GOLD;ctx.lineWidth=4;ctx.beginPath();ctx.arc(x,yy,R,0,7);ctx.fill();ctx.stroke();txt('?',x,yy+3,R*1.1,GOLD,{stroke:false});ctx.restore()}else ball(c,x,y-(1-eB(p))*120,R,{look:'u',mood:c==='rus'||c==='chn'?'smug':'normal',gy:y+R,alpha:cl(p*2)},t)});")
rep("    const y=V?H*.6:H*.5;ctx.save();ctx.translate(W/2,y);ctx.scale(eB(q),eB(q));const w=V?W*.86:W*.5;","    const y=V?H*.6:H*.52;ctx.save();ctx.translate(W/2,y);ctx.scale(eB(q),eB(q));const w=V?W*.86:W*.5;")
rep("const sb=P(t,wt(cta,'subscribe')-.1,.35);if(sb>0){const by=V?H*.7:H*.66;","const sb=P(t,wt(cta,'subscribe')-.1,.35);if(sb>0){const by=V?H*.7:H*.67;")
rep("const p=P(t,l.start-.5,.4);if(p<=0)return;const y=V?H*.84:H*.72;","const p=P(t,l.start-.5,.4);if(p<=0)return;const y=V?H*.84:H*.55;")
rep("lineBubble(l,t,V?0:(i?W*.62:W*.02),V?H*.74-120:H*.72-R-150,V?500:440,x,y-R*1.1,48)","lineBubble(l,t,V?0:(i?W*.62:W*.02),V?H*.74-120:H*.55-R-140,V?500:440,x,y-R*1.1,48)")
open('econ.html','w').write(s);print('trailer fix ok')
