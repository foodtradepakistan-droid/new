// ====================================================================== WW1 ENGINE
const SH=DATA.SHOTS,GEO=DATA.GEO,ENT=DATA.ENT,JOIN=DATA.JOIN,CAPS=DATA.CAP;const END=TL.end;
const BLUE='#4a7fd6',LBLUE='#86a9e0',REDC='#d6453d',PARCH='#cbbd98',OUTC='#7a5656',SURR='#8f7f7f';
const NAMES={auh:'AUSTRIA-HUNGARY',ger:'GERMANY',gerw:'GERMANY',rue:'RUSSIA',sov:'SOVIET RUSSIA',fra:'FRANCE',fraw:'FRANCE',gbr:'BRITAIN',gbrw:'BRITAIN',srb:'SERBIA',bel:'BELGIUM',ita:'ITALY',ott:'OTTOMANS',aus:'AUSTRALIA',mex:'MEXICO',usa:'USA',bgr:'BULGARIA',rou:'ROMANIA'};
// ---- shots timing
const SORDER=[],SL={};LINES.forEach(l=>{if(!SL[l.shot]){SL[l.shot]=[];SORDER.push(l.shot)}SL[l.shot].push(l)});
const SHOT={};SORDER.forEach((id,i)=>{const prev=i?SL[SORDER[i-1]]:null;SHOT[id]={id,s:i?prev[prev.length-1].end+.15:0,lines:SL[id],...SH[id]}});
SORDER.forEach((id,i)=>{SHOT[id].e=i<SORDER.length-1?SHOT[SORDER[i+1]].s:END});
function cueT(sh,c){if(c===undefined||c===null)return sh.s;if(typeof c==='number')return sh.s+c;let [w,n]=c.split('#');n=+(n||0);let k=0;
  for(const l of sh.lines)for(const x of l.words){if(x.w.replace(/[^\w'-]/g,'').toLowerCase().startsWith(w.toLowerCase())){if(k===n)return x.t-.05;k++}}return sh.s}
function firstSpeak(sh,code){const l=sh.lines.find(l=>l.spk===code);return l?l.start-.35:sh.s}
const curShot=t=>{let r=SHOT[SORDER[0]];for(const id of SORDER)if(t>=SHOT[id].s)r=SHOT[id];return r};
// ---- old film overlay
let GRAIN=null;function grain(){if(GRAIN)return GRAIN;const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');const d=g.createImageData(256,256);for(let i=0;i<d.data.length;i+=4){const v=Math.random()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=22}g.putImageData(d,0,0);GRAIN=c;return c}
function film(t){ctx.save();ctx.globalCompositeOperation='multiply';ctx.fillStyle='rgba(238,214,170,.55)';ctx.fillRect(0,0,W,H);ctx.globalCompositeOperation='source-over';
  const g=grain();const ox=Math.floor(rnd(Math.floor(t*24))*256),oy=Math.floor(rnd(Math.floor(t*24)+.5)*256);ctx.globalAlpha=.55;for(let x=-ox;x<W;x+=256)for(let y=-oy;y<H;y+=256)ctx.drawImage(g,x,y);
  ctx.globalAlpha=1;const k=Math.floor(t*12);if(rnd(k*3.3)>.6){const x=W*rnd(k*7.1);ctx.strokeStyle='rgba(255,255,255,.18)';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x+rnd(k)*20-10,H);ctx.stroke()}
  const vg=ctx.createRadialGradient(W/2,H/2,Math.min(W,H)*.35,W/2,H/2,Math.max(W,H)*.72);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(20,10,0,.6)');ctx.fillStyle=vg;ctx.fillRect(0,0,W,H);ctx.restore()}
// ---- WW1 icons
function biplane(x,y,s,col,dir=1){ctx.save();ctx.translate(x,y);ctx.scale(dir*s/100,s/100);ctx.fillStyle=col;ctx.strokeStyle=col;ctx.lineWidth=3;
  ctx.beginPath();ctx.moveTo(-40,0);ctx.quadraticCurveTo(-10,-10,34,-4);ctx.lineTo(40,4);ctx.quadraticCurveTo(0,8,-40,4);ctx.fill();
  ctx.fillRect(-14,-20,40,5);ctx.fillRect(-12,6,36,4);[-8,14].forEach(x=>{ctx.beginPath();ctx.moveTo(x,-16);ctx.lineTo(x,7);ctx.stroke()});
  ctx.beginPath();ctx.moveTo(-40,0);ctx.lineTo(-46,-14);ctx.lineTo(-34,-2);ctx.fill();ctx.beginPath();ctx.ellipse(42,0,2,10+3*Math.sin(Date.now()),0,0,7);ctx.globalAlpha=.6;ctx.stroke();ctx.restore()}
function mk1tank(x,y,s,col='#3b3f2a'){ctx.save();ctx.translate(x,y);ctx.scale(s/100,s/100);ctx.fillStyle=col;ctx.strokeStyle='#000';ctx.lineWidth=4;
  ctx.beginPath();ctx.moveTo(-60,10);ctx.quadraticCurveTo(-58,-30,-20,-34);ctx.lineTo(40,-34);ctx.quadraticCurveTo(66,-30,62,6);ctx.lineTo(48,30);ctx.lineTo(-40,30);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.fillStyle='#2a2d1e';rr(-14,-14,30,22,4,'#2a2d1e','#000',3);ctx.fillRect(14,-6,26,5);ctx.fillStyle='#000';for(let i=0;i<9;i++){ctx.fillRect(-50+i*12,24,6,6)}ctx.restore()}
function dreadnought(x,y,s,col){ctx.save();ctx.translate(x,y);ctx.scale(s/100,s/100);ctx.fillStyle=col;ctx.beginPath();ctx.moveTo(-60,0);ctx.lineTo(60,0);ctx.lineTo(50,14);ctx.lineTo(-54,14);ctx.closePath();ctx.fill();
  ctx.fillRect(-20,-14,36,14);ctx.fillRect(-8,-34,6,20);ctx.fillRect(4,-30,6,16);ctx.fillRect(-44,-8,16,8);ctx.fillRect(30,-8,16,8);ctx.fillRect(-58,-6,16,3);ctx.fillRect(44,-6,18,3);ctx.restore()}
function liner(x,y,s,col,tilt=0){ctx.save();ctx.translate(x,y);ctx.rotate(tilt);ctx.scale(s/100,s/100);ctx.fillStyle=col;ctx.beginPath();ctx.moveTo(-64,-4);ctx.lineTo(64,-4);ctx.lineTo(56,14);ctx.lineTo(-58,14);ctx.closePath();ctx.fill();
  ctx.fillRect(-46,-16,92,12);for(let i=0;i<4;i++)ctx.fillRect(-30+i*18,-32,9,16);ctx.restore()}
function uboat(x,y,s,col){ctx.save();ctx.translate(x,y);ctx.scale(s/100,s/100);ctx.fillStyle=col;rr(-60,-8,120,18,9,col);ctx.fillRect(-8,-22,20,14);ctx.fillRect(4,-40,3,18);ctx.restore()}
function taxi(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s/100,s/100);ctx.fillStyle='#3a2a1a';ctx.strokeStyle='#000';ctx.lineWidth=4;
  ctx.beginPath();ctx.moveTo(-70,10);ctx.lineTo(-70,-14);ctx.lineTo(-40,-18);ctx.lineTo(-30,-40);ctx.lineTo(20,-40);ctx.lineTo(30,-14);ctx.lineTo(70,-10);ctx.lineTo(70,10);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.fillStyle='#c9b37a';ctx.fillRect(-26,-36,18,18);ctx.fillRect(-4,-36,20,18);ctx.fillStyle='#111';[-45,45].forEach(xx=>{ctx.beginPath();ctx.arc(xx,12,16,0,7);ctx.fill();ctx.fillStyle='#777';ctx.beginPath();ctx.arc(xx,12,6,0,7);ctx.fill();ctx.fillStyle='#111'});
  txt('TAXI',22,-2,18,'#c9b37a',{stroke:false});ctx.restore()}
function eiffel(x,y,h,col){ctx.save();ctx.fillStyle=col;ctx.beginPath();ctx.moveTo(x-h*.28,y);ctx.quadraticCurveTo(x-h*.06,y-h*.45,x-h*.02,y-h);ctx.lineTo(x+h*.02,y-h);ctx.quadraticCurveTo(x+h*.06,y-h*.45,x+h*.28,y);ctx.lineTo(x+h*.15,y);ctx.quadraticCurveTo(x,y-h*.2,x-h*.15,y);ctx.fill();ctx.fillRect(x-h*.14,y-h*.42,h*.28,h*.03);ctx.restore()}
// ---- WW1 environment (no modern jets/tanks)
function biplanes(t,gy,seed){for(let i=0;i<2;i++){const per=13+i*5,ph=((t+seed*1.7+i*6)%per)/per;const dir=i%2?-1:1;const y=gy*(.2+.15*i)+Math.sin(t*2+i)*8;const x=dir>0?lerp(-W*.1,W*1.1,ph):lerp(W*1.1,-W*.1,ph);biplane(x,y,(V?70:90)*(1-.2*i),'#1a140e',dir)}}
function envWW(t,o){const {key,ac,gy,seed,flagCode,t0,dur,dim}=o;const z=1+.04*P(t,t0,dur);ctx.save();ctx.translate(W/2,gy);ctx.scale(z,z);ctx.translate(-W/2,-gy);
  ctx.drawImage(skyCanvas(key,ac,gy),0,0);const cl_=cloud();for(let i=0;i<5;i++){const x=((rnd(i+seed)*W*1.4+t*(5+i*3))%(W*1.4))-W*.3,y=gy*(.1+.13*i);ctx.globalAlpha=.2;ctx.drawImage(cl_,x,y,(V?420:600)*(1+.2*i),(V?130:190)*(1+.2*i))}ctx.globalAlpha=1;
  if(flagCode){const fw=V?W*1.05:W*.62,fh=fw*.62;wavingFlag(flagCode,(W-fw)/2,gy*(V?.16:.1),fw,fh,t,.28)}
  flak(t,gy,seed);searchlights(t,gy,'#ffe6b0');biplanes(t,gy,seed);
  strip(ridge(key+'f',gy,H*.14,mix(mix(ac,'#1a2433',.6),'#000',.35),seed,70,false),t*5+seed*100);strip(ridge(key+'n',gy,H*.06,'#0a0806',seed+5,40,true),t*10+seed*50);
  ctx.restore();if(dim){ctx.fillStyle=`rgba(0,0,0,${dim})`;ctx.fillRect(0,0,W,H)}}
function mudGround(t,gy){const g=ctx.createLinearGradient(0,gy,0,H);g.addColorStop(0,'#3a2d1f');g.addColorStop(1,'#1c140c');ctx.fillStyle=g;ctx.fillRect(0,gy,W,H-gy);
  ctx.fillStyle='rgba(0,0,0,.35)';for(let i=0;i<9;i++){const x=W*rnd(i*3.1),y=gy+(H-gy)*(.15+.6*rnd(i*5.7)),r=40+80*rnd(i);ctx.beginPath();ctx.ellipse(x,y,r,r*.25,0,0,7);ctx.fill()}}
function wire(x0,x1,y,col='#1a1410'){ctx.save();ctx.strokeStyle=col;ctx.lineWidth=3;for(let x=x0;x<x1;x+=120){ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+8,y-50);ctx.stroke();ctx.beginPath();ctx.moveTo(x+60,y);ctx.lineTo(x+52,y-50);ctx.stroke()}
  ctx.lineWidth=2;ctx.beginPath();for(let x=x0;x<x1;x+=6){const yy=y-25+Math.sin(x*.21)*14;x===x0?ctx.moveTo(x,yy):ctx.lineTo(x,yy)}ctx.stroke();ctx.beginPath();for(let x=x0;x<x1;x+=6){const yy=y-38+Math.cos(x*.17)*10;x===x0?ctx.moveTo(x,yy):ctx.lineTo(x,yy)}ctx.stroke();ctx.restore()}
// ---- generic ball presence for stage shots
function stageBalls(sh,t){const list=sh.balls.map(b=>({code:b[0],x:b[1],y:b[2],cue:b[3]}));const n=list.length;
  if(n>=5){list.forEach((b,i)=>{if(V){const r1=Math.ceil(n/2);const row=i<r1?0:1,k=row?i-r1:i,m=row?n-r1:r1;b.x=(k+.5)/m;b.y=row?.68:.52}else{b.x=(i+.5)/n;b.y=.74}})}
  const R=n>=5?(V?78:88):(V?125:150);
  return list.map(b=>{let tin=b.cue==='hide'?firstSpeak(sh,b.code):b.cue?cueT(sh,b.cue):sh.s;return {...b,R,tin}})}
function speakerBubble(t,sh,bs){const l=curLine(t);if(!l||l.spk==='n'||l.shot!==sh.id)return;const b=bs.find(z=>z.code===l.spk||(sh.swap&&z.code===sh.swap[0]&&l.spk===sh.swap[1]));if(!b)return;
  const bx=b.X,by=b.Y-b.R;const w=V?W*.8:W*.42;lineBubble(l,t,cl(bx-w/2,24,W-w-24),Math.max(V?H*.18:H*.06,by-b.R*1.1-(V?170:150)),w,bx,by-b.R*.15,V?52:46)}
function drawStageBalls(sh,t,gyAbs,opts={}){const bs=stageBalls(sh,t);const l=curLine(t);
  bs.forEach(b=>{const p=P(t,b.tin,.45);if(p<=0)return;let code=b.code;let rot=0,scale=1;
    if(sh.swap&&code===sh.swap[0]){const ts=cueT(sh,sh.swap[2]);if(t>=ts)code=sh.swap[1];const k=t-ts;if(k>-.3&&k<.5){rot=(1-Math.abs(k)/.5)*Math.PI*2*(k<0?-1:1)*.5;flash(t,ts,.25,'255,60,40')}}
    let X=W*b.x,Y=(opts.yfix?H*opts.yfix:H*b.y);if(opts.xoff)X+=opts.xoff(b,t);
    const ln=l&&l.shot===sh.id&&(l.spk===b.code||l.spk===code)?l:null;let mood=ln&&ln.mood?ln.mood:'normal';
    const spk=sh.lines.filter(z=>z.spk===b.code||z.spk===code).filter(z=>z.end<t);if(!ln&&spk.length){mood=spk[spk.length-1].mood||'normal'}
    const look=X<W*.45?'r':X>W*.55?'l':'c';b.X=X;b.Y=Y;
    if(sh.spot&&l&&l.shot===sh.id&&l.spk!=='n'&&!ln){ctx.save();ctx.globalAlpha=.55}
    ball(code,X,Y-b.R-(1-eB(p))*H*.4,b.R,{mood,look,talk:talk(l?l.spk:'',t)*(ln?1:0),rot,gy:Y,shAlpha:p},t);
    if(sh.spot&&l&&l.shot===sh.id&&l.spk!=='n'&&!ln)ctx.restore();
    if(ln&&sh.spot){txt(NAMES[code],X,Y+(V?40:44),V?34:36,GOLD,{sw:6})}});
  return bs}
// ====================================================================== MAP
const KX=Math.cos((DATA.KLAT||48)*Math.PI/180);
function camAt(sh,t){const ks=(V&&sh.camV?sh.camV:sh.cam).map(k=>({t:cueT(sh,k[0]),x:k[1]*KX,y:-k[2],z:k[3]}));let c=ks[0];for(let i=1;i<ks.length;i++){const k=ks[i];if(t>=k.t){const p=eIO(P(t,k.t,1.6));c={x:lerp(c.x,k.x,p),y:lerp(c.y,k.y,p),z:lerp(c.z,k.z,p)}}}
  const drift=1+.03*P(t,sh.s,sh.e-sh.s);return {x:c.x,y:c.y,z:c.z*drift}}
let CAM;function S(lon,lat){const sc=(V?W/22:W/38)*CAM.z;return [W/2+(lon*KX-CAM.x)*sc,H*.48+(-lat-CAM.y)*sc]}
function SX(x,y){const sc=(V?W/22:W/38)*CAM.z;return [W/2+(x-CAM.x)*sc,H*.48+(y-CAM.y)*sc]}
function sideOf(ent,date){const j=JOIN[ent];if(!j)return 'N';let s='N';for(const [d,v] of j)if(date>=d)s=v;return s}
const SIDEC={N:PARCH,A:BLUE,a:LBLUE,C:REDC,X:OUTC,S:SURR,E:BLUE,T:REDC};
function hexRgb(h){const n=parseInt(h.slice(1),16);return [n>>16&255,n>>8&255,n&255]}function mixC(a,b,k){const A=hexRgb(a),B=hexRgb(b);return `rgb(${A.map((v,i)=>Math.round(lerp(v,B[i],k))).join(',')})`}
const BIRTHC=['#e0a43a','#6fbf73','#b77fd6','#5ec2c2','#e07a9a'];
function isoColor(sh,iso,t){const ent=ENT[iso];let base=PARCH;
  if(sh.mode!=='alliances'&&ent)base=SIDEC[sideOf(ent,sh.date)];
  if(sh.mode==='1919'&&ent){const sd=sideOf(ent,sh.date);base=(sd==='C'||sd==='X')?SURR:SIDEC[sd]}
  let col=base,fl=0;
  (sh.paints||[]).forEach(pn=>{if(!ent||!pn.ents.includes(ent))return;const tc=cueT(sh,pn.cue);if(t<tc)return;const p=P(t,tc,.5);col=mixC(col.startsWith('#')?col:base,SIDEC[pn.side],p);fl=Math.max(fl,1-P(t,tc,.6))});
  (sh.births||[]).forEach((b,i)=>{if(!b[0].split('+').includes(iso))return;const tc=cueT(sh,b[1]);if(t<tc)return;col=mixC(base,BIRTHC[i%5],P(t,tc,.5));fl=Math.max(fl,1-P(t,tc,.6))});
  return [col,fl]}
function centroid(isos){let sx=0,sy=0,n=0;isos.forEach(i=>(GEO[i]||[]).forEach(r=>{let a=0;r.forEach(p=>{sx+=p[0];sy+=p[1];n++})}));return [sx/n,sy/n]}
function drawMap(sh,t){CAM=camAt(sh,t);
  const sg=ctx.createLinearGradient(0,0,0,H);sg.addColorStop(0,'#1d3a52');sg.addColorStop(1,'#10263a');ctx.fillStyle=sg;ctx.fillRect(0,0,W,H);
  ctx.save();ctx.strokeStyle='rgba(255,255,255,.05)';ctx.lineWidth=2;for(let i=0;i<40;i++){const y=(i*53+t*8)%H,x=(i*97)%W;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+40,y);ctx.stroke()}ctx.restore();
  if(window.MAP_HQ){const og=ctx.createRadialGradient(W*.5,H*.4,0,W*.5,H*.5,Math.max(W,H)*.8);og.addColorStop(0,'#1f5a86');og.addColorStop(1,'#0a1e33');ctx.fillStyle=og;ctx.fillRect(0,0,W,H);
    ctx.save();ctx.strokeStyle='rgba(255,255,255,.06)';ctx.lineWidth=1.5;for(let lo=-180;lo<=180;lo+=10){const [x]=S(lo,0);ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x,H);ctx.stroke()}for(let la=-80;la<=80;la+=10){const [,y]=S(0,la);ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(W,y);ctx.stroke()}ctx.restore();
    ctx.save();ctx.translate(7,9);ctx.fillStyle='rgba(0,0,0,.35)';for(const iso in GEO){const [col]=isoColor(sh,iso,t);if(!col)continue;for(const ring of GEO[iso]){ctx.beginPath();ring.forEach((p,i)=>{const [x,y]=SX(p[0],p[1]);i?ctx.lineTo(x,y):ctx.moveTo(x,y)});ctx.closePath();ctx.fill()}}ctx.restore();
    ctx.save();ctx.strokeStyle='rgba(140,210,255,.22)';ctx.lineWidth=14;ctx.lineJoin='round';for(const iso in GEO){const [col]=isoColor(sh,iso,t);if(!col)continue;for(const ring of GEO[iso]){ctx.beginPath();ring.forEach((p,i)=>{const [x,y]=SX(p[0],p[1]);i?ctx.lineTo(x,y):ctx.moveTo(x,y)});ctx.closePath();ctx.stroke()}}ctx.restore()}
  for(const iso in GEO){const [col,fl]=isoColor(sh,iso,t);if(!col)continue;ctx.fillStyle=col;ctx.strokeStyle='rgba(25,18,10,.75)';ctx.lineWidth=Math.max(1.2,1.6*Math.sqrt(CAM.z));
    for(const ring of GEO[iso]){ctx.beginPath();ring.forEach((p,i)=>{const [x,y]=SX(p[0],p[1]);i?ctx.lineTo(x,y):ctx.moveTo(x,y)});ctx.closePath();ctx.fill();ctx.stroke();if(fl>0){ctx.fillStyle=`rgba(255,255,255,${fl*.5})`;ctx.fill();ctx.fillStyle=col}}}
  if(window.MAP_HQ){ctx.save();ctx.globalCompositeOperation='soft-light';const lg=ctx.createLinearGradient(0,0,W,H);lg.addColorStop(0,'rgba(255,255,255,.35)');lg.addColorStop(1,'rgba(0,0,0,.35)');ctx.fillStyle=lg;ctx.fillRect(0,0,W,H);ctx.restore()}
  if(window.MAP_EXTRA)MAP_EXTRA(sh,t);
  // births labels
  (sh.births||[]).forEach(b=>{const tc=cueT(sh,b[1]);const q=P(t,tc,.35);if(q<=0)return;const [cx,cy]=centroid(b[0].split('+'));const [x,y]=SX(cx,cy);txt(b[2],x,y,fitSize(b[2],V?34:32,W*.4),WHITE,{sw:7,scale:eB(q)})});
  // fronts
  (sh.fronts||[]).forEach(f=>{const t0=cueT(sh,f.cue);if(t<t0)return;const p=P(t,t0,f.dur||2);let pts=f.pts;if(f.to){const k=eIO(P(t,cueT(sh,f.tcue),f.tdur||2));pts=resample(f.pts,60).map((a,i)=>{const b=resample(f.to,60)[i];return [lerp(a[0],b[0],k),lerp(a[1],b[1],k)]})}
    const sp=pts.map(q=>S(q[0],q[1]));const N=Math.max(2,Math.floor(sp.length*p));ctx.save();ctx.lineJoin='round';ctx.lineCap='round';
    const path=()=>{ctx.beginPath();for(let i=0;i<N;i++){const j=Math.sin(i*7.3+t*3)*3;i?ctx.lineTo(sp[i][0]+j,sp[i][1]):ctx.moveTo(sp[i][0],sp[i][1])}};
    path();ctx.strokeStyle='#000';ctx.lineWidth=V?16:18;ctx.stroke();path();ctx.strokeStyle='#e8392b';ctx.lineWidth=V?9:10;ctx.setLineDash([22,10]);ctx.lineDashOffset=-t*40;ctx.stroke();ctx.restore();
    if(sh.booms){for(let i=0;i<6;i++){const per=1.3+i*.37,k=Math.floor((t+i)/per),ph=((t+i)%per)/per;if(ph>.4)continue;const pp=sp[Math.floor(rnd(k*3.7+i)*(N-1))];if(!pp)continue;const q=ph/.4;ctx.save();ctx.globalCompositeOperation='lighter';ctx.fillStyle=`rgba(255,190,90,${(1-q)*.8})`;ctx.beginPath();ctx.arc(pp[0]+rnd(k)*20-10,pp[1]+rnd(k*2)*20-10,6+q*26,0,7);ctx.fill();ctx.restore()}}
    if(f.label&&p>=1){const m=sp[Math.floor(sp.length*.45)];txt(f.label,m[0]-(V?150:170),m[1],V?32:34,'#ffd27a',{sw:7,alpha:P(t,t0+(f.dur||2),.4)})}});
  // arrows
  (sh.arrows||[]).forEach(a=>{const t0=cueT(sh,a.cue);if(t<t0)return;const p=eO(P(t,t0,a.dur||1.4));const sp=resample(a.pts,40).map(q=>S(q[0],q[1]));const N=Math.max(2,Math.floor(sp.length*p));const col=a.col==='A'?BLUE:a.col==='C'?REDC:a.col;
    ctx.save();ctx.lineJoin='round';ctx.lineCap='round';ctx.beginPath();for(let i=0;i<N;i++)i?ctx.lineTo(sp[i][0],sp[i][1]):ctx.moveTo(sp[i][0],sp[i][1]);ctx.strokeStyle='#000';ctx.lineWidth=V?30:34;ctx.stroke();ctx.strokeStyle=col;ctx.lineWidth=V?20:22;ctx.stroke();
    const e=sp[N-1],d=sp[Math.max(0,N-3)];const ang=Math.atan2(e[1]-d[1],e[0]-d[0]);const hs=V?36:42;ctx.translate(e[0],e[1]);ctx.rotate(ang);ctx.beginPath();ctx.moveTo(hs,0);ctx.lineTo(-hs*.6,-hs*.8);ctx.lineTo(-hs*.6,hs*.8);ctx.closePath();ctx.fillStyle=col;ctx.strokeStyle='#000';ctx.lineWidth=6;ctx.stroke();ctx.fill();ctx.restore()});
  // pulses / labels / pills
  (sh.pulses||[]).forEach(([lo,la,c])=>{const t0=cueT(sh,c);if(t<t0)return;const [x,y]=S(lo,la);for(let k=0;k<3;k++){const ph=((t-t0)*.8+k/3)%1;ctx.save();ctx.globalAlpha=1-ph;ctx.strokeStyle='#ff4a3a';ctx.lineWidth=6;ctx.beginPath();ctx.arc(x,y,10+ph*70,0,7);ctx.stroke();ctx.restore()}ctx.fillStyle='#ff4a3a';ctx.beginPath();ctx.arc(x,y,9,0,7);ctx.fill()});
  (sh.labels||[]).forEach(([lo,la,s,c])=>{const t0=cueT(sh,c);const q=P(t,t0,.35);if(q<=0)return;const [x,y]=S(lo,la);txt(s,x,y,V?34:34,WHITE,{sw:7,alpha:q})});
  (sh.pills||[]).forEach(([s,lo,la,c])=>{const t0=cueT(sh,c);const q=P(t,t0,.35);if(q<=0)return;let [x,y]=S(lo,la);x=cl(x,140,W-140);y=cl(y,H*.12,H*.75);ctx.save();ctx.translate(x,y);ctx.scale(eB(q),eB(q));const w=tw(s,40)+50;rr(-w/2,-34,w,68,34,'rgba(0,0,0,.75)',GOLD,4);txt(s,0,3,40,GOLD,{stroke:false});ctx.restore()});
  // stamps
  (sh.stamps||[]).forEach(([lo,la,s,c])=>{const t0=cueT(sh,c);const q=P(t,t0,.3);if(q<=0)return;let [x,y]=S(lo,la);x=cl(x,150,W-150);y=cl(y,H*.12,H*.78);ctx.save();ctx.translate(x,y);ctx.rotate(-.14);const sc=lerp(2.4,1,eO(q));ctx.scale(sc,sc);ctx.globalAlpha=q;
    const sz=V?38:40,w=tw(s,sz)+40;ctx.strokeStyle='#c0201a';ctx.lineWidth=6;ctx.fillStyle='rgba(255,240,220,.85)';ctx.beginPath();ctx.roundRect(-w/2,-sz*.85,w,sz*1.7,8);ctx.fill();ctx.stroke();txt(s,0,3,sz,'#c0201a',{stroke:false});ctx.restore()});
  // balls on map
  const l=curLine(t);(sh.balls||[]).forEach(e=>{const code=e[0];let pos,cue;if(Array.isArray(e[1])){pos=e[1];cue=e[2]}else{pos=CAPS[code];cue=e[1]}const t0=cue===0||cue===undefined?sh.s:cueT(sh,cue);const q=P(t,t0,.4);if(q<=0)return;
    if(sh.hideball&&sh.hideball[code]&&t>cueT(sh,sh.hideball[code])+.3)return;const [x,y]=S(pos[0],pos[1]);const R=V?(sh.ballR||54):(sh.ballR||62);const ln=l&&l.shot===sh.id&&l.spk===code?l:null;
    ball(code,x,y-R*.4-(1-eB(q))*80,R,{mood:ln&&ln.mood||'normal',talk:ln?talk(code,t):0,shadow:false,alpha:cl(q*2)},t);
    if(ln)lineBubble(ln,t,cl(x-(V?W*.4:W*.2),24,W-(V?W*.8:W*.4)-24),Math.max(H*.12,y-R*2.6-(V?120:110)),V?W*.8:W*.4,x,y-R*1.3,V?50:44)});
  // date chip + legend
  let date=sh.date;(sh.dates||[]).forEach(([c,d])=>{if(t>=cueT(sh,c))date=d});const MON=['JANUARY','FEBRUARY','MARCH','APRIL','MAY','JUNE','JULY','AUGUST','SEPTEMBER','OCTOBER','NOVEMBER','DECEMBER'];
  const dl=sh.label?sh.label:sh.mode==='alliances'?'1914':MON[+date.slice(5,7)-1]+' '+date.slice(0,4);ctx.save();const dw=tw(dl,V?44:42)+60;rr(30,V?H*.04:34,dw,V?78:72,16,'rgba(20,12,4,.82)',GOLD,4);txt(dl,30+dw/2,(V?H*.04:34)+(V?40:37),V?44:42,GOLD,{stroke:false});ctx.restore();
  const leg=window.LEGEND?LEGEND(sh):sh.mode==='alliances'?[[BLUE,'TRIPLE ENTENTE'],[REDC,'TRIPLE ALLIANCE']]:sh.mode==='1919'?[[BIRTHC[0],'NEW COUNTRIES'],[SURR,'FALLEN EMPIRES']]:[[BLUE,'ALLIES'],[REDC,'CENTRAL POWERS'],[PARCH,'NEUTRAL']];
  ctx.save();let lx=V?30:30,ly=V?H*.04+100:H-60-leg.length*46;leg.forEach(([c,s],i)=>{const y=ly+i*46;rr(lx,y,34,34,6,c,'#000',3);txt(s,lx+48,y+18,V?30:30,WHITE,{align:'left',sw:6})});ctx.restore()}
function resample(pts,n){const d=[0];for(let i=1;i<pts.length;i++)d.push(d[i-1]+Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]));const L_=d[d.length-1],out=[];
  for(let k=0;k<n;k++){const s=L_*k/(n-1);let i=1;while(i<d.length-1&&d[i]<s)i++;const u=(s-d[i-1])/((d[i]-d[i-1])||1);out.push([lerp(pts[i-1][0],pts[i][0],u),lerp(pts[i-1][1],pts[i][1],u)])}return out}
