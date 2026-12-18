// ===================================================================== NORTH AMERICA vs EUROPE overrides
// (function declarations here replace the Asia-vs-Africa versions of the same name)
const EUB='#2B6CE0';
// ---------------------------------------------------------------- skyline background
function makeBG(){const c=document.createElement('canvas');c.width=BGW;c.height=BGH;const g=c.getContext('2d');
  let gr=g.createLinearGradient(0,0,0,BHZ);gr.addColorStop(0,'#05030f');gr.addColorStop(.45,'#160c33');gr.addColorStop(.8,'#3d1840');gr.addColorStop(1,'#c2552e');g.fillStyle=gr;g.fillRect(0,0,BGW,BGH);
  gr=g.createLinearGradient(0,0,BGW,0);gr.addColorStop(0,'rgba(232,57,43,.45)');gr.addColorStop(.46,'rgba(232,57,43,0)');gr.addColorStop(.54,'rgba(43,108,224,0)');gr.addColorStop(1,'rgba(43,108,224,.5)');g.fillStyle=gr;g.fillRect(0,0,BGW,BHZ);
  for(let i=0;i<220;i++){g.fillStyle=`rgba(255,255,255,${.2+.6*rnd(i*3.3)})`;g.beginPath();g.arc(BGW*rnd(i*1.1),BHZ*.65*rnd(i*2.7),.6+1.6*rnd(i*5.9),0,7);g.fill()}
  const sx=BGW/2,sy=BHZ-60;gr=g.createRadialGradient(sx,sy,0,sx,sy,700);gr.addColorStop(0,'rgba(255,220,150,.95)');gr.addColorStop(.12,'rgba(255,160,80,.6)');gr.addColorStop(.4,'rgba(255,90,60,.18)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(0,0,BGW,BGH);
  g.fillStyle='#ffd9a0';g.beginPath();g.arc(sx,sy,120,0,7);g.fill();
  for(let i=0;i<26;i++){const x=BGW*rnd(i*7.1),y=BHZ*(.08+.4*rnd(i*3.7)),rx=180+260*rnd(i*1.9),ry=40+50*rnd(i*4.3);g.fillStyle=`rgba(${20+20*rnd(i)|0},10,${30+20*rnd(i*2)|0},${.35+.3*rnd(i*8.8)})`;g.beginPath();g.ellipse(x,y,rx,ry,0,0,7);g.fill()}
  // LEFT: Rockies + skyscrapers + Statue of Liberty
  jag(g,0,BGW*.5,BHZ,160,460,44,2.2,'#3a1530');
  const sil='#14050f';g.fillStyle=sil;
  for(let i=0;i<16;i++){const x=BGW*(.04+.026*i),w=34+30*rnd(i*3.1),h=120+260*rnd(i*7.7)*(i%5===2?1.5:1);g.fillRect(x,BHZ-h,w,h);if(rnd(i*2.2)>.6)g.fillRect(x+w/2-3,BHZ-h-50,6,50)}
  g.fillStyle='rgba(255,200,120,.25)';for(let i=0;i<120;i++){const x=BGW*(.04+.42*rnd(i*1.7)),y=BHZ-20-300*rnd(i*4.4);g.fillRect(x,y,5,7)}
  g.save();g.translate(BGW*.08,BHZ);g.fillStyle=sil;g.fillRect(-40,-90,80,90);g.fillRect(-26,-190,52,100);g.beginPath();g.moveTo(-18,-190);g.lineTo(-12,-300);g.lineTo(12,-300);g.lineTo(18,-190);g.fill();g.beginPath();g.arc(0,-312,14,0,7);g.fill();
  g.fillRect(-2,-345,8,40);g.beginPath();g.moveTo(8,-300);g.lineTo(16,-380);g.lineTo(26,-380);g.lineTo(18,-300);g.fill();g.fillRect(14,-395,14,16);for(let k=0;k<7;k++){g.beginPath();g.moveTo(0,-325);g.lineTo(-18+k*6,-345);g.lineTo(-15+k*6,-345);g.fill()}g.restore();
  // RIGHT: Eiffel tower, castle, windmill, dome
  g.fillStyle='#2a1a2e';g.beginPath();g.moveTo(BGW*.52,BHZ);for(let x=BGW*.52;x<=BGW;x+=30)g.lineTo(x,BHZ-40-30*Math.sin(x*.004)-20*Math.sin(x*.013));g.lineTo(BGW,BHZ);g.fill();
  g.save();g.translate(BGW*.8,BHZ);g.fillStyle=sil;g.beginPath();g.moveTo(-120,0);g.quadraticCurveTo(-40,-180,-14,-430);g.lineTo(-4,-520);g.lineTo(4,-520);g.lineTo(14,-430);g.quadraticCurveTo(40,-180,120,0);g.lineTo(70,0);g.quadraticCurveTo(0,-110,-70,0);g.fill();g.fillRect(-60,-180,120,14);g.fillRect(-30,-330,60,10);g.restore();
  g.save();g.translate(BGW*.64,BHZ);g.fillStyle=sil;g.fillRect(-110,-120,220,120);[-110,-40,40,110].forEach((x,i)=>{const h=i%3?190:230;g.fillRect(x-22,-h,44,h);g.beginPath();g.moveTo(x-30,-h);g.lineTo(x,-h-60);g.lineTo(x+30,-h);g.fill()});for(let x=-110;x<110;x+=30)g.fillRect(x,-140,18,20);g.restore();
  g.save();g.translate(BGW*.93,BHZ);g.fillStyle=sil;g.beginPath();g.moveTo(-30,0);g.lineTo(-18,-150);g.lineTo(18,-150);g.lineTo(30,0);g.fill();g.translate(0,-140);g.rotate(.4);for(let k=0;k<4;k++){g.rotate(Math.PI/2);g.fillRect(-6,0,12,110)}g.restore();
  g.save();g.translate(BGW*.71,BHZ);g.fillStyle=sil;g.fillRect(-70,-90,140,90);g.beginPath();g.arc(0,-90,62,Math.PI,0);g.fill();g.fillRect(-4,-190,8,40);g.restore();
  gr=g.createLinearGradient(0,BHZ,0,BGH);gr.addColorStop(0,'#2a1424');gr.addColorStop(1,'#0a0509');g.fillStyle=gr;g.fillRect(0,BHZ,BGW,BGH-BHZ);
  gr=g.createLinearGradient(0,BHZ-160,0,BHZ+40);gr.addColorStop(0,'rgba(255,120,80,0)');gr.addColorStop(.8,'rgba(255,130,90,.22)');gr.addColorStop(1,'rgba(255,130,90,0)');g.fillStyle=gr;g.fillRect(0,BHZ-160,BGW,200);
  return c}
// ---------------------------------------------------------------- hook / title
function sTitle(t,sc){const t0=sc[1],l=LN[3];const ta=wt(l,'North'),tv=wt(l,'versus'),tf=wt(l,'Europe');
  vsPanels(t,t0,{flagsA:TA,flagsF:TF});const qa=P(t,ta-.08,.3),qf=P(t,tf-.08,.3);
  TA.forEach((c,i)=>{const q=P(t,ta+i*.07,.28);if(q<=0)return;const x=W*(.14+.24*i),y=H*.4;ctx.save();ctx.translate(x,y);ctx.scale(eB(q),eB(q));ctx.translate(-x,-y);B(c,x,y,100,{mood:'angry',look:'r',shadow:false},t);ctx.restore()});
  TF.forEach((c,i)=>{const q=P(t,tf+i*.07,.28);if(q<=0)return;const x=W*(.14+.24*i),y=H*.665;ctx.save();ctx.translate(x,y);ctx.scale(eB(q),eB(q));ctx.translate(-x,-y);B(c,x,y,100,{mood:'angry',look:'l',shadow:false},t);ctx.restore()});
  txt('NORTH',W/2,H*.13,190,'#fff',{scale:lerp(2.5,1,eO(qa)),alpha:cl(qa*2),sw:24,rot:-.07,glow:'#ff3a1a'});txt('AMERICA',W/2,H*.23,190,'#fff',{scale:lerp(2.5,1,eO(P(t,ta+.08,.3))),alpha:cl(qa*2),sw:24,rot:-.07,glow:'#ff3a1a'});
  txt('EUROPE',W/2,H*.83,250,'#fff',{scale:lerp(2.5,1,eO(qf)),alpha:cl(qf*2),sw:26,rot:-.07,glow:'#3a8aff'});
  const qv=P(t,tv-.05,.3);if(qv>0){ring(t,tv,W/2,H*.535,700,'#ffd27a',.7,24);glow(W/2,H*.535,380,'#ffc83d',1);ctx.save();ctx.translate(W/2,H*.535);ctx.rotate(-.08);const s=lerp(2.4,1,eO(qv))*(1+.03*Math.sin(t*12));ctx.scale(s,s);ctx.beginPath();for(let i=0;i<18;i++){const a=i*Math.PI/9,q=i%2?120:165;ctx.lineTo(Math.cos(a)*q,Math.sin(a)*q)}ctx.closePath();ctx.fillStyle='#ffc83d';ctx.fill();ctx.lineWidth=8;ctx.strokeStyle='#000';ctx.stroke();txt('VS',0,6,140,'#fff',{sw:18});ctx.restore()}
  lightningSky(t);flash(t,ta-.05,.25);flash(t,tv-.05,.3);flash(t,tf-.05,.25);embersUp(t,'#ffb070',50,3,.7)}
// ---------------------------------------------------------------- ROUND 1: Jamaica sprinter vs German Autobahn car
function car(x,y,s,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.lineJoin='round';
  const g=ctx.createLinearGradient(0,-130,0,0);g.addColorStop(0,'#f2f4f7');g.addColorStop(.6,'#b9c0ca');g.addColorStop(1,'#6e7682');ctx.fillStyle=g;ctx.strokeStyle='#000';ctx.lineWidth=5;
  ctx.beginPath();ctx.moveTo(-300,-30);ctx.lineTo(-300,-92);ctx.quadraticCurveTo(-292,-118,-250,-120);ctx.lineTo(40,-120);ctx.quadraticCurveTo(150,-112,215,-80);ctx.quadraticCurveTo(245,-62,242,-30);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.fillStyle='rgba(150,200,255,.45)';ctx.beginPath();ctx.moveTo(40,-120);ctx.lineTo(-10,-185);ctx.lineTo(-22,-183);ctx.lineTo(22,-120);ctx.closePath();ctx.fill();ctx.stroke();
  [['#000',-86],['#DD0000',-74],['#FFCE00',-62]].forEach(([c,yy])=>{ctx.fillStyle=c;ctx.fillRect(-296,yy,520,12)});
  ctx.fillStyle='#ffe9a0';ctx.beginPath();ctx.ellipse(228,-62,12,8,0,0,7);ctx.fill();ctx.fillStyle='#c00';ctx.fillRect(-302,-84,10,22);
  [-200,135].forEach(wx=>{ctx.save();ctx.translate(wx,-22);ctx.fillStyle='#111';ctx.beginPath();ctx.arc(0,0,46,0,7);ctx.fill();ctx.fillStyle='#bfc5cc';ctx.beginPath();ctx.arc(0,0,24,0,7);ctx.fill();ctx.rotate(t*40);ctx.strokeStyle='#555';ctx.lineWidth=5;for(let k=0;k<5;k++){ctx.rotate(Math.PI*2/5);ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(0,22);ctx.stroke()}ctx.restore()});ctx.restore()}
function sRace(t,sc){const tt=Math.min(t,TF1);const go=A1;const v=2600;const off=(tt-go)*v;
  const fr=t>=TF1;CAM=cam(W/2,H/2,1.02+.06*P(tt,go,TF1-go)+(fr?.08*eO(P(t,TF1,.25)):0));
  ctx.save();applyCam(CAM,tt);
  let g=ctx.createLinearGradient(0,0,0,860);g.addColorStop(0,'#2a6fd0');g.addColorStop(.6,'#8fd0f5');g.addColorStop(1,'#ffe2b0');ctx.fillStyle=g;ctx.fillRect(-200,-200,W+400,1080);glow(W*.8,300,260,'#fff4c0',.9);
  ctx.fillStyle='#7a8fb8';ctx.beginPath();ctx.moveTo(-200,860);for(let x=-200;x<=W+200;x+=20){const u=(x+off*.05)*.004;ctx.lineTo(x,860-150-90*Math.abs(Math.sin(u))-40*Math.sin(u*2.7+1))}ctx.lineTo(W+200,860);ctx.fill();
  ctx.fillStyle='#4f7a4a';ctx.beginPath();ctx.moveTo(-200,880);for(let x=-200;x<=W+200;x+=20){const u=(x+off*.18)*.006;ctx.lineTo(x,870-40-30*Math.sin(u)-14*Math.sin(u*3.1))}ctx.lineTo(W+200,880);ctx.fill();
  for(let k=0;k<9;k++){const sp=260,x=((k*sp-off*.35)%(sp*9)+sp*9)%(sp*9)-200;ctx.fillStyle='#2f5a2a';ctx.beginPath();ctx.moveTo(x,870);ctx.lineTo(x+40,720);ctx.lineTo(x+80,870);ctx.fill()}
  // autobahn
  ctx.fillStyle='#3a3d44';ctx.fillRect(-200,880,W+400,230);ctx.fillStyle='#e8e8e8';ctx.fillRect(-200,884,W+400,6);ctx.fillRect(-200,1100,W+400,6);for(let k=0;k<12;k++){const x=((k*220-off)%(W+400)+W+400)%(W+400)-200;ctx.fillRect(x,990,110,8)}
  for(let k=0;k<3;k++){const sp=1300,x=((k*sp-off*1.0)%(sp*3)+sp*3)%(sp*3)-200;ctx.fillStyle='#3a3a40';ctx.fillRect(x+60,700,12,180);rr(x-20,620,180,96,10,'#1f4fb4','#fff',4);txt('A1',x+70,660,46,'#fff',{stroke:false});txt('AUTOBAHN',x+70,700,20,'#fff',{stroke:false,font:'X'})}
  g=ctx.createLinearGradient(0,1110,0,1700);g.addColorStop(0,'#c4453a');g.addColorStop(1,'#7a2420');ctx.fillStyle=g;ctx.fillRect(-200,1110,W+400,700);
  ctx.fillStyle='#fff';ctx.fillRect(-200,1180,W+400,8);ctx.fillRect(-200,1500,W+400,8);for(let k=0;k<12;k++){const x=((k*200-off)%(W+400)+W+400)%(W+400)-200;ctx.fillRect(x,1340,90,6)}
  ctx.fillStyle='#2f7a3a';ctx.fillRect(-200,1560,W+400,700);
  const ramp=SM(P(tt,TF1-.7,.7));const fx=W*.64;
  const jx=lerp(W*.44+55*Math.sin((tt-go)*2.3+.5),fx-112,ramp);const cx=lerp(W*.4+60*Math.sin((tt-go)*1.7+2),fx-222,ramp);
  const enter=eO(P(t,go,.35));const jX=lerp(-250,jx,enter),cX=lerp(-500,cx,enter);
  const fxx=fx+(TF1-tt)*v*.9;if(fxx<W+300){ctx.save();for(let r=0;r<20;r++)for(let c2=0;c2<2;c2++){ctx.fillStyle=(r+c2)%2?'#111':'#fff';ctx.fillRect(fxx-24+c2*24,880+r*34,24,34)}ctx.fillStyle='#111';ctx.fillRect(fxx-10,560,20,320);rr(fxx-230,560,460,90,14,'#ffc83d','#000',5);txt('FINISH',fxx,608,66,'#111',{stroke:false});ctx.restore()}
  ctx.save();ctx.globalAlpha=fr?0:.5;for(let i=0;i<24;i++){const y=600+900*rnd(i*3.1),L=200+300*rnd(i);const x=((-(tt*3000)*(0.6+rnd(i*2.2))+rnd(i*7)*3000)%(W+600)+W+600)%(W+600)-300;ctx.fillStyle='rgba(255,255,255,.6)';ctx.fillRect(x,y,L,3+4*rnd(i*5))}ctx.restore();
  const res=t>=S(7);const vib=fr?0:Math.sin(tt*45)*2;
  B('deu',cX-90,1080-118-58+vib,92,{mood:res?'happy':'angry',look:'r',rot:-.05,shadow:false},t);car(cX,1080+vib,1,tt);
  const bnc=Math.abs(Math.sin((tt-go)*15));const kyb=fr?-20:-bnc*55;const sq=fr?1:1-.12*(1-Math.min(1,bnc*4));
  for(let i=0;i<4;i++){const pt=go+Math.floor((tt-go)*15/Math.PI)*Math.PI/15-i*Math.PI/15;dustPuff(tt,pt,jX-40-(tt-pt)*v*.4,1430,90,'200,140,120',6,.5)}
  B('jam',jX,1430-100*sq+kyb,100,{mood:t>=S(8)?'sad':res?'sad':'angry',look:'r',rot:fr?.12:.18,sx:2-sq,sy:sq,gy:1430},t);
  ctx.restore();
  if(!fr)speedLines(t,.35,'255,255,255',W*.3,H*.55);
  const qg=P(t,go,.2)*(1-P(t,go+.75,.2));if(qg>0)txt('GO!',W/2,H*.38,220,'#ffc83d',{scale:eB(P(t,go,.25)),alpha:qg,sw:26});
  if(fr){const col=1-P(t,S(7)+.4,.6);ctx.save();ctx.globalCompositeOperation='color';ctx.fillStyle=`rgba(120,90,50,${.9*col})`;ctx.fillRect(0,0,W,H);ctx.restore();
    ctx.save();ctx.strokeStyle='#fff';ctx.lineWidth=28;ctx.strokeRect(14,14,W-28,H-28);ctx.restore();
    stamp('📸 PHOTO FINISH',W/2,H*.885,P(t,TF1+.05,.3)*(1-P(t,S(7)+.2,.2)),'#222',76,-.05);
    stamp('GERMANY WINS!',W/2,H*.885,P(t,wt(LN[7],'Germany')-.05,.3),EUB,100,-.08);
    const lq=P(t,TF1+.3,.3)*(1-P(t,S(7)+.4,.3));if(lq>0){ctx.save();ctx.globalAlpha=lq;ctx.strokeStyle='#ffc83d';ctx.setLineDash([18,12]);ctx.lineWidth=6;const [sx]=toScr(fx,0);ctx.beginPath();ctx.moveTo(sx,700);ctx.lineTo(sx,1560);ctx.stroke();ctx.restore()}}
  flash(t,TF1,.45)}
// ---------------------------------------------------------------- ROUND 2: Italian pizza vs Mexican sombrero shield
const SBX=W*.43;
function pizza(x,y,r,rot,glowA){ctx.save();ctx.translate(x,y);ctx.rotate(rot);if(glowA>0){ctx.shadowColor='#ffd27a';ctx.shadowBlur=50*glowA}
  ctx.fillStyle='#d9913f';ctx.beginPath();ctx.arc(0,0,r,0,7);ctx.fill();ctx.shadowBlur=0;ctx.strokeStyle='#000';ctx.lineWidth=5;ctx.stroke();
  ctx.fillStyle='#c8321e';ctx.beginPath();ctx.arc(0,0,r*.84,0,7);ctx.fill();ctx.fillStyle='#ffd65a';for(let i=0;i<9;i++){const a=i*.7,d=r*(.2+.5*rnd(i*3));ctx.beginPath();ctx.ellipse(Math.cos(a)*d,Math.sin(a)*d,r*.28,r*.2,a,0,7);ctx.fill()}
  for(let i=0;i<8;i++){const a=i*.8+.3,d=r*(.25+.45*rnd(i*7));ctx.fillStyle='#9a1a14';ctx.beginPath();ctx.arc(Math.cos(a)*d,Math.sin(a)*d,r*.12,0,7);ctx.fill();ctx.strokeStyle='rgba(0,0,0,.4)';ctx.lineWidth=2;ctx.stroke()}
  ctx.fillStyle='#2f8a3a';for(let i=0;i<4;i++){const a=i*1.6+1,d=r*.4;ctx.beginPath();ctx.ellipse(Math.cos(a)*d,Math.sin(a)*d,r*.08,r*.04,a,0,7);ctx.fill()}
  ctx.strokeStyle='rgba(120,60,20,.6)';ctx.lineWidth=3;for(let i=0;i<4;i++){ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(Math.cos(i*Math.PI/4)*r,Math.sin(i*Math.PI/4)*r);ctx.moveTo(0,0);ctx.lineTo(-Math.cos(i*Math.PI/4)*r,-Math.sin(i*Math.PI/4)*r);ctx.stroke()}ctx.restore()}
function sombreroShield(x,y,s,drip){ctx.save();ctx.translate(x,y);ctx.rotate(Math.PI/2);ctx.scale(s,s);ctx.lineWidth=6;ctx.strokeStyle='#000';
  ctx.fillStyle='#d9a441';ctx.beginPath();ctx.ellipse(0,0,270,150,0,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='rgba(120,70,20,.25)';ctx.beginPath();ctx.ellipse(0,40,230,100,0,0,7);ctx.fill();
  ctx.strokeStyle='#b5402b';ctx.lineWidth=8;ctx.beginPath();for(let k=0;k<=24;k++){const a=Math.PI*2*k/24,rr_=k%2?205:225;ctx.lineTo(Math.cos(a)*rr_,Math.sin(a)*rr_*.62)}ctx.stroke();
  ctx.fillStyle='#e7b552';ctx.strokeStyle='#000';ctx.lineWidth=6;ctx.beginPath();ctx.moveTo(-120,0);ctx.bezierCurveTo(-110,-230,110,-230,120,0);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.fillStyle='#b5402b';ctx.fillRect(-108,-48,216,30);ctx.fillStyle='#2f8a3a';for(let k=-3;k<=3;k++){ctx.beginPath();ctx.arc(k*30,-33,7,0,7);ctx.fill()}ctx.restore();
  if(drip>0){ctx.save();ctx.fillStyle='#ffd65a';ctx.strokeStyle='#c99a20';ctx.lineWidth=3;for(let i=0;i<7;i++){const yy=y-200+i*62,len=(40+90*rnd(i*3))*drip;ctx.beginPath();ctx.ellipse(x+140*s,yy,26,20,0,0,7);ctx.fill();ctx.fillRect(x+130*s+((i%3)-1)*8,yy,16,len);ctx.beginPath();ctx.arc(x+138*s+((i%3)-1)*8,yy+len,10,0,7);ctx.fill()}ctx.restore()}}
function sAct2(t,sc){const T0=A2,TI=T0+1.55;const res=t>=S(12);
  const P0=[W*.8,GY-120],P1=[W*.8,620],P2=[SBX+260,GY-300];let px,py,pr=t*14,gA=0,ps=130;
  if(t<T0+.85){const k=eO(P(t,T0,.85));px=P0[0];py=lerp(P0[1],P1[1],k);ps=lerp(40,130,k);gA=1}else{const k=P(t,T0+.85,TI-T0-.85),ke=k*k;px=lerp(P1[0],P2[0],ke);py=lerp(P1[1],P2[1],ke)-Math.sin(k*Math.PI)*160;gA=1-k;pr=t*22}
  let c=cam(W*.6,GY-380,.98);const ci=cam(SBX+60,GY-300,1.38,-.03),cb=cam(W/2,GY-260,1.06);
  if(t>=T0+.85)c=cmix(c,cam(lerp(W*.6,SBX+100,.6),GY-330,1.15),eIO(P(t,T0+.85,TI-T0-.85)));if(t>=TI)c=cmix(ci,cb,eIO(P(t,TI+.15,1.1)));if(res)c=cmix(c,cam(W/2,GY-R0-40,1.1),eIO(P(t,S(12),.6)));
  CAM=c;drawArena(t);ctx.save();applyCam(CAM,t);backRow(t,['mex','ita'],{mood:'angry'});
  const sy=lerp(GY+300,GY-280,eB(P(t,T0+.3,.55)));const sh=t>=TI&&t<TI+.4?Math.sin(t*90)*8*(1-P(t,TI,.4)):0;
  duel(t,'mex','ita',{fa:tt=>res?lineMood('mex',tt,'smug'):(tt>=TI?'happy':'angry'),fb:tt=>tt>=S(13)?'sad':res?'sad':'angry',la:'r',lb:t>=T0+.85&&t<TI?'l':'u'});
  if(t>=T0+.3)sombreroShield(SBX+sh,sy,1,t>=TI?eO(P(t,TI,1.2)):0);
  if(t<TI){glow(px,py,ps*1.8,'#ffd27a',gA*.7);pizza(px,py,ps,pr,gA)}
  if(t>=TI){for(let i=0;i<22;i++){const d=t-TI;const vx=150+800*rnd(i*3.3),vy=-500-900*rnd(i*5.1);const x=P2[0]+vx*d,y=P2[1]+(rnd(i*9)-.5)*200+vy*d+1700*d*d;if(y>GY+40)continue;ctx.save();ctx.translate(x,y);ctx.rotate(d*8*rnd(i));
      if(i%3===0){ctx.fillStyle='#9a1a14';ctx.beginPath();ctx.arc(0,0,20,0,7);ctx.fill();ctx.strokeStyle='#000';ctx.lineWidth=3;ctx.stroke()}else if(i%3===1){ctx.fillStyle='#ffd65a';ctx.beginPath();ctx.ellipse(0,0,30,14,0,0,7);ctx.fill()}else{ctx.fillStyle='#d9913f';ctx.beginPath();ctx.moveTo(0,-30);ctx.lineTo(26,20);ctx.lineTo(-26,20);ctx.closePath();ctx.fill();ctx.strokeStyle='#000';ctx.lineWidth=3;ctx.stroke()}ctx.restore()}
    dustPuff(t,TI,P2[0]+20,P2[1],380,'255,214,120',16,1.2);sparks(t,TI,P2[0],P2[1],480);ring(t,TI,P2[0],P2[1],650,'#fff',.55,24)}
  ctx.restore();if(t>=T0+.85&&t<TI)speedLines(t,.35*P(t,T0+.85,.3));
  if(impactFrame(t,TI)){ctx.fillStyle='rgba(255,255,255,.85)';ctx.fillRect(0,0,W,H)}flash(t,TI,.35);
  stamp('BLOCKED!',W/2,H*.3,P(t,S(12)-.05,.3)*(1-P(t,S(13)+.3,.25)),ASIA,120,-.08)}
// ---------------------------------------------------------------- ROUND 3: French baguette missile vs Canadian slapshot
function baguette(x,y,rot,t,trail){ctx.save();ctx.translate(x,y);ctx.rotate(rot);
  if(trail){ctx.save();ctx.globalCompositeOperation='lighter';for(let i=0;i<14;i++){const k=i/14;ctx.fillStyle=`rgba(255,${(180-k*140)|0},40,${(1-k)*.5})`;ctx.beginPath();ctx.arc(110+k*200+(rnd(i+Math.floor(t*30))-.5)*16,(rnd(i*3+Math.floor(t*30))-.5)*24,30*(1-k*.6),0,7);ctx.fill()}ctx.restore()}
  const g=ctx.createLinearGradient(0,-26,0,26);g.addColorStop(0,'#f0c070');g.addColorStop(1,'#b0702a');ctx.fillStyle=g;ctx.strokeStyle='#000';ctx.lineWidth=5;ctx.beginPath();ctx.ellipse(0,0,120,26,0,0,7);ctx.fill();ctx.stroke();
  ctx.strokeStyle='#f8e0a8';ctx.lineWidth=5;for(let k=-3;k<=3;k++){ctx.beginPath();ctx.moveTo(k*30-10,-12);ctx.lineTo(k*30+12,10);ctx.stroke()}ctx.restore()}
function hockeyStick(px,py,a){ctx.save();ctx.translate(px,py);ctx.rotate(a);ctx.lineCap='round';ctx.strokeStyle='#000';ctx.lineWidth=22;ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(0,250);ctx.stroke();ctx.strokeStyle='#c58b4a';ctx.lineWidth=14;ctx.stroke();
  ctx.fillStyle='#c58b4a';ctx.strokeStyle='#000';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(-6,238);ctx.lineTo(80,250);ctx.quadraticCurveTo(92,262,80,272);ctx.lineTo(-8,268);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#111';ctx.fillRect(-9,-4,18,60);ctx.restore()}
function sAct3(t,sc){const T0=A3,TL=T0+.4,TM=T0+.95,TH=T0+1.35;const res=t>=S(17);
  const sx0=RX-R0,sy0=GY-R0-40;let bx,by,br=0,shown=t>=TL&&t<TH;
  if(t<TM){const k=P(t,TL,TM-TL);bx=lerp(sx0,LX+R0+70,k);by=sy0+Math.sin(k*Math.PI)*-60+k*60}else{const k=P(t,TM,TH-TM);bx=lerp(LX+R0+70,RX-R0*.4,k);by=lerp(sy0+60,GY-R0-30,k)-Math.sin(k*Math.PI)*120;br=Math.PI+(t-TM)*30}
  let c=cam(W/2,GY-R0-60,1.1);if(shown)c=cam(lerp(W*.5,bx,.35),GY-R0-60,1.22);if(t>=TH)c=cmix(cam(W*.7,GY-R0-30,1.3,.02),cam(W/2,GY-R0-40,1.1),eIO(P(t,TH+.3,1)));if(t<TL)c=cmix(cam(W/2,GY-R0-40,1.0),cam(W/2,GY-R0-60,1.1),eIO(P(t,T0,.4)));
  CAM=c;drawArena(t);ctx.save();applyCam(CAM,t);backRow(t,['can','fra'],{mood:'angry'});
  // stick angle: rest -> windup -> swing
  let a=-.5;if(t>=TL)a=lerp(-.5,-2.3,eO(P(t,TL,TM-.12-TL)));if(t>=TM-.12)a=lerp(-2.3,.9,eO(P(t,TM-.12,.2)));if(t>=TM+.3)a=lerp(.9,-.5,eIO(P(t,TM+.3,.6)));
  B('can',LX,GY-R0+idle(t,'can'),R0,{mood:res?'smug':t>=TM?'happy':'angry',look:'r'},t);hockeyStick(LX+R0*.75,GY-R0-30,-a);
  const kb=eO(P(t,TH,.5));const fxp=lerp(RX,W*.88,kb),frot=kb*.5*(1-P(t,S(18)-.3,.5));
  B('fra',fxp,GY-R0+idle(t,'fra'),R0,{mood:t>=S(18)?'angry':t>=TH?'closed':'angry',look:'l',rot:frot,sx:t>=T0&&t<TL?1.05:1},t);
  if(t>=T0&&t<TL+.1){glow(sx0,sy0,90,'#ff9a40',P(t,T0,.3))}
  if(shown)baguette(bx,by,br,t,true);
  sparks(t,TM,LX+R0+70,sy0+60,380,'255,240,180',26,.5);ring(t,TM,LX+R0+70,sy0+60,380,'#fff',.4,16);
  sparks(t,TH,RX-R0*.4,GY-R0-30,500);ring(t,TH,RX-R0*.4,GY-R0-30,600,'#ffc83d',.5,20);dustPuff(t,TH,RX,GY,200);
  if(t>=TH){for(let i=0;i<10;i++){const d=t-TH;const x=RX-R0*.4+(rnd(i)-.3)*600*d,y=GY-R0-30-500*d*rnd(i*3)+1500*d*d;if(y>GY)continue;ctx.fillStyle='#e8c080';ctx.beginPath();ctx.arc(x,y,8+8*rnd(i*5),0,7);ctx.fill()}}
  ctx.restore();if(t>=TM&&t<TH)speedLines(t,.4);flash(t,TM,.25);flash(t,TH,.3);
  stamp('SLAPSHOT!',W*.5,H*.3,P(t,TH+.05,.3)*(1-P(t,S(17)+.1,.2)),'#c0201a',130,-.1);
  stamp('N. AMERICA LEADS!',W/2,H*.3,P(t,wt(LN[17],'North')-.05,.3)*(1-P(t,S(18)+.4,.25)),ASIA,80,-.08)}
// ---------------------------------------------------------------- ROUND 4: American eagles vs Big Ben
function baldEagle(x,y,s,t,i){const f=Math.sin(t*22+i*1.7);ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.strokeStyle='#000';ctx.lineWidth=4/s;
  [1,-1].forEach(sd=>{ctx.beginPath();ctx.moveTo(-10,0);ctx.quadraticCurveTo(-30,-50*f*sd-10,-80,-90*f*sd);ctx.quadraticCurveTo(-60,-30*f*sd,-20,10);ctx.closePath();ctx.fillStyle=sd>0?'#6a4422':'#4a2e16';ctx.fill();ctx.stroke()});
  ctx.fillStyle='#5a3a1e';ctx.beginPath();ctx.ellipse(0,4,46,18,0,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#fff';ctx.beginPath();ctx.moveTo(-40,4);ctx.lineTo(-72,-8);ctx.lineTo(-72,18);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(46,-4,17,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#ffc83d';ctx.beginPath();ctx.moveTo(60,-8);ctx.lineTo(82,2);ctx.lineTo(58,8);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#000';ctx.beginPath();ctx.arc(50,-8,3.5,0,7);ctx.fill();ctx.restore()}
function bigBen(x,gy,s,t){ctx.save();ctx.translate(x,gy);ctx.scale(s,s);ctx.lineJoin='round';ctx.strokeStyle='#000';ctx.lineWidth=6;
  const g=ctx.createLinearGradient(-90,0,90,0);g.addColorStop(0,'#e2cf9e');g.addColorStop(.6,'#c4ab72');g.addColorStop(1,'#8f7a4a');ctx.fillStyle=g;
  ctx.beginPath();ctx.rect(-90,-520,180,520);ctx.fill();ctx.stroke();ctx.beginPath();ctx.rect(-104,-700,208,180);ctx.fill();ctx.stroke();
  ctx.strokeStyle='rgba(80,60,30,.55)';ctx.lineWidth=4;for(let k=-2;k<=2;k++){ctx.beginPath();ctx.moveTo(k*34,-500);ctx.lineTo(k*34,-20);ctx.stroke()}for(let y=-480;y<0;y+=80){ctx.beginPath();ctx.moveTo(-90,y);ctx.lineTo(90,y);ctx.stroke()}
  ctx.fillStyle='#f4f1e6';ctx.strokeStyle='#000';ctx.lineWidth=6;ctx.beginPath();ctx.arc(0,-610,72,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#d4af37';ctx.beginPath();ctx.arc(0,-610,72,0,7);ctx.lineWidth=10;ctx.strokeStyle='#d4af37';ctx.stroke();ctx.lineWidth=6;ctx.strokeStyle='#000';ctx.beginPath();ctx.arc(0,-610,77,0,7);ctx.stroke();
  for(let k=0;k<12;k++){const a=k*Math.PI/6;ctx.fillStyle='#222';ctx.fillRect(Math.cos(a)*58-3,-610+Math.sin(a)*58-3,6,6)}
  ctx.strokeStyle='#111';ctx.lineCap='round';ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(0,-610);ctx.lineTo(0,-660);ctx.stroke();ctx.lineWidth=6;ctx.beginPath();ctx.moveTo(0,-610);ctx.lineTo(40,-600);ctx.stroke();
  ctx.fillStyle='#3d4a44';ctx.strokeStyle='#000';ctx.lineWidth=6;ctx.beginPath();ctx.moveTo(-110,-700);ctx.lineTo(-70,-820);ctx.lineTo(70,-820);ctx.lineTo(110,-700);ctx.closePath();ctx.fill();ctx.stroke();ctx.beginPath();ctx.moveTo(-50,-820);ctx.lineTo(0,-1000);ctx.lineTo(50,-820);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.fillStyle='#d4af37';ctx.beginPath();ctx.arc(0,-1005,10,0,7);ctx.fill();ctx.restore()}
function sAct4(t,sc){const T0=A4,TI=T0+1.3;const res=t>=S(22);const UKX=W*.8,USX=W*.2;
  const my=t<T0+.55?-1700:lerp(-1700,0,Math.pow(P(t,T0+.55,TI-T0-.55),2.2));
  let c=cam(W/2,GY-440,.82);if(t<T0+.4)c=cmix(cam(W*.38,GY-R0-40,1.1),c,eIO(P(t,T0,.4)));if(t>=TI)c=cmix(cam(MX,GY-400,.95,-.02),cam(W/2,GY-380,.88),eIO(P(t,TI+.2,1)));if(res)c=cmix(c,cam(W*.45,GY-R0-160,.95),eIO(P(t,S(22),.6)));
  CAM=c;drawArena(t);ctx.save();applyCam(CAM,t);backRow(t,['usa','gbr'],{mood:'angry'});
  const kb=eO(P(t,TI,.6));const ux=lerp(USX,W*.1,kb),urot=-kb*.6*(1-P(t,S(23)-.3,.5));
  B('usa',ux,GY-R0+idle(t,'usa'),R0,{mood:'normal',look:'r',rot:urot},t);
  B('gbr',UKX,GY-R0+idle(t,'gbr'),R0,{mood:t>=TI?'smug':lineMood('gbr',t,'smug'),look:t>=T0+.4&&t<TI?'u':'l'},t);
  if(t>=T0&&t<TI+.02){for(let i=0;i<7;i++){const row=Math.abs(i-3);const k=P(t,T0+row*.05,1.1);const ex=lerp(USX+40,MX-80,eO(k))-row*70,ey=GY-R0-130+(i-3)*55+Math.sin(t*6+i)*10;const ea=P(t,T0+row*.05,.15);ctx.save();ctx.globalAlpha=ea;glow(ex,ey,90,'#ff6a3a',.4);baldEagle(ex,ey,.9,t,i);ctx.restore()}}
  if(t>=TI){for(let i=0;i<30;i++){const d=t-TI;const a=rnd(i*2.1)*Math.PI*2;const x=MX-120+Math.cos(a)*d*700*rnd(i*3),y=GY-R0-130+Math.sin(a)*d*500*rnd(i*5)+300*d*d;ctx.save();ctx.globalAlpha=cl(1-d/1.3);ctx.translate(x,y);ctx.rotate(t*6+i);ctx.fillStyle=i%3?'#5a3a1e':'#fff';ctx.beginPath();ctx.ellipse(0,0,16,5,0,0,7);ctx.fill();ctx.restore()}}
  if(my>-1700)bigBen(MX,GY+my,.9,t);
  dustPuff(t,TI,MX,GY,700,'225,215,195',22,1.8);ring(t,TI,MX,GY-100,900,'#fff',.6,26);ring(t,TI+.05,MX,GY-560,700,'#ffd27a',1.2,10);ring(t,TI+.45,MX,GY-560,700,'#ffd27a',1.2,8);
  ctx.restore();if(t>=T0+.55&&t<TI)speedLines(t,.35,'255,255,255',W/2,H*.2);
  if(impactFrame(t,TI)){ctx.fillStyle='rgba(255,255,255,.9)';ctx.fillRect(0,0,W,H)}flash(t,TI,.4);
  const qb=P(t,TI+.1,.25)*(1-P(t,S(22)-.1,.2));if(qb>0)txt('BONG! 🔔',W/2,H*.3,120,'#ffd27a',{scale:eB(qb),alpha:qb,sw:16,rot:-.08});
  stamp('TWO ALL!',W/2,H*.3,P(t,wt(LN[22],'Two')-.05,.3)*(1-P(t,S(23)+.3,.25)),'#7a3cff',110,-.08)}
// ---------------------------------------------------------------- aftermath + cameo + CTA
const AFTER={usa:[.22,1.35,-1.4],can:[.1,1.12,.9],mex:[.36,1.05,2.2],jam:[.42,1.2,-.7],gbr:[.79,1.4,1.3],fra:[.93,1.08,-1],deu:[.64,1.1,.6],ita:[.58,1.3,-2]};
function sAfter(t,sc){const T0=XP;const d=t-T0;
  CAM=cmix(cam(W/2,GY-300,.9,.03),cam(W/2,GY-260,1.0),eIO(P(t,T0,3)));drawArena(t,.25);ctx.save();applyCam(CAM,t);
  for(const c of [...TA,...TF]){const [fx,sz,rot]=AFTER[c];const R=c===TA[0]||c===TF[0]?R0:110;const k=eO(P(t,T0,.7));const gy=GY-(sz<1.2?150:0)+(sz>=1.3?40:0);
    const x=W*fx,y=gy-R-Math.sin(P(t,T0,.7)*Math.PI)*220*(1-k);B(c,x,y,R,{mood:'closed',look:fx<.5?'r':'l',rot,gy},t);
    if(d>.8){for(let s=0;s<3;s++){const a=t*4+s*2.1;txt('⭐',x+Math.cos(a)*R*.7,y-R*1.05+Math.sin(a)*R*.18,R*.32,'#fff',{stroke:false})}}}
  // cameo: Asia (China) & Africa (Nigeria) hop in
  [['chn',S(29)-.45,-1,'#ff6a3a','TEAM ASIA'],['nga',S(30)-.45,1,'#2fd36f','TEAM AFRICA']].forEach(([c,ts,sd,col,lab])=>{const q=P(t,ts,.5);if(q<=0)return;const xe=W/2+sd*W*.2,xs=W/2+sd*W*.8;const x=lerp(xs,xe,eO(q)),gy=GY+170;const hop=Math.sin(q*Math.PI)*260;const R=120;
    glow(x,gy-R,R*2,col,.5*q);B(c,x,gy-R-hop+idle(t,c)*(q>=1?1:0),R,{mood:'smug',look:sd<0?'r':'l',gy},t);if(q>=1){const [sx,sy]=toScr(x,gy+40);nameTagC(lab,col,sx,sy,P(t,ts+.5,.3))}});
  ctx.restore();
  const [jx,jy]=toScr(W/2,GY-R0);explosion(t,T0,jx,jy,900);ring(t,T0,jx,jy,1100,'#fff',.8,40);
  if(d<3.2){for(let i=0;i<22;i++){const a=rnd(i*3.7)*Math.PI*2;const r=(200+600*rnd(i*1.3))*eO(cl(d/2.4));const x=W/2+Math.cos(a)*r,y=H*.62+Math.sin(a)*r*.55-d*40;const s=(240+180*rnd(i*5.1))*(1+d*.25);
    ctx.fillStyle=`rgba(${120+60*rnd(i)|0},${110+50*rnd(i)|0},${120+50*rnd(i)|0},${.85*(1-cl((d-.6)/2.4))})`;ctx.beginPath();ctx.arc(x,y,s,0,7);ctx.fill()}}
  const fa=1-P(t,T0,.9);if(fa>0){ctx.fillStyle=`rgba(255,255,255,${fa})`;ctx.fillRect(0,0,W,H)}
  stamp('DRAW AGAIN?!',W/2,H*.3,P(t,wt(LN[28],'draw')-.05,.3)*(1-P(t,S(29)+.1,.25)),'#7a3cff',110,-.1)}
function nameTagC(lab,col,x,y,q){if(q<=0)return;const s=34,w=tw(lab,s)+60;ctx.save();ctx.globalAlpha*=q;ctx.translate(x,y);ctx.scale(eB(q),eB(q));rr(-w/2,-30,w,60,30,col,'#000',4);txt(lab,0,2,s,'#fff',{sw:6});ctx.restore()}
function sCta(t,sc){const T0=sc[1];CAM=cam(W/2,GY-260,1.0);drawArena(t,.35);
  ctx.save();applyCam(CAM,t);const k=eB(P(t,T0,.5));
  TA.forEach((c,i)=>{const x=W*(.075+.12*i),R=i===0?92:70;const j=Math.abs(Math.sin(t*6+i))*30;B(c,x,GY-R-j*k,R,{mood:'happy',look:'r',gy:GY},t)});
  TF.forEach((c,i)=>{const x=W*(.925-.12*i),R=i===0?92:70;const j=Math.abs(Math.sin(t*6+i+1))*30;B(c,x,GY-R-j*k,R,{mood:'happy',look:'l',gy:GY},t)});ctx.restore();
  const l=LN[31];const q1=P(t,T0+.05,.35);txt('WHO REALLY WINS?',W/2,H*.2,104,'#ffc83d',{scale:eB(q1),alpha:q1,sw:16,glow:'#ff9a00'});
  const tc=wt(l,'Comment'),ta=wt(l,'North'),tf=wt(l,'Europe'),tl=wt(l,'follow');
  [[ta,'🔴 N. AMERICA',ASIA,W*.28],[tf,'🔵 EUROPE',EUB,W*.75]].forEach(([tt,s,col,x],i)=>{const q=P(t,tt-.08,.3);if(q<=0)return;const pul=1+.05*Math.sin(t*8+i*Math.PI);const sz=52,w=tw(s,sz)+80;ctx.save();ctx.translate(x,H*.31);ctx.scale(eB(q)*pul,eB(q)*pul);ctx.shadowColor=col;ctx.shadowBlur=40;rr(-w/2,-62,w,124,62,col,'#000',7);ctx.shadowBlur=0;txt(s,0,4,sz,'#fff',{sw:9});ctx.restore()});
  const qc=P(t,tc-.05,.3);if(qc>0)txt('COMMENT BELOW 👇',W/2,H*.41,72,'#fff',{scale:eB(qc),sw:12});
  const qf=P(t,tl-.05,.3);if(qf>0){const lab='🔔 FOLLOW FOR THE WORLD TOURNAMENT',sz=40,w=tw(lab,sz,'X')+80;ctx.save();ctx.translate(W/2,H*.5);const s=eB(qf)*(1+.04*Math.sin(t*10));ctx.scale(s,s);rr(-w/2,-58,w,116,58,'#fff','#000',6);txt(lab,0,4,sz,'#111',{stroke:false,font:'X'});ctx.restore()}
  embersUp(t,'#ffd27a',40,11,.6)}
