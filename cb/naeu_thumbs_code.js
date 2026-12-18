window.THUMB=function(id){ctx.setTransform(1,0,0,1,0,0);ctx.fillStyle='#000';ctx.fillRect(0,0,W,H);const t=1.3;const RD_='#ff6a3a',BL='#5aa8ff';
 if(id==='A'){bgCover(.2);splitPanels();
  if(!V){[['can',140,300,95],['mex',330,260,95],['jam',470,340,88]].forEach(([c,x,y,R])=>hero(c,x,y,R,'angry','r',RD_));hero('usa',260,500,175,'normal','r',RD_);
    [['ita',1140,300,95],['deu',950,250,95],['fra',825,340,88]].forEach(([c,x,y,R])=>hero(c,x,y,R,'angry','l',BL));hero('gbr',1020,500,175,'angry','l',BL);
    txt('N. AMERICA',300,95,96,'#fff',{sw:16,rot:-.05,glow:'#ff3a1a'});txt('EUROPE',1010,100,118,'#fff',{sw:18,rot:-.05,glow:'#3a8aff'});badgeVS(640,380,112);chipT('WHO WINS? 🤔',640,640,52)}
  else{hero('usa',300,660,230,'normal','r',RD_);[['can',650,580,120],['mex',880,650,110],['jam',720,820,105]].forEach(([c,x,y,R])=>hero(c,x,y,R,'angry','r',RD_));
    hero('gbr',780,1330,230,'angry','l',BL);[['fra',430,1250,120],['deu',210,1330,110],['ita',360,1490,105]].forEach(([c,x,y,R])=>hero(c,x,y,R,'angry','l',BL));
    txt('NORTH',W/2,150,190,'#fff',{sw:26,rot:-.06,glow:'#ff3a1a'});txt('AMERICA',W/2,320,170,'#fff',{sw:24,rot:-.06,glow:'#ff3a1a'});txt('EUROPE',W/2,1680,230,'#fff',{sw:30,rot:-.06,glow:'#3a8aff'});badgeVS(W/2,H*.535,190);chipT('WHO WINS? 🤔',W/2,H*.955,58)}}
 if(id==='B'){bgCover(.35);embersUp(t,'#ff7a3a',60,5,.8);embersUp(t,'#7ab8ff',60,9,.8);
  const by=V?H*.6:H*.66,R=V?190:165,xa=V?W*.2:W*.17,xf=V?W*.8:W*.83,jx=W/2;
  aura(xa,by,R,RD_,t,1);aura(xf,by,R,BL,t,1);beam(xa+R*.7,jx,by,V?100:80,'#ff3a1a','#ffb040',t,1);beam(xf-R*.7,jx,by,V?100:80,'#1a5ae0','#9fd0ff',t,-1);
  hero('usa',xa,by,R,'normal','r',RD_);hero('gbr',xf,by,R,'angry','l',BL);glow(jx,by,V?300:230,'#ffffff',1);glow(jx,by,V?520:420,'#ffc83d',.6);sparks(t,t-.25,jx,by,V?520:420,'255,240,200',40,.7);
  const es=V?330:250;ctx.save();ctx.shadowColor='#000';ctx.shadowBlur=30;ctx.fillStyle='#fff';ctx.textAlign='center';ctx.textBaseline='middle';
  ctx.save();ctx.translate(W*(V?.3:.33),by-(V?420:255));ctx.scale(-1,1);ctx.font=`${es}px B`;ctx.fillText('🦅',0,0);ctx.restore();
  ctx.translate(W*(V?.7:.67),by-(V?410:250));ctx.font=`${es*.9}px B`;ctx.fillText('🐂',0,0);ctx.restore();
  if(!V){txt('EAGLE',W*.2,90,110,'#ff7a4a',{sw:16,rot:-.05});txt('vs',W/2,95,80,'#ffc83d',{sw:12});txt('BULL',W*.8,90,110,'#7ab8ff',{sw:16,rot:-.05});chipT('N. AMERICA vs EUROPE • FINAL ROUND',W/2,H*.93,38)}
  else{txt('EAGLE',W/2,200,200,'#ff7a4a',{sw:26,rot:-.05});txt('vs',W/2,345,110,'#ffc83d',{sw:16});txt('BULL',W/2,480,210,'#7ab8ff',{sw:26,rot:-.05});chipT('N. AMERICA vs EUROPE',W/2,H*.86,58);chipT('☠️ FINAL ROUND',W/2,H*.93,48,'#c0201a')}}
 if(id==='C'){bgCover(.15);const gy=V?H*.8:H*.95,s=V?1.05:.62;const bx=V?W*.55:W*.55;
  // eagles under the falling tower
  const EG=V?[[.2,.47,1.5],[.35,.6,1.3],[.12,.62,1.2],[.78,.5,1.4],[.9,.62,1.1],[.3,.74,1.1]]:[[.22,.45,1.05],[.33,.62,.9],[.12,.68,.85],[.72,.42,1.0],[.8,.66,.85]];EG.forEach(([fx,fy,sc_],i)=>{const ex=W*fx,ey=H*fy;glow(ex,ey,90*sc_,RD_,.45);ctx.save();if(fx>.5){ctx.translate(ex,ey);ctx.scale(-1,1);ctx.translate(-ex,-ey)}baldEagle(ex,ey,sc_,t+i*.13,i);ctx.restore()});
  speedLines(t,.3,'255,255,255',bx,0);ctx.save();ctx.translate(0,V?-140:-60);ctx.translate(bx,gy);ctx.rotate(.06);ctx.translate(-bx,-gy);bigBen(bx,gy-(V?120:60),s,t);ctx.restore();glow(bx,gy-(V?1050:600),V?200:120,'#ffd27a',.6);
  hero('usa',V?W*.17:W*.1,gy-(V?190:125),V?170:110,'normal','r',RD_);hero('gbr',V?W*.83:W*.9,gy-(V?190:125),V?170:110,'smug','l',BL);
  dustPuff(t,t-.45,bx,gy,V?420:280,'225,215,195',12,1.8);
  if(!V){txt('BIG BEN',W*.24,90,104,'#ffd27a',{sw:16,rot:-.05});txt('vs',W*.5,95,76,'#fff',{sw:12});txt('EAGLES',W*.78,90,104,'#ff7a4a',{sw:16,rot:-.05});chipT('BONG! 🔔',W*.84,H*.4,44,'#000','#ffd27a')}
  else{txt('BIG BEN',W/2,190,200,'#ffd27a',{sw:26,rot:-.05});txt('vs',W/2,330,110,'#fff',{sw:16});txt('EAGLES',W/2,460,190,'#ff7a4a',{sw:26,rot:-.05});chipT('N. AMERICA vs EUROPE • WHO WINS?',W/2,H*.955,44)}}
 vignette(.45);ctx.save();ctx.globalCompositeOperation='soft-light';ctx.fillStyle='rgba(255,150,90,.12)';ctx.fillRect(0,0,W,H);ctx.restore()};