// ====================================================================== SCENES
function sceneSarajevo(sh,t){const gy=V?H*.66:H*.78;const tg=cueT(sh,'gunshots');const frozen=t>=tg;const tf=frozen?tg:t;
  const sky=ctx.createLinearGradient(0,0,0,gy);sky.addColorStop(0,'#c9b48a');sky.addColorStop(1,'#efe0b8');ctx.fillStyle=sky;ctx.fillRect(0,0,W,gy);
  // buildings
  for(let i=0;i<9;i++){const bw=W*.16,x=((i*bw*1.05-tf*25)%(W*1.6))-W*.2,bh=H*(.28+.12*rnd(i*3.3));ctx.fillStyle=['#8a6f4e','#7a6044','#94795a'][i%3];ctx.fillRect(x,gy-bh,bw,bh);ctx.fillStyle='rgba(40,25,10,.55)';
    for(let r=0;r<4;r++)for(let c=0;c<3;c++)ctx.fillRect(x+bw*(.12+c*.3),gy-bh+bh*(.1+r*.2),bw*.16,bh*.11);ctx.fillStyle='#5a4530';ctx.fillRect(x-6,gy-bh-14,bw+12,14);
    if(i%2===0){ctx.fillStyle='#c8102e';ctx.fillRect(x+bw*.4,gy-bh-70,6,56);ctx.fillStyle='#e9d9a8';ctx.fillRect(x+bw*.4+6,gy-bh-70,40,26)}}
  ctx.fillStyle='#6b5a44';ctx.fillRect(0,gy,W,H-gy);ctx.fillStyle='#544534';ctx.fillRect(0,gy,W,14);
  // crowd
  for(let i=0;i<40;i++){const x=(i*W/38+tf*-10)%W,h=34+16*rnd(i);ctx.fillStyle='#3d2f22';ctx.beginPath();ctx.arc(x,gy+30-h*.4,h*.28,0,7);ctx.fill();ctx.fillRect(x-h*.3,gy+30-h*.25,h*.6,h*.5)}
  // car + archduke
  const cx=lerp(-W*.2,W*.5,eO(P(tf,sh.s,3.5)))+(frozen?0:Math.sin(t*3)*4),cy=gy+(V?120:110);const R=V?120:130;
  const l=curLine(t);const talking=l&&l.spk==='auh'?talk('auh',t):0;
  ball('auh',cx,cy-R*1.2,R,{mood:frozen?'sad':t>sh.lines[1].start-.2?'happy':'normal',talk:talking,shadow:false,look:frozen?'r':'c'},t);
  ctx.save();ctx.translate(cx,cy);ctx.fillStyle='#1d1712';ctx.strokeStyle='#000';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(-R*1.9,0);ctx.lineTo(-R*1.8,-R*.55);ctx.lineTo(R*1.6,-R*.55);ctx.lineTo(R*1.9,-R*.1);ctx.lineTo(R*1.9,R*.25);ctx.lineTo(-R*1.9,R*.25);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.fillStyle='#000';[-R*1.2,R*1.2].forEach(x=>{ctx.beginPath();ctx.arc(x,R*.3,R*.32,0,7);ctx.fill();ctx.fillStyle='#777';ctx.beginPath();ctx.arc(x,R*.3,R*.12,0,7);ctx.fill();ctx.fillStyle='#000'});ctx.restore();
  if(sh.lines[1])lineBubble(sh.lines[1],t,cl(cx-W*.35,24,W*.3),V?H*.2:H*.08,V?W*.8:W*.4,cx+R*.3,cy-R*2.3,V?52:46);
  if(!frozen)txt('28 JUNE 1914 · SARAJEVO',W/2,V?H*.08:H*.1,V?52:56,'#3a2a14',{stroke:false,alpha:P(t,.3,.6)});
  if(frozen){const k=t-tg;ctx.fillStyle=`rgba(0,0,0,${Math.min(.55,k*1.5)})`;ctx.fillRect(0,0,W,H);
    [0,.45].forEach((d,i)=>{const q=P(t,tg+d,.25);if(q>0)txt('BANG!',W*(V?.3+.4*i:.32+.36*i),H*(.28+.08*i),V?150:170,'#e8392b',{scale:lerp(2.2,1,eO(q)),rot:i?.12:-.1,sw:20})});
    flash(t,tg,.18);flash(t,tg+.45,.18);
    ctx.save();ctx.strokeStyle=`rgba(255,255,255,${Math.min(.8,k*3)})`;ctx.lineWidth=3;const ox=W*.55,oy=H*.42;for(let i=0;i<9;i++){const a=i*.7+.3;ctx.beginPath();ctx.moveTo(ox,oy);let x=ox,y=oy;for(let s=0;s<5;s++){x+=Math.cos(a+rnd(i*9+s)*.6-.3)*W*.08*Math.min(1,k*4);y+=Math.sin(a+rnd(i*5+s)*.6-.3)*W*.08*Math.min(1,k*4);ctx.lineTo(x,y)}ctx.stroke()}ctx.restore();
    const l4=sh.lines[3];const q=P(t,l4.start,.4);if(q>0){ctx.save();ctx.globalAlpha=q;const y0=V?H*.56:H*.62;
      [['ARCHDUKE FRANZ FERDINAND','HEIR TO AUSTRIA-HUNGARY',-1],['GAVRILO PRINCIP','BOSNIAN SERB, AGE 19',1]].forEach(([a,b,s],i)=>{const qq=P(t,l4.start+(i?wt(l4,'Gavrilo')-l4.start:0),.35);if(qq<=0)return;const x=V?W/2:W/2+s*W*.22,y=V?y0+i*150:y0;
        ctx.save();ctx.globalAlpha=qq;rr(x-(V?440:400),y-60,V?880:800,120,16,'rgba(20,12,4,.9)','#c9a24a',4);txt(a,x,y-14,fitSize(a,V?46:42,V?840:760),'#f3e3b8',{stroke:false});txt(b,x,y+34,V?30:28,'#c9a24a',{stroke:false,font:'X'});ctx.restore()});ctx.restore()}}}
function sceneStat(sh,t){ctx.fillStyle='#120c06';ctx.fillRect(0,0,W,H);CAM={x:16*KX,y:-50,z:.8};ctx.save();ctx.globalAlpha=.16;for(const iso in GEO){ctx.fillStyle='#c9a24a';for(const ring of GEO[iso]){ctx.beginPath();ring.forEach((p,i)=>{const [x,y]=SX(p[0],p[1]);i?ctx.lineTo(x,y):ctx.moveTo(x,y)});ctx.fill()}}ctx.restore();embers(t,'#ff8a3d',40,7);
  const n=sh.items.length;sh.items.forEach(([big,lab,col,c],i)=>{const t0=cueT(sh,c);const q=P(t,t0,.3);if(q<=0)return;const cx=V?W/2:W*((i+.5)/n),cy=V?H*(.22+i*.22):H*.45;
    txt(big,cx,cy,fitSize(big,V?140:(n>2?110:140),V?W*.9:W/n*.92),col,{scale:lerp(2,1,eO(q)),alpha:q,sw:18,glow:'rgba(0,0,0,.5)'});const lw=V?W*.9:W/n*.9;txt(lab,cx,cy+(V?100:100),fitSize(lab,V?52:46,lw),WHITE,{alpha:P(t,t0+.15,.3),sw:8})});
  sh.items.forEach(([,, ,c])=>{shock(t,cueT(sh,c),W/2,H/2,'#ffd27a')})}
function titleLineup(t,t0,y,R){const al=['fraw','gbrw','rue','srb','ita','usa'],ce=['ger','auh','ott','bgr'];
  al.forEach((c,i)=>{const q=P(t,t0+.3+i*.08,.35);if(q<=0)return;const x=V?W*(.08+i*.075):W*(.05+i*.065);ball(c,x,y-(1-eB(q))*100,R,{look:'r',mood:'angry',shadow:false},t)});
  ce.forEach((c,i)=>{const q=P(t,t0+.3+i*.08,.35);if(q<=0)return;const x=V?W*(.92-i*.075):W*(.95-i*.065);ball(c,x,y-(1-eB(q))*100,R,{look:'l',mood:'angry',shadow:false},t)})}
function sceneTitle(sh,t){const t0=sh.s+.1;const gy=V?H*.72:H*.82;envWW(t,{key:'title',ac:'#8a3a1e',gy,seed:3,t0,dur:6});mudGround(t,gy);wire(0,W,gy+30);
  const [sx,sy]=shake(t,[t0],22);ctx.save();ctx.translate(sx,sy);
  txt('COUNTRYBALLS',W/2,V?H*.2:H*.16,V?84:74,'#f3e3b8',{alpha:P(t,t0,.3),sw:10});
  const q=P(t,t0+.15,.3);txt('WORLD WAR I',W/2,V?H*.3:H*.32,fitSize('WORLD WAR I',V?190:210,W*.92),'#e8392b',{scale:lerp(3,1,eO(q)),alpha:q,sw:26,glow:'rgba(0,0,0,.6)'});
  const q2=P(t,t0+.5,.3);txt('1914 – 1918',W/2,V?H*.39:H*.47,V?80:72,GOLD,{alpha:q2,sw:10});
  titleLineup(t,t0,gy-(V?50:60),V?44:52);ctx.restore();flash(t,t0,.35)}
function sceneChapter(sh,t){ctx.fillStyle='#0e0904';ctx.fillRect(0,0,W,H);const t0=sh.s+.15;
  ctx.save();ctx.globalAlpha=.08;txt(sh.year,W/2+Math.sin(t)*10,H/2,fitSize(sh.year,V?300:420,W*1.1),'#c9a24a',{stroke:false});ctx.restore();
  const q=P(t,t0,.35);ctx.save();ctx.globalAlpha=q;rr(W/2-(V?W*.44:W*.34),H/2-(V?150:130),V?W*.88:W*.68,V?300:260,10,null,'#c9a24a',5);ctx.restore();
  txt('CHAPTER '+sh.n,W/2,H/2-(V?75:65),V?50:46,'#c9a24a',{alpha:q,stroke:false,font:'X'});
  const q2=P(t,t0+.25,.35);txt(sh.name,W/2,H/2+(V?20:20),fitSize(sh.name,V?92:96,V?W*.82:W*.62),'#f3e3b8',{scale:lerp(1.6,1,eO(q2)),alpha:q2,sw:10});
  txt(sh.year,W/2,H/2+(V?100:95),V?44:42,'#e8392b',{alpha:P(t,t0+.5,.3),stroke:false,font:'X'})}
function sceneStage(sh,t){let gy=V?H*.74:H*.82;const bg=sh.bg;
  if(bg==='war')envWW(t,{key:'w'+sh.id,ac:'#8a4a1e',gy,seed:hash(sh.id)%20,t0:sh.s,dur:sh.e-sh.s});
  else if(bg==='mud'){envWW(t,{key:'mud',ac:'#5a5a50',gy,seed:9,t0:sh.s,dur:sh.e-sh.s});}
  else if(bg==='snow'){envWW(t,{key:'snow',ac:'#2a3a6a',gy,seed:5,t0:sh.s,dur:sh.e-sh.s,dim:.25});ctx.fillStyle='#1a1410';for(let i=0;i<6;i++){const x=W*(.08+i*.17),h=H*(.15+.06*(i%3));ctx.fillRect(x-30,gy-h,60,h);ctx.beginPath();ctx.ellipse(x,gy-h,36,46,0,Math.PI,0);ctx.fill();ctx.beginPath();ctx.moveTo(x-10,gy-h-40);ctx.quadraticCurveTo(x,gy-h-100,x+10,gy-h-40);ctx.fill()}}
  else if(bg==='office'){const g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,'#3b2a1a');g.addColorStop(1,'#1e140b');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
    ctx.fillStyle='rgba(0,0,0,.25)';for(let x=0;x<W;x+=120)ctx.fillRect(x,0,8,gy);
    const fx=W*.5,fy=V?H*.25:H*.3,fw=V?W*.7:W*.42,fh=fw*.62;rr(fx-fw/2-14,fy-fh/2-14,fw+28,fh+28,6,'#6b4a26','#000',4);ctx.save();ctx.beginPath();ctx.rect(fx-fw/2,fy-fh/2,fw,fh);ctx.clip();ctx.fillStyle='#d8c79f';ctx.fillRect(fx-fw/2,fy-fh/2,fw,fh);
    CAM={x:15*KX,y:-50,z:V?.95:.55};ctx.translate(fx-W/2,fy-H*.48);for(const iso in GEO){ctx.fillStyle=ENT[iso]?(JOIN[ENT[iso]]?(sideOf(ENT[iso],'1914-08')==='C'?'#b8604f':'#6f8fc2'):'#b9a982'):'#b9a982';for(const ring of GEO[iso]){ctx.beginPath();ring.forEach((p,i)=>{const [x,y]=SX(p[0],p[1]);i?ctx.lineTo(x,y):ctx.moveTo(x,y)});ctx.fill()}}ctx.restore();
    const lamp=ctx.createRadialGradient(W/2,0,0,W/2,0,H*.9);lamp.addColorStop(0,'rgba(255,220,150,.25)');lamp.addColorStop(1,'rgba(0,0,0,0)');ctx.fillStyle=lamp;ctx.fillRect(0,0,W,H);
    ctx.fillStyle='#4a2f17';ctx.fillRect(0,gy,W,H-gy);ctx.fillStyle='#5e3c1e';ctx.fillRect(0,gy,W,18)}
  if(bg!=='office'){if(bg==='mud'||bg==='snow')mudGround(t,gy);else floor(t,gy,'#c9a24a');}
  if(bg==='snow'){ctx.save();ctx.fillStyle='rgba(255,255,255,.8)';for(let i=0;i<120;i++){const x=(W*rnd(i*1.3)+Math.sin(t+i)*30)%W,y=(t*(60+40*rnd(i))+H*rnd(i*2.1))%H;ctx.beginPath();ctx.arc(x,y,2+2*rnd(i*3),0,7);ctx.fill()}ctx.restore()}
  if(bg==='mud')wire(0,W,gy+20);
  // props behind
  const props=sh.props||[];
  if(props.includes('taxi')){eiffel(W*.82,gy,V?H*.3:H*.5,'rgba(30,20,10,.85)')}
  if(props.includes('crowd')){const k=P(t,cueT(sh,'revolution'),1);for(let i=0;i<30;i++){const x=W*(i/29),h=60+30*rnd(i);ctx.fillStyle='#120c08';ctx.beginPath();ctx.arc(x,gy+40-h*.5,h*.22,0,7);ctx.fill();ctx.fillRect(x-h*.25,gy+40-h*.32,h*.5,h*.5);
    if(rnd(i*7)<.35+k*.4){ctx.fillStyle='#c8102e';const wv=Math.sin(t*4+i)*6;ctx.fillRect(x+6,gy-h*1.1,4,h*.8);ctx.beginPath();ctx.moveTo(x+10,gy-h*1.1);ctx.lineTo(x+46,gy-h*1.05+wv);ctx.lineTo(x+10,gy-h*.85);ctx.fill()}}}
  // ball x offsets per prop
  let xoff=null;
  if(props.includes('march')){xoff=(b,tt)=>b.code==='ger'?lerp(-W*.1,W*.06,P(tt,sh.s,2.5)):0}
  if(props.includes('taxi')){xoff=(b,tt)=>lerp(-W*.25,W*.05,eO(P(tt,sh.s,3)))}
  const bs=drawStageBalls(sh,t,gy,{xoff});
  if(props.includes('taxi')){const b=bs[0];if(b.X)taxi(b.X+(V?20:30),gy-(V?40:50),V?180:230)}
  if(props.includes('tank')){const ta=cueT(sh,'tank');const q=P(t,ta-.3,.5);if(q>0){const x=lerp(-W*.3,W*.45,eO(P(t,ta-.3,2.5)));mk1tank(x,gy-(V?55:70),V?200:260);flash(t,ta,.2)}}
  if(props.includes('ultimatum')){const q=P(t,sh.lines[1].start-.2,.4);if(q>0){const x=W*.5,y=V?H*.48:H*.42;ctx.save();ctx.translate(x,y);ctx.rotate(-.05);ctx.scale(eB(q),eB(q));rr(-170,-110,340,220,8,'#efe3c8','#000',5);txt('ULTIMATUM',0,-60,44,'#3a2a14',{stroke:false});
    for(let i=0;i<4;i++){ctx.fillStyle='rgba(0,0,0,.35)';ctx.fillRect(-130,-25+i*22,260-40*(i%2),8)}const hrs=Math.max(0,48-Math.floor((t-sh.lines[1].start)*6));txt(hrs+'h',110,70,40,'#c0201a',{stroke:false});ctx.restore();
    const wt_=cueT(sh,'War');const qw=P(t,wt_,.25);if(qw>0){ctx.save();ctx.translate(x,y);ctx.rotate(-.2);ctx.scale(lerp(2.5,1,eO(qw)),lerp(2.5,1,eO(qw)));rr(-150,-50,300,100,10,'rgba(255,240,220,.9)','#c0201a',8);txt('WAR!',0,4,80,'#c0201a',{stroke:false});ctx.restore();flash(t,wt_,.2,'255,80,60')}}}
  if(props.includes('telegram')){const tt0=cueT(sh,'telegram');const q=P(t,tt0,1.2);if(q>0&&t<cueT(sh,'intercepted')+1.2){const b0=bs[0],b1=bs[1];const x=lerp(b0.X||W*.2,b1.X||W*.5,eIO(Math.min(1,q))),y=(V?H*.45:H*.4)-Math.sin(Math.min(1,q)*Math.PI)*120;ctx.save();ctx.translate(x,y);ctx.rotate(Math.sin(t*3)*.1);rr(-90,-55,180,110,6,'#efe3c8','#000',4);txt('TELEGRAM',0,-20,26,'#3a2a14',{stroke:false});txt('SECRET',0,20,30,'#c0201a',{stroke:false});ctx.restore();
      const ti=cueT(sh,'intercepted');const qi=P(t,ti,.3);if(qi>0){ctx.save();ctx.translate(x,y);ctx.rotate(-.18);ctx.scale(lerp(2,1,eO(qi)),lerp(2,1,eO(qi)));rr(-160,-40,320,80,8,'rgba(255,240,220,.92)','#1a5fb4',6);txt('INTERCEPTED',0,3,44,'#1a5fb4',{stroke:false});ctx.restore()}}
    const td=cueT(sh,'April');if(t>=td){const q=P(t,td,.35);ctx.save();ctx.translate(W/2,V?H*.18:H*.14);ctx.scale(eB(q),eB(q));rr(-W*.38,-55,W*.76,110,14,'rgba(20,12,4,.9)','#c0201a',5);txt('USA DECLARES WAR · APRIL 6, 1917',0,4,fitSize('USA DECLARES WAR · APRIL 6, 1917',48,W*.7),WHITE,{stroke:false});ctx.restore()}}
  if(props.includes('treaty')){const q=P(t,sh.s+.3,.5);ctx.save();ctx.globalAlpha=q;const x=V?W*.5:W*.84,y=V?H*.4:H*.31;ctx.translate(x,y);ctx.rotate(-.03);rr(-260,-70,520,140,6,'#efe3c8','#000',4);txt('TREATY OF VERSAILLES',0,-28,36,'#3a2a14',{stroke:false});txt('28 JUNE 1919',0,22,34,'#c0201a',{stroke:false});ctx.restore();
    ['blame','land','reparations'].forEach((w,i)=>{const tw_=cueT(sh,w);const qq=P(t,tw_,.3);if(qq>0){const xx=V?W/2:W*(.22+i*.28),yy=V?H*(.15+i*.075):H*.12;ctx.save();ctx.translate(xx,yy);ctx.rotate(-.08);ctx.scale(lerp(2,1,eO(qq)),lerp(2,1,eO(qq)));const s=['WAR GUILT','LOSE LAND','PAY REPARATIONS'][i];const ww=tw(s,40)+40;rr(-ww/2,-36,ww,72,8,'rgba(255,240,220,.92)','#c0201a',6);txt(s,0,3,40,'#c0201a',{stroke:false});ctx.restore()}})}
  speakerBubble(t,sh,bs)}
function sceneSea(sh,t){const gy=V?H*.5:H*.55;envWW(t,{key:'sea'+sh.id,ac:'#3a4a5a',gy,seed:12,t0:sh.s,dur:sh.e-sh.s});
  const sg=ctx.createLinearGradient(0,gy,0,H);sg.addColorStop(0,'#26445c');sg.addColorStop(1,'#08131d');ctx.fillStyle=sg;ctx.fillRect(0,gy,W,H-gy);
  ctx.save();ctx.strokeStyle='rgba(255,255,255,.18)';ctx.lineWidth=3;for(let i=0;i<40;i++){const y=gy+20+(H-gy)*.4*rnd(i),x=((rnd(i*3)*W+t*30)%(W+100))-50;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+50,y);ctx.stroke()}ctx.restore();
  if(sh.ships){const S_=V?240:320;[[-1,'#2b2f36'],[1,'#3a2f2b']].forEach(([s,c],i)=>{const x=W/2+s*(V?W*.28:W*.3)+Math.sin(t*.5+i)*20,y=gy+14;dreadnought(x,y,S_,c);
      const per=1.6+i*.5,ph=((t+i*.8)%per)/per;if(ph<.25){ctx.save();ctx.globalCompositeOperation='lighter';ctx.fillStyle=`rgba(255,200,120,${1-ph*4})`;ctx.beginPath();ctx.arc(x-s*S_*.35,y-S_*.05,30*(1-ph*4)+8,0,7);ctx.fill();ctx.restore()}
      const ph2=((t+i*1.1+.6)%per)/per;if(ph2<.4){ctx.fillStyle=`rgba(255,255,255,${.7*(1-ph2/.4)})`;const sx=W/2-s*(V?W*.12:W*.1)+rnd(Math.floor(t/per)+i)*80;ctx.beginPath();ctx.ellipse(sx,gy+30,18,60*(ph2/.4),0,Math.PI,0);ctx.fill()}});
    sh.balls.forEach(([c,fx],i)=>{const R=V?70:80;ball(c,W*fx,gy-(V?190:240),R,{look:i?'l':'r',mood:'angry',shadow:false},t)});
    const q=P(t,sh.s+.5,.4);ctx.save();ctx.translate(W/2,V?H*.14:H*.12);ctx.scale(eB(q),eB(q));rr(-260,-50,520,100,14,'rgba(20,12,4,.88)',GOLD,4);txt('JUTLAND · 1916',0,4,52,GOLD,{stroke:false});ctx.restore()}
  if(sh.uboat){const l1=sh.lines[0],ts=cueT(sh,'sank');const tilt=t>ts+1?Math.min(.35,(t-ts-1)*.06):0,sink=t>ts+1?Math.min(H*.12,(t-ts-1)*20):0;
    liner(V?W*.6:W*.62,gy+10+sink,V?330:430,'#2b2420',tilt);
    const ux=lerp(-W*.2,V?W*.25:W*.3,eO(P(t,sh.s,3)));uboat(ux,gy+(V?220:200),V?230:280,'#0b141c');
    if(t>=ts-1.2&&t<ts+.2){const p=P(t,ts-1.2,1.2);ctx.strokeStyle='rgba(255,255,255,.8)';ctx.lineWidth=4;ctx.setLineDash([16,10]);ctx.beginPath();ctx.moveTo(ux+80,gy+(V?215:195));ctx.lineTo(lerp(ux+80,V?W*.6:W*.62,p),lerp(gy+(V?215:195),gy+30,p));ctx.stroke();ctx.setLineDash([])}
    explosion(t,ts,V?W*.6:W*.62,gy+10,V?240:300);flash(t,ts,.2,'255,200,150');
    const q=P(t,cueT(sh,'Lusitania'),.35);if(q>0){ctx.save();ctx.translate(W/2,V?H*.14:H*.12);ctx.scale(eB(q),eB(q));rr(-300,-50,600,100,14,'rgba(20,12,4,.88)',GOLD,4);txt('LUSITANIA · MAY 1915',0,4,48,GOLD,{stroke:false});ctx.restore()}
    const q2=P(t,cueT(sh,'unrestricted'),.35);if(q2>0){ctx.save();ctx.translate(W/2,V?H*.24:H*.25);ctx.rotate(-.06);ctx.scale(lerp(2,1,eO(q2)),lerp(2,1,eO(q2)));const s='UNRESTRICTED SUBMARINE WARFARE';const sz=fitSize(s,V?46:52,W*.86);const ww=tw(s,sz)+50;rr(-ww/2,-45,ww,90,10,'rgba(255,240,220,.92)','#c0201a',7);txt(s,0,3,sz,'#c0201a',{stroke:false});ctx.restore()}}}
function sceneTrench(sh,t){const xmas=!!sh.xmas;const gy=V?H*.5:H*.52;const ac=xmas?'#1a2448':'#4a4a44';
  envWW(t,{key:'tr'+sh.id,ac,gy,seed:xmas?17:4,t0:sh.s,dur:sh.e-sh.s,dim:xmas?.3:0});
  // no man's land
  const g=ctx.createLinearGradient(0,gy,0,H);g.addColorStop(0,xmas?'#d9dde6':'#3a2d1f');g.addColorStop(1,xmas?'#9aa3b5':'#20160d');ctx.fillStyle=g;ctx.fillRect(0,gy,W,H-gy);
  for(let i=0;i<10;i++){const x=W*rnd(i*3.7),y=gy+(H*.25)*rnd(i*2.2)+20,r=50+60*rnd(i);ctx.fillStyle=xmas?'rgba(120,130,150,.35)':'rgba(0,0,0,.35)';ctx.beginPath();ctx.ellipse(x,y,r,r*.22,0,0,7);ctx.fill()}
  wire(0,W,gy+(V?120:90),xmas?'#3a3f4a':'#140e08');
  // enemy trench line far
  ctx.fillStyle=xmas?'#b8bfcc':'#2a2016';ctx.fillRect(0,gy+4,W,10);
  if(xmas){ctx.save();ctx.fillStyle='rgba(255,255,255,.9)';for(let i=0;i<140;i++){const x=(W*rnd(i*1.3)+Math.sin(t+i)*30)%W,y=(t*(50+30*rnd(i))+H*rnd(i*2.1))%H;ctx.beginPath();ctx.arc(x,y,2+2*rnd(i*3),0,7);ctx.fill()}ctx.restore();
    for(let i=0;i<8;i++){const x=W*(.06+i*.125);ctx.fillStyle='#fff3c4';ctx.fillRect(x-4,gy-2,8,14);const f=.7+.3*Math.sin(t*12+i);ctx.save();ctx.globalCompositeOperation='lighter';const rg=ctx.createRadialGradient(x,gy-8,0,x,gy-8,30*f);rg.addColorStop(0,'rgba(255,220,140,.9)');rg.addColorStop(1,'rgba(255,200,100,0)');ctx.fillStyle=rg;ctx.beginPath();ctx.arc(x,gy-8,30,0,7);ctx.fill();ctx.restore()}
    const tx=W*.5,ty=gy-10;ctx.fillStyle='#1f4a2a';for(let k=0;k<3;k++){ctx.beginPath();ctx.moveTo(tx,ty-90+k*25);ctx.lineTo(tx-30-k*12,ty-45+k*25);ctx.lineTo(tx+30+k*12,ty-45+k*25);ctx.fill()}star(tx,ty-95,12,GOLD)}
  else{ctx.save();ctx.strokeStyle='rgba(200,210,220,.35)';ctx.lineWidth=2;for(let i=0;i<90;i++){const x=(W*rnd(i*1.7)+t*120)%W,y=(t*900+H*rnd(i*2.9))%H;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x-6,y+24);ctx.stroke()}ctx.restore();
    for(let i=0;i<3;i++)explosion(t,sh.s+1+i*2.3,W*(.2+.3*i),gy-20,V?160:220)}
  // balls
  const l=curLine(t);const out=xmas&&t>=cueT(sh,'met');const ty=V?H*.74:H*.8;
  sh.balls.forEach((c,i)=>{const R=V?110:130;let x=W*(i?.7:.3),y=ty;let duck=0;if(!xmas&&sh.gas){const tg=cueT(sh,sh.gas);if(t>tg+1)duck=R*.35}
    if(out){const q=eIO(P(t,cueT(sh,'met'),1.5));y=lerp(ty,gy+(V?170:140),q);x=lerp(x,W*(i?.62:.38),q)}
    const ln=l&&l.shot===sh.id&&l.spk===c?l:null;ball(c,x,y-R+duck,R,{mood:ln&&ln.mood||(xmas?'happy':'sad'),look:i?'l':'r',talk:ln?talk(c,t):0,shadow:false},t);
    if(ln){const w=V?W*.8:W*.42;lineBubble(ln,t,cl(x-w/2,24,W-w-24),V?H*.2:H*.2,w,x,y-R*1.9,V?52:46)}});
  // trench wall foreground (front parapet)
  if(!out||true){const fy=ty-(V?40:50);ctx.fillStyle=xmas?'#5c5246':'#4a3826';ctx.fillRect(0,fy,W,H-fy);for(let i=0;i<W/90+1;i++){for(let r=0;r<2;r++){const x=i*90+(r?45:0),y=fy-28+r*26;rr(x,y,84,30,12,xmas?'#8a7d6a':'#7a6446','#2a1d10',3)}}
    ctx.fillStyle=xmas?'#3a342c':'#2c2015';for(let x=0;x<W;x+=60)ctx.fillRect(x,fy+40,8,H-fy);ctx.fillStyle='#5a4329';ctx.fillRect(0,H-60,W,60);}
  if(sh.gas){const tg=cueT(sh,sh.gas);const q=P(t,tg,3);if(q>0){ctx.save();for(let i=0;i<14;i++){const x=lerp(W*1.2,W*(.1+i*.07),eO(q))+Math.sin(t+i)*30,y=gy+60+40*Math.sin(i*1.7);const r=(V?110:150)*(.6+.5*rnd(i));const rg=ctx.createRadialGradient(x,y,0,x,y,r);rg.addColorStop(0,'rgba(190,210,60,.45)');rg.addColorStop(1,'rgba(190,210,60,0)');ctx.fillStyle=rg;ctx.beginPath();ctx.arc(x,y,r,0,7);ctx.fill()}ctx.restore();
      const qq=P(t,tg+.2,.35);ctx.save();ctx.translate(W/2,V?H*.16:H*.14);ctx.scale(eB(qq),eB(qq));rr(-260,-48,520,96,12,'rgba(20,12,4,.88)','#b8d23c',4);txt('YPRES · APRIL 1915',0,4,46,'#d7ec6a',{stroke:false});ctx.restore()}}
  if(!xmas){const q=P(t,cueT(sh,"No"),.35);if(q>0&&t<sh.lines[2].start){ctx.save();ctx.translate(W/2,gy+(V?60:50));ctx.scale(eB(q),eB(q));txt("NO MAN'S LAND",0,0,V?56:60,'#ffd27a',{sw:10});ctx.restore()}}
  if(xmas){const q=P(t,sh.s+.3,.4);ctx.save();ctx.translate(W/2,V?H*.1:H*.1);ctx.scale(eB(q),eB(q));rr(-300,-50,600,100,14,'rgba(10,20,40,.85)','#fff3c4',4);txt('CHRISTMAS TRUCE · 1914',0,4,46,'#fff3c4',{stroke:false});ctx.restore();
    const tf=cueT(sh,'football');if(t>=tf){const k=(t-tf);const x=W/2+Math.sin(k*2.2)*W*.12,y=gy+(V?120:100)-Math.abs(Math.sin(k*4.4))*120;ctx.fillStyle='#e9e2d0';ctx.strokeStyle='#000';ctx.lineWidth=4;ctx.beginPath();ctx.arc(x,y,V?24:28,0,7);ctx.fill();ctx.stroke();ctx.beginPath();ctx.moveTo(x-20,y);ctx.lineTo(x+20,y);ctx.stroke()}}}
function sceneArmistice(sh,t){const l1=sh.lines[0];const ts=cueT(sh,'silent');ctx.fillStyle='#14100c';ctx.fillRect(0,0,W,H);
  const dawn=P(t,ts,3);const g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,mixC('#14100c','#c98a5a',dawn*.6));g.addColorStop(1,'#0a0806');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
  const cx=W/2,cy=V?H*.3:H*.38,r=V?220:220;rr(cx-r-20,cy-r-20,2*r+40,2*r+40,(r+20),'#2a1f14','#c9a24a',8);ctx.fillStyle='#efe3c8';ctx.beginPath();ctx.arc(cx,cy,r,0,7);ctx.fill();ctx.strokeStyle='#000';ctx.lineWidth=6;ctx.stroke();
  for(let i=0;i<12;i++){const a=i*Math.PI/6;ctx.fillStyle='#222';ctx.fillRect(cx+Math.cos(a)*r*.82-4,cy+Math.sin(a)*r*.82-4,8,8)}txt('XI',cx,cy-r*.62,40,'#222',{stroke:false});
  const prog=cl((t-l1.start)/(ts-l1.start));const mins=lerp(-2.5,0,prog);const ma=(mins/60)*Math.PI*2-Math.PI/2,ha=((11+mins/60)/12)*Math.PI*2-Math.PI/2;
  ctx.strokeStyle='#111';ctx.lineCap='round';ctx.lineWidth=12;ctx.beginPath();ctx.moveTo(cx,cy);ctx.lineTo(cx+Math.cos(ha)*r*.5,cy+Math.sin(ha)*r*.5);ctx.stroke();ctx.lineWidth=7;ctx.beginPath();ctx.moveTo(cx,cy);ctx.lineTo(cx+Math.cos(ma)*r*.78,cy+Math.sin(ma)*r*.78);ctx.stroke();ctx.fillStyle='#c0201a';ctx.beginPath();ctx.arc(cx,cy,12,0,7);ctx.fill();
  const qd=P(t,cueT(sh,'month'),.4);txt('11 NOVEMBER 1918 · 11:00',W/2,V?H*.47:H*.73,fitSize('11 NOVEMBER 1918 · 11:00',V?58:60,W*.9),GOLD,{alpha:qd,sw:8});
  flash(t,ts,.6,'255,240,210');
  // poppies
  const pq=P(t,ts+.3,3);if(pq>0){for(let i=0;i<26;i++){const q=P(t,ts+.3+i*.08,.6);if(q<=0)continue;const x=W*(i/25),y=H-(V?60:50)-30*rnd(i);ctx.strokeStyle='#2d4a22';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(x,H);ctx.lineTo(x,y);ctx.stroke();ctx.save();ctx.translate(x,y);ctx.scale(eB(q),eB(q));ctx.fillStyle='#c8102e';for(let k=0;k<4;k++){ctx.beginPath();ctx.arc(Math.cos(k*Math.PI/2)*12,Math.sin(k*Math.PI/2)*12,15,0,7);ctx.fill()}ctx.fillStyle='#111';ctx.beginPath();ctx.arc(0,0,7,0,7);ctx.fill();ctx.restore()}}
  const l=curLine(t);[['ger',.22],['fraw',.78]].forEach(([c,fx])=>{const ln=sh.lines.find(z=>z.spk===c);const q=P(t,ln.start-.4,.4);if(q<=0)return;const R=V?95:110;const x=W*fx,y=V?H*.68:H*.62;const sp=l&&l.spk===c&&l.shot===sh.id;
    ball(c,x,y-(1-eB(q))*60,R,{mood:ln.mood,talk:sp?talk(c,t):0,shadow:false,look:fx<.5?'r':'l'},t);if(sp){const w=V?W*.7:W*.36;lineBubble(l,t,cl(x-w/2,24,W-w-24),y-R*2.4-(V?100:90),w,x,y-R*1.2,V?50:46)}})}
function sceneEnding(sh,t){ctx.fillStyle='#070504';ctx.fillRect(0,0,W,H);CAM={x:15*KX,y:-50,z:V?1.0:.9};ctx.save();ctx.globalAlpha=.2;for(const iso in GEO){ctx.fillStyle='#4a3a2a';ctx.strokeStyle='#000';for(const ring of GEO[iso]){ctx.beginPath();ring.forEach((p,i)=>{const [x,y]=SX(p[0],p[1]);i?ctx.lineTo(x,y):ctx.moveTo(x,y)});ctx.fill();ctx.stroke()}}ctx.restore();
  const tw_=cueT(sh,'twenty');const q=P(t,tw_,1.2);if(q>0)txt('1939',W/2,H*.4,V?300:360,'rgba(200,30,20,.5)',{stroke:false,alpha:q,scale:1+.05*(t-tw_)});
  const pulse=.5+.5*Math.sin(t*3);const R=V?120:130;const x=W/2,y=V?H*.62:H*.66;ctx.save();ctx.globalCompositeOperation='lighter';const rg=ctx.createRadialGradient(x,y-R,0,x,y-R,R*2.4);rg.addColorStop(0,`rgba(200,30,20,${.25+.2*pulse*q})`);rg.addColorStop(1,'rgba(0,0,0,0)');ctx.fillStyle=rg;ctx.fillRect(0,0,W,H);ctx.restore();
  ball('ger',x,y-R,R,{mood:'angry',look:'c',shadow:false,alpha:P(t,sh.s,.8)},t);
  txt('"THE WAR TO END ALL WARS"',W/2,V?H*.16:H*.14,fitSize('"THE WAR TO END ALL WARS"',V?60:64,W*.9),'#efe3c8',{alpha:P(t,sh.s+.4,.6),sw:8})}
function sceneCTA(sh,t){const gy=V?H*.74:H*.82;envWW(t,{key:'cta',ac:'#8a3a1e',gy,seed:3,t0:sh.s,dur:8});mudGround(t,gy);
  const q=P(t,sh.s+.1,.4);txt('WORLD WAR II',W/2,V?H*.16:H*.16,fitSize('WORLD WAR II',V?150:150,W*.9),'#e8392b',{scale:eB(q),sw:20});txt('NEXT? 💬',W/2,V?H*.25:H*.3,V?90:84,GOLD,{alpha:P(t,sh.s+.4,.4),sw:12});
  const l=sh.lines[0];const sb=P(t,wt(l,'subscribe')-.2,.4);if(sb>0){const bx=W/2,by=V?H*.42:H*.5,bw=V?560:520,bh=V?130:120;const clk=wt(l,'subscribe')+.6;const done=t>clk;ctx.save();ctx.translate(bx,by);ctx.scale(eB(sb),eB(sb));rr(-bw/2,-bh/2,bw,bh,bh/2,done?'#3a3a3a':'#E62117','#000',6);txt(done?'SUBSCRIBED ✓':'SUBSCRIBE',0,4,V?64:60,WHITE,{stroke:false});ctx.restore();
    const cp=eIO(P(t,wt(l,'subscribe')-.1,.7));const cx=lerp(W*.85,bx+bw*.25,cp),cy=lerp(H*1.05,by+bh*.2,cp);ctx.save();ctx.translate(cx,cy);ctx.scale(1.5,1.5);ctx.fillStyle='#fff';ctx.strokeStyle='#000';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(0,40);ctx.lineTo(10,30);ctx.lineTo(18,46);ctx.lineTo(24,43);ctx.lineTo(16,28);ctx.lineTo(30,28);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore();if(done)shock(t,clk,bx,by,'#E62117')}
  titleLineup(t,sh.s+.2,gy-(V?50:60),V?44:52)}
// ====================================================================== MAIN
function render(t){ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=1;ctx.globalCompositeOperation='source-over';ctx.fillStyle='#000';ctx.fillRect(0,0,W,H);
  const sh=curShot(t);const ty=sh.type;
  const hits=[];['c0_sarajevo'].forEach(()=>{});
  if(ty==='sarajevo')sceneSarajevo(sh,t);else if(ty==='stat')sceneStat(sh,t);else if(ty==='title')sceneTitle(sh,t);else if(ty==='chapter')sceneChapter(sh,t);
  else if(ty==='map')drawMap(sh,t);else if(ty==='stage')sceneStage(sh,t);else if(ty==='sea')sceneSea(sh,t);else if(ty==='trench')sceneTrench(sh,t);
  else if(ty==='armistice')sceneArmistice(sh,t);else if(ty==='ending')sceneEnding(sh,t);else if(ty==='cta')sceneCTA(sh,t);
  // shot transition: quick fade from black
  const k=P(t,sh.s,.25);if(k<1){ctx.fillStyle=`rgba(0,0,0,${(1-k)*.8})`;ctx.fillRect(0,0,W,H)}
  film(t);
  if(ty!=='chapter'&&ty!=='title')captions(t)}
window.render=render;
if(!window.SKIP_CORE_EVENTS)(function(){const E=(a,b,c)=>ev(a,b,c);
  SORDER.forEach(id=>{const sh=SHOT[id];const ty=sh.type;
    if(ty==='chapter'){E('slam',sh.s+.15,.7);E('whoosh',sh.s+.35,.5)}
    if(ty==='title'){E('riser',sh.s-1.2,.6);E('slam',sh.s+.1,1.2);for(let i=0;i<10;i++)E('pop',sh.s+.4+i*.08,.3)}
    if(ty==='sarajevo'){const tg=cueT(sh,'gunshots');E('boom',tg,.9);E('boom',tg+.45,.9);E('whoosh',sh.lines[3].start,.4)}
    if(ty==='stat')sh.items.forEach(it=>E('hit',cueT(sh,it[3]),.8));
    if(ty==='map'){E('whoosh',sh.s,.4);(sh.paints||[]).forEach(p=>E('thud',cueT(sh,p.cue),.6));(sh.stamps||[]).forEach(s=>E('slam',cueT(sh,s[3]),.55));(sh.arrows||[]).forEach(a=>E('swoosh',cueT(sh,a.cue),.7));
      (sh.fronts||[]).forEach(f=>{if(f.dur>.1)E('riser',cueT(sh,f.cue)+f.dur,.4)});(sh.births||[]).forEach(b=>E('ding',cueT(sh,b[1]),.5));(sh.balls||[]).forEach(b=>{const c=Array.isArray(b[1])?b[2]:b[1];if(c)E('pop',cueT(sh,c),.35)})}
    if(ty==='stage'){E('whoosh',sh.s,.4);(sh.props||[]).forEach(p=>{if(p==='ultimatum'){E('slam',cueT(sh,'War'),.9)}if(p==='tank')E('boom',cueT(sh,'tank'),.7);if(p==='telegram'){E('swoosh',cueT(sh,'telegram'),.6);E('slam',cueT(sh,'intercepted'),.7);E('slam',cueT(sh,'April'),.8)}if(p==='treaty'){['blame','land','reparations'].forEach(w=>E('slam',cueT(sh,w),.6))}});
      if(sh.swap){E('thunder',cueT(sh,sh.swap[2]),.8)}sh.balls.forEach(b=>{if(b[3])E('pop',b[3]==='hide'?firstSpeak(sh,b[0]):cueT(sh,b[3]),.4)})}
    if(ty==='sea'){if(sh.ships)for(let k=0;k<Math.floor((sh.e-sh.s)/1.6);k++)E('boom',sh.s+k*1.6,.35);if(sh.uboat){E('boom',cueT(sh,'sank'),1.0);E('slam',cueT(sh,'unrestricted'),.7)}}
    if(ty==='trench'){if(sh.gas)E('riser',cueT(sh,sh.gas),.5);if(!sh.xmas)for(let i=0;i<3;i++)E('boom',sh.s+1+i*2.3,.6);if(sh.xmas){E('ding',sh.s+.3,.6);E('pop',cueT(sh,'football'),.5)}}
    if(ty==='armistice'){const ts=cueT(sh,'silent');E('ding',ts,1.0);E('ding',ts+1.2,.6)}
    if(ty==='ending'){E('thunder',cueT(sh,'twenty'),.8)}
    if(ty==='cta'){const l=sh.lines[0];E('slam',sh.s+.1,.8);E('click',wt(l,'subscribe')+.6,.9)}});
  EV.sort((a,b)=>a.t-b.t);window.EVENTS=EV;window.END=END})();
