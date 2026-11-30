// ======================= setup =======================
const Q=new URLSearchParams(location.search);const W=+Q.get('w')||1920,H=+Q.get('h')||1080,V=H>W;
const cv=document.getElementById('c');cv.width=W;cv.height=H;const ctx=cv.getContext('2d');
const TL=DATA.tl, LINES=TL.lines, C=DATA.C, STATS=DATA.STATS, ORDER=DATA.ORDER;
const GOLD='#FFC83D',RED='#E8392B',WHITE='#fff',TEAL='#5fd1a6';
const COL={usa:['#B22234','#3C3B6E'],rus:['#0039A6','#D52B1E'],chn:['#DE2910','#FFDE00'],ind:['#FF9933','#138808'],kor:['#0047A0','#CD2E3A'],fra:['#0055A4','#EF4135'],jpn:['#BC002D','#ffffff'],gbr:['#012169','#C8102E'],tur:['#E30A17','#ffffff'],ita:['#009246','#CE2B37'],pak:['#01411C','#ffffff'],deu:['#DD0000','#FFCE00'],bra:['#009C3B','#FFDF00'],aus:['#012169','#E4002B'],phl:['#0038A8','#CE1126'],lie:['#002B7F','#CE1126']};
// ---------- math ----------
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>a+(b-a)*t,P=(t,a,d)=>cl((t-a)/d);
const eO=x=>1-Math.pow(1-x,3),eIO=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,eB=x=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const eEl=x=>x===0?0:x===1?1:Math.pow(2,-10*x)*Math.sin((x*10-.75)*2*Math.PI/3)+1;
function rnd(s){const x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)}
function hash(s){let h=0;for(const ch of s)h=(h*31+ch.charCodeAt(0))%9973;return h}
// ---------- assets ----------
const IMG={};let pending=0;
function load(k,src){pending++;const im=new Image();im.onload=()=>{pending--};im.onerror=()=>{pending--;console.log('ERR',src)};im.src=src;IMG[k]=im}
for(const c in C){for(const m of ['normal','angry','smug','happy','sad','closed'])for(const l of ['l','c','r','u']){if(C[c].acc==='shades'&&m!=='normal')continue;load(`${c}_${m}_${l}`,`sprites/${c}_${m}_${l}.png`)}load('flag_'+c,`flags/${c}.png`)}
(DATA.PERCAP||[]).forEach(([c])=>{if(!IMG['flag_'+c])load('flag_'+c,`flags/${c}.png`)});
window.READY=()=>pending===0&&document.fonts.check('40px B')&&document.fonts.check('40px X');
document.fonts.load('40px B');document.fonts.load('40px X');
// ---------- timeline helpers ----------
const BLOCKS={};LINES.forEach(l=>{(BLOCKS[l.block]=BLOCKS[l.block]||[]).push(l)});
const BORDER=[];LINES.forEach(l=>{if(!BORDER.includes(l.block))BORDER.push(l.block)});
function bStart(b){const ls=BLOCKS[b];let s=ls[0].start;if(ls[0].phase==='reveal')s-=1.5;else if(b==='explain'||b==='promo')s-=3.0;else s-=0.5;return s}
const BR=BORDER.map((b,i)=>({b,s:i===0?0:bStart(b)}));BR.forEach((r,i)=>r.e=i<BR.length-1?BR[i+1].s:TL.end);
const ph=(b,p)=>BLOCKS[b].find(l=>l.phase===p);
const phs=(b,p)=>BLOCKS[b].filter(l=>l.phase===p);
function wt(line,w,n=0){let k=0;for(const x of line.words){if(x.w.replace(/[^\w.]/g,'').toLowerCase().startsWith(w.toLowerCase())){if(k===n)return x.t;k++}}return line.start}
function sentStarts(line){const o=[line.words[0].t];line.words.forEach((x,i)=>{if(i&&/[.!?]$/.test(line.words[i-1].w))o.push(x.t)});return o}
function curLine(t){for(const l of LINES)if(t>=l.start&&t<=l.end)return l;return null}
function talk(code,t){const l=curLine(t);if(!l||l.spk!==code)return 0;const i=Math.floor((t-l.start)*30);return l.env[i]||0}
// ---------- events for SFX (exported) ----------
const EV=[];function ev(type,t,v=1){EV.push({type,t:+t.toFixed(3),v})}
// ======================= drawing primitives =======================
function txt(s,x,y,size,col=WHITE,o={}){ctx.save();ctx.globalAlpha*=o.alpha??1;ctx.font=`${o.font||'B'} ${size}px ${o.font||'B'}`;ctx.font=`${size}px ${o.font||'B'}`;ctx.textAlign=o.align||'center';ctx.textBaseline='middle';
  if(o.scale!==undefined||o.rot){ctx.translate(x,y);ctx.rotate(o.rot||0);ctx.scale(o.scale??1,o.scale??1);x=0;y=0}
  if(o.stroke!==false){ctx.lineJoin='round';ctx.lineWidth=o.sw??size*.16;ctx.strokeStyle=o.sc||'#000';ctx.strokeText(s,x,y)}
  if(o.glow){ctx.shadowColor=o.glow;ctx.shadowBlur=size*.4}
  ctx.fillStyle=col;ctx.fillText(s,x,y);ctx.restore()}
function tw(s,size,font='B'){ctx.font=`${size}px ${font}`;return ctx.measureText(s).width}
function fitSize(s,size,maxw,font='B'){while(tw(s,size,font)>maxw&&size>12)size-=2;return size}
function rr(x,y,w,h,r,fill,stroke,lw=4){ctx.beginPath();ctx.roundRect(x,y,w,h,r);if(fill){ctx.fillStyle=fill;ctx.fill()}if(stroke){ctx.lineWidth=lw;ctx.strokeStyle=stroke;ctx.stroke()}}
function wrap(s,size,maxw,font='X'){const ws=s.split(' '),out=[];let cur='';for(const w of ws){const t=(cur+' '+w).trim();if(tw(t,size,font)>maxw&&cur){out.push(cur);cur=w}else cur=t}out.push(cur);return out}
function star(x,y,r,col){ctx.beginPath();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,rr_=i%2?r*.42:r;ctx.lineTo(x+rr_*Math.cos(a),y+rr_*Math.sin(a))}ctx.closePath();ctx.fillStyle=col;ctx.fill()}
// ---------- ball ----------
function sprite(code,mood,look){const k=`${code}_${C[code].acc==='shades'?'normal':mood}_${look}`;return IMG[k]||IMG[`${code}_normal_${look}`]}
function ball(code,x,y,R,o={},t=0){
  let mood=o.mood||'normal',look=o.look||'c';
  // blink
  const bo=hash(code)%37/10;if(mood==='normal'&&((t+bo)%3.7)<.11)mood='closed';
  const e=o.talk??0;const sy=(o.sy??1)*(1+e*.07),sx=(o.sx??1)*(1-e*.045);
  const im=sprite(code,mood,look);if(!im)return;const s=R/260*936/2;
  ctx.save();ctx.globalAlpha*=o.alpha??1;
  // ground shadow
  if(o.shadow!==false){ctx.save();ctx.globalAlpha*=.45*(o.shAlpha??1);ctx.fillStyle='#000';ctx.beginPath();ctx.ellipse(x,(o.gy??y+R)+R*.04,R*.92*(o.shS??1),R*.13*(o.shS??1),0,0,7);ctx.fill();ctx.restore()}
  ctx.translate(x,y+R);ctx.rotate(o.rot||0);ctx.scale(sx,sy);ctx.translate(0,-R-(e*R*.06));
  if(o.sil){ctx.filter='brightness(0)'}
  ctx.drawImage(im,-s,-s,2*s,2*s);ctx.restore()}
// ---------- speech bubble ----------
function bubble(s,x,y,w,tx,ty,p,size,o={}){if(p<=0)return;const lines=wrap(s,size,w-56);{const mw=Math.max(...lines.map(q=>tw(q,size,'X')))+70;if(mw<w){w=mw;x=cl(tx-w/2,24,W-w-24)}}const h=lines.length*size*1.22+40;
  ctx.save();const sc=eB(cl(p*1.0));ctx.translate(tx,ty);ctx.scale(sc,sc);ctx.translate(-tx,-ty);
  const bx=cl(tx-40,x+30,x+w-110);ctx.lineJoin='round';
  const ey=ty<y?y+4:y+h-4,ey2=ty<y?y+6:y+h-6;ctx.beginPath();ctx.moveTo(bx,ey);ctx.lineTo(tx,ty);ctx.lineTo(bx+70,ey);ctx.fillStyle='#fff';ctx.strokeStyle='#000';ctx.lineWidth=6;ctx.stroke();ctx.fill();
  rr(x,y,w,h,34,'#fff','#000',6);ctx.beginPath();ctx.moveTo(bx+3,ey2);ctx.lineTo(tx,ty);ctx.lineTo(bx+67,ey2);ctx.fill();
  // typewriter by word reveal count
  let shown=o.nw??999,k=0;
  lines.forEach((ln,i)=>{const ws=ln.split(' ');let s2=[];for(const w of ws){if(k<shown)s2.push(w);k++}
    txt(s2.join(' '),x+w/2,y+20+size*.62+i*size*1.22,size,'#111',{font:'X',stroke:false})});
  ctx.restore()}
function lineBubble(l,t,x,y,w,tx,ty,size){const p=P(t,l.start-.12,.25)*(1-P(t,l.end+.55,.2));if(p<=0)return;
  const nw=l.words.filter(q=>q.t<=t+.05).length;bubble(l.text,x,y,w,tx,ty,p,size,{nw:Math.max(1,nw)})}
// ---------- captions (narrator) ----------
function chunks(l){if(l._ch)return l._ch;const out=[];let cur=[];l.words.forEach((w,i)=>{cur.push(w);const brk=/[.,!?:…]$/.test(w.w)||cur.length>=(V?3:4);if(brk){out.push(cur);cur=[]}});if(cur.length)out.push(cur);l._ch=out;return out}
function captions(t){const l=curLine(t);if(!l||l.spk!=='n')return;const ch=chunks(l);let c=null;
  for(const k of ch)if(t>=k[0].t-.06)c=k;if(!c)return;const last=c[c.length-1];if(t>last.e+.5&&c===ch[ch.length-1])return;
  const size=V?78:72,y=window.CAPY||(V?H*.8:H*.885);const s=c.map(q=>q.w.toUpperCase()).join(' ');const sz=fitSize(s,size,W*.86);const gapX=sz*.3;
  let x=W/2-(tw(s,sz)+gapX*(c.length-1))/2;const pop=eB(P(t,c[0].t-.06,.16));
  ctx.save();ctx.translate(W/2,y);ctx.scale(.85+.15*pop,.85+.15*pop);ctx.translate(-W/2,-y);
  c.forEach(q=>{const S=q.w.toUpperCase();const on=t>=q.t-.03;const act=on&&t<q.e+.05;const ww=tw(S+' ',sz)+gapX;
    txt(S,x+tw(S,sz)/2,y,sz,act?GOLD:on?WHITE:'rgba(255,255,255,.55)',{sw:sz*.2,scale:act?1.03:1});x+=ww});ctx.restore()}
// ======================= icons (side-view silhouettes) =======================
function icon(k,x,y,s,col='#fff',t=0){ctx.save();ctx.translate(x,y);ctx.scale(s/100,s/100);ctx.fillStyle=col;ctx.strokeStyle=col;ctx.lineJoin='round';ctx.lineCap='round';
 const poly=(p)=>{ctx.beginPath();p.forEach(([a,b],i)=>i?ctx.lineTo(a,b):ctx.moveTo(a,b));ctx.closePath();ctx.fill()};
 if(k==='jet'){poly([[-48,4],[-40,-4],[20,-6],[40,-2],[50,2],[40,6],[-30,8]]);poly([[-10,0],[12,0],[-22,26],[-32,26]]);poly([[-40,-2],[-30,-2],[-44,-22],[-50,-22]]);poly([[10,-4],[28,-4],[26,-9],[16,-10]]);}
 else if(k==='tank'){rr(-46,4,92,18,9,col);poly([[-40,4],[40,4],[34,-8],[-34,-8]]);poly([[-18,-8],[16,-8],[12,-22],[-14,-22]]);ctx.fillRect(14,-18,40,5);ctx.fillStyle='#000';ctx.globalAlpha=.5;for(let i=0;i<6;i++){ctx.beginPath();ctx.arc(-35+i*14,13,5,0,7);ctx.fill()}}
 else if(k==='ship'){poly([[-50,0],[50,0],[40,16],[-44,16]]);poly([[-20,0],[16,0],[12,-14],[-14,-14]]);ctx.fillRect(-4,-28,4,16);poly([[24,0],[36,0],[34,-6],[26,-6]]);poly([[-36,0],[-26,0],[-28,-6],[-35,-6]])}
 else if(k==='carrier'){poly([[-54,-2],[54,-2],[44,14],[-46,14]]);ctx.fillRect(-54,-6,108,5);poly([[14,-6],[28,-6],[26,-22],[16,-22]]);ctx.fillRect(20,-32,2,10);poly([[-40,-9],[-28,-9],[-24,-7],[-44,-7]])}
 else if(k==='sub'){rr(-50,-8,100,18,9,col);poly([[-6,-8],[14,-8],[10,-22],[-2,-22]]);poly([[46,0],[56,-10],[56,10]])}
 else if(k==='troops'){ctx.beginPath();ctx.arc(0,-14,14,0,7);ctx.fill();ctx.beginPath();ctx.ellipse(0,-22,20,10,0,Math.PI,0);ctx.fill();ctx.fillRect(-21,-23,42,4);ctx.beginPath();ctx.moveTo(-28,26);ctx.quadraticCurveTo(-28,2,0,2);ctx.quadraticCurveTo(28,2,28,26);ctx.fill()}
 else if(k==='nuke'){ctx.beginPath();ctx.arc(0,0,8,0,7);ctx.fill();for(let i=0;i<3;i++){const a=i*2*Math.PI/3-Math.PI/2;ctx.beginPath();ctx.moveTo(0,0);ctx.arc(0,0,40,a-.52,a+.52);ctx.lineTo(0,0);ctx.fill();}ctx.fillStyle='#000';ctx.globalAlpha=.6;ctx.beginPath();ctx.arc(0,0,13,0,7);ctx.fill();ctx.globalAlpha=1;ctx.fillStyle=col;ctx.beginPath();ctx.arc(0,0,8,0,7);ctx.fill()}
 else if(k==='drone'){poly([[-44,0],[30,-4],[40,0],[30,4],[-44,4]]);poly([[-6,-2],[6,-2],[-4,-30],[-12,-30]]);poly([[-6,2],[6,2],[-4,30],[-12,30]]);poly([[-44,0],[-36,0],[-50,-14]]);poly([[-44,2],[-36,2],[-50,16]]);ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(-48,2,2,12+4*Math.sin(t*60),0,0,7);ctx.stroke()}
 else if(k==='money'){ctx.lineWidth=7;ctx.beginPath();ctx.arc(0,0,38,0,7);ctx.stroke();ctx.font='60px B';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText('$',0,3)}
 else if(k==='oil'){ctx.beginPath();ctx.moveTo(0,-40);ctx.bezierCurveTo(20,-12,30,4,30,14);ctx.arc(0,14,30,0,Math.PI);ctx.bezierCurveTo(-30,4,-20,-12,0,-40);ctx.fill()}
 else if(k==='road'){poly([[-14,-40],[14,-40],[44,40],[-44,40]]);ctx.fillStyle='#000';for(let i=0;i<4;i++){const yy=-34+i*20;ctx.fillRect(-2-i,yy,4+2*i,10)}}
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

 ctx.restore()}
// ======================= backgrounds =======================
const BGC={};
function baseBg(key,c1,c2,glowCol,gx,gy){if(BGC[key])return BGC[key];const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');
  const lg=g.createLinearGradient(0,0,0,H);lg.addColorStop(0,c1);lg.addColorStop(1,c2);g.fillStyle=lg;g.fillRect(0,0,W,H);
  if(glowCol){const rg=g.createRadialGradient(W*gx,H*gy,0,W*gx,H*gy,Math.max(W,H)*.6);rg.addColorStop(0,glowCol);rg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=rg;g.fillRect(0,0,W,H)}
  // grid
  g.strokeStyle='rgba(120,220,190,.06)';g.lineWidth=1.5;for(let x=0;x<W;x+=64){g.beginPath();g.moveTo(x,0);g.lineTo(x,H);g.stroke()}for(let y=0;y<H;y+=64){g.beginPath();g.moveTo(0,y);g.lineTo(W,y);g.stroke()}
  // vignette
  const vg=g.createRadialGradient(W/2,H/2,Math.min(W,H)*.35,W/2,H/2,Math.max(W,H)*.75);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.75)');g.fillStyle=vg;g.fillRect(0,0,W,H);
  BGC[key]=c;return c}
function hexA(h,a){const n=parseInt(h.slice(1),16);return `rgba(${n>>16&255},${n>>8&255},${n&255},${a})`}
function wavingFlag(code,x,y,w,h,t,alpha){const im=IMG['flag_'+code];if(!im)return;const N=48;ctx.save();ctx.globalAlpha=alpha;
  for(let i=0;i<N;i++){const u=i/N,dy=Math.sin(u*7-t*2.4)*h*.045*u,sh=Math.cos(u*7-t*2.4);
    ctx.drawImage(im,u*im.width,0,im.width/N+1,im.height,x+u*w,y+dy,w/N+1.5,h);
    ctx.fillStyle=sh>0?`rgba(255,255,255,${sh*.10})`:`rgba(0,0,0,${-sh*.28})`;ctx.fillRect(x+u*w,y+dy,w/N+1.5,h)}
  ctx.restore()}
function beams(t,col,cx,cy,n=5){ctx.save();ctx.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const a=-Math.PI/2+Math.sin(t*.35+i*1.7)*.55+(i-(n-1)/2)*.28;const L=Math.max(W,H)*1.3;
  const g=ctx.createLinearGradient(cx,cy,cx+Math.cos(a)*L,cy+Math.sin(a)*L);g.addColorStop(0,hexA(col,.22));g.addColorStop(1,hexA(col,0));ctx.fillStyle=g;
  ctx.beginPath();ctx.moveTo(cx,cy);ctx.lineTo(cx+Math.cos(a-.06)*L,cy+Math.sin(a-.06)*L);ctx.lineTo(cx+Math.cos(a+.06)*L,cy+Math.sin(a+.06)*L);ctx.fill()}ctx.restore()}
function embers(t,col,n=40,seed=1){ctx.save();ctx.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const r1=rnd(i+seed),r2=rnd(i*3.1+seed),sp=.04+rnd(i*7.7)*.08;
  const y=H*(1.05-((t*sp+r2)%1)*1.15),x=W*r1+Math.sin(t*.8+i)*30;const a=.25+.5*rnd(i*5.3);ctx.fillStyle=hexA(col,a);ctx.beginPath();ctx.arc(x,y,2+3*rnd(i*9.1),0,7);ctx.fill()}ctx.restore()}
function floor(t,gy,col){const g=ctx.createLinearGradient(0,gy,0,H);g.addColorStop(0,'rgba(10,16,22,.85)');g.addColorStop(1,'rgba(0,0,0,.98)');ctx.fillStyle=g;ctx.fillRect(0,gy,W,H-gy);
  ctx.save();ctx.strokeStyle=hexA(col,.35);ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(0,gy);ctx.lineTo(W,gy);ctx.stroke();ctx.globalAlpha=.18;
  for(let i=-12;i<=12;i++){ctx.beginPath();ctx.moveTo(W/2+i*W*.04,gy);ctx.lineTo(W/2+i*W*.25,H);ctx.stroke()}
  for(let k=1;k<7;k++){const yy=gy+(H-gy)*Math.pow(k/7,1.8);ctx.beginPath();ctx.moveTo(0,yy);ctx.lineTo(W,yy);ctx.stroke()}ctx.restore()}
// moving silhouettes: jets across sky w/ contrails, vehicles along horizon
function skyTraffic(t,gy,kind,seed=0){ctx.save();
  for(let i=0;i<3;i++){const per=7+i*2.3,ph=((t+seed*1.3+i*3.1)%per)/per;const y=H*(.12+.09*i)+(V?H*.05:0);const x=lerp(-W*.15,W*1.15,ph);const s=(V?70:90)*(1-.2*i);
    const g=ctx.createLinearGradient(x-W*.35,0,x,0);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(255,255,255,.22)');ctx.strokeStyle=g;ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(x-W*.35,y+2);ctx.lineTo(x-s*.4,y+2);ctx.stroke();
    ctx.globalAlpha=.55;icon('jet',x,y,s,'#0b0f14');ctx.globalAlpha=1}
  if(kind){ctx.globalAlpha=.5;const per=16;for(let i=0;i<2;i++){const ph=((t+i*8+seed)%per)/per;const x=lerp(W*1.1,-W*.1,ph);const s=V?110:150;icon(kind,x,gy-s*.2,s,'#05080b')}ctx.globalAlpha=1}
  ctx.restore()}
function shake(t,hits,amp=14){let x=0,y=0;for(const h of hits){if(t<h||t>h+.6)continue;const k=amp*Math.exp(-(t-h)*9);x+=Math.sin(t*97+h)*k;y+=Math.cos(t*71+h)*k}return[x,y]}
function flash(t,h,d=.35,col='255,255,255'){const a=1-P(t,h,d);if(t<h||a<=0)return;ctx.fillStyle=`rgba(${col},${a*.75})`;ctx.fillRect(0,0,W,H)}
function shock(t,h,x,y,col=GOLD){const p=P(t,h,.6);if(t<h||p>=1)return;ctx.save();ctx.globalAlpha=1-p;ctx.strokeStyle=col;ctx.lineWidth=18*(1-p)+2;ctx.beginPath();ctx.arc(x,y,eO(p)*Math.max(W,H)*.6,0,7);ctx.stroke();ctx.restore()}
function explosion(t,h,x,y,s){const p=P(t,h,.9);if(t<h||p>=1)return;ctx.save();ctx.globalCompositeOperation='lighter';
  for(let i=0;i<14;i++){const a=rnd(i+h)*7,d=eO(p)*s*(.4+rnd(i*2+h)*.8);ctx.fillStyle=`rgba(255,${120+rnd(i)*100|0},40,${(1-p)*.55})`;ctx.beginPath();ctx.arc(x+Math.cos(a)*d,y+Math.sin(a)*d*.6,s*.22*(1-p*.5),0,7);ctx.fill()}
  ctx.fillStyle=`rgba(255,240,200,${(1-p)*.8})`;ctx.beginPath();ctx.arc(x,y,s*.3*(1-p),0,7);ctx.fill();ctx.restore()}
// ======================= rank badge / panels =======================
function badge(x,y,r,label,sc=1,col=GOLD){ctx.save();ctx.translate(x,y);ctx.scale(sc,sc);ctx.shadowColor='rgba(0,0,0,.6)';ctx.shadowBlur=20;
  ctx.beginPath();for(let i=0;i<16;i++){const a=i*Math.PI/8,q=i%2?r*.9:r;ctx.lineTo(Math.cos(a)*q,Math.sin(a)*q)}ctx.closePath();ctx.fillStyle=col;ctx.fill();ctx.shadowBlur=0;ctx.lineWidth=6;ctx.strokeStyle='#000';ctx.stroke();
  ctx.beginPath();ctx.arc(0,0,r*.74,0,7);ctx.strokeStyle='rgba(0,0,0,.35)';ctx.lineWidth=4;ctx.stroke();
  txt(label,0,r*.04,fitSize(label,r*.95,r*1.4),'#111',{stroke:false});ctx.restore()}
function nameBanner(code,x,y,p,t){if(p<=0)return;const name=C[code].name;const size=fitSize(name,V?96:104,W*(V?.86:.6));const w=tw(name,size)+90;const sc=eB(p);
  ctx.save();ctx.translate(x,y);ctx.scale(sc,sc);
  const [a,b]=COL[code];rr(-w/2,-size*.72,w,size*1.44,22,'rgba(5,10,16,.85)',hexA(a==='#ffffff'?b:a,1),5);
  ctx.fillStyle=a;ctx.fillRect(-w/2+20,size*.52,(w-40)/2,8);ctx.fillStyle=b;ctx.fillRect(0,size*.52,(w-40)/2,8);
  txt(name,0,0,size,WHITE,{sw:size*.12});ctx.restore()}
function pwrChip(code,x,y,p){if(p<=0)return;ctx.save();ctx.globalAlpha=p;const s=V?40:38;const lab=window.PLABEL||'POWER INDEX',val=C[code].pwr;const w=tw(lab,s*.62,'X')+tw(val,s,'B')+70;
  rr(x-w/2,y-s*.8,w,s*1.6,s*.8,'rgba(0,0,0,.7)',GOLD,3);txt(lab,x-w/2+30,y+2,s*.62,'#cfe3ee',{align:'left',font:'X',stroke:false});txt(val,x+w/2-28,y+2,s,GOLD,{align:'right',stroke:false});ctx.restore()}
function numParse(v){const m=v.match(/[\d.,]+/);if(!m)return null;return {pre:v.slice(0,m.index),num:parseFloat(m[0].replace(/,/g,'')),dec:(m[0].split('.')[1]||'').length,comma:m[0].includes(','),post:v.slice(m.index+m[0].length)}}
function countUp(v,p){const q=numParse(v);if(!q||p>=1)return v;let n=q.num*eO(p);let s=n.toFixed(q.dec);if(q.comma)s=Math.round(n).toLocaleString('en-US');return q.pre+s+q.post}
function statPanel(code,x,y,w,t,t0,p){if(p<=0)return;const rows=STATS[code];const rh=V?118:128,h=170+rows.length*rh;const [a,b]=COL[code];const ac=a==='#ffffff'?b:a;
  ctx.save();ctx.globalAlpha=p;ctx.translate((1-eO(p))*(V?0:W*.3),(1-eO(p))*(V?H*.2:0));
  ctx.shadowColor='rgba(0,0,0,.6)';ctx.shadowBlur=30;rr(x,y,w,h,30,'rgba(6,12,18,.9)');ctx.shadowBlur=0;rr(x,y,w,h,30,null,hexA(ac,.9),4);
  rr(x,y,w,12,{upperLeft:30,upperRight:30},ac);
  txt(window.PLABEL||'POWER INDEX',x+40,y+82,40,'#9fb8c8',{align:'left',font:'X',stroke:false});
  const pv=C[code].pwr;txt(countUp(pv,P(t,t0,1.2)),x+w-40,y+82,74,GOLD,{align:'right',stroke:false,glow:'rgba(255,200,60,.5)'});
  rows.forEach(([ic,lab,val,fr],i)=>{const tt=t0+.6+i*.55;const q=P(t,tt,.35);if(q<=0)return;const yy=y+170+i*rh;
    ctx.save();ctx.globalAlpha*=q;ctx.translate((1-eO(q))*60,0);
    ctx.fillStyle=hexA(ac,.25);ctx.beginPath();ctx.arc(x+70,yy+rh*.38,40,0,7);ctx.fill();icon(ic,x+70,yy+rh*.38,52,WHITE,t);
    txt(lab,x+130,yy+rh*.2,V?32:30,'#a9c4d4',{align:'left',font:'X',stroke:false});
    txt(countUp(val,P(t,tt,.9)),x+w-40,yy+rh*.22,V?52:50,WHITE,{align:'right',stroke:false});
    const bw=w-170,bx=x+130,by=yy+rh*.52;rr(bx,by,bw,16,8,'rgba(255,255,255,.12)');rr(bx,by,Math.max(16,bw*fr*eO(P(t,tt+.1,.8))),16,8,i%2?TEAL:GOLD);
    ctx.restore()});
  ctx.restore();return h}
function factCard(l,x,y,w,h,t){const p=P(t,l.start-.3,.4);if(p<=0)return;const code=l.block;const [a,b]=COL[code];const ac=a==='#ffffff'?b:a;
  ctx.save();ctx.globalAlpha=p;const sc=.9+.1*eB(p);ctx.translate(x+w/2,y+h/2);ctx.scale(sc,sc);ctx.translate(-x-w/2,-y-h/2);
  ctx.shadowColor='rgba(0,0,0,.6)';ctx.shadowBlur=30;rr(x,y,w,h,30,'rgba(6,12,18,.92)');ctx.shadowBlur=0;rr(x,y,w,h,30,null,GOLD,5);
  rr(x+w/2-170,y-34,340,68,34,GOLD,'#000',4);txt('⚡ DID YOU KNOW?',x+w/2,y+2,34,'#111',{stroke:false});
  // illustration with sea / sky
  const ix=x+w/2,iy=y+h*.38;ctx.save();ctx.beginPath();ctx.roundRect(x+30,y+50,w-60,h*.5,20);ctx.clip();
  const sk=ctx.createLinearGradient(0,y+50,0,y+50+h*.5);sk.addColorStop(0,'#1b3a5c');sk.addColorStop(1,'#0c1d2e');ctx.fillStyle=sk;ctx.fillRect(x,y,w,h);
  const naval=['carrier','ship','sub'].includes(l.icon),bob=Math.sin(t*2)*6;const S=Math.min(w*.55,h*.5);
  if(naval){const wy=y+50+h*.5*.68;if(l.icon==='sub'){ctx.globalAlpha=.9;icon('sub',ix+Math.sin(t*.5)*40,wy+S*.12,S,'#0a0f14')}
    ctx.fillStyle='#0e3550';ctx.fillRect(x,wy,w,h);if(l.icon!=='sub')icon(l.icon,ix,wy-S*.04+bob*.4,S,'#d7e3ea',t);
    ctx.strokeStyle='rgba(255,255,255,.35)';ctx.lineWidth=3;for(let i=0;i<9;i++){const xx=x+((i*130+t*60)%(w+130))-60;ctx.beginPath();ctx.moveTo(xx,wy+12+i%3*14);ctx.lineTo(xx+50,wy+12+i%3*14);ctx.stroke()}
    if(l.icon==='carrier'){const pj=((t-l.start)%3)/3;icon('jet',lerp(ix-S*.3,ix+S*1.2,eIO(pj)),wy-S*.2-pj*pj*S*.5,S*.3,'#fff')}}
  else{const gy2=y+50+h*.5*.8;ctx.fillStyle='#22301f';ctx.fillRect(x,gy2,w,h);
    if(l.icon==='jet'||l.icon==='drone'){for(let i=0;i<3;i++){const pj=((t*.35+i/3)%1);icon(l.icon,lerp(x-S*.3,x+w+S*.3,pj),y+90+i*h*.1+Math.sin(t*3+i)*6,S*(.55-i*.1),'#e8eef2',t)}}
    else if(l.icon==='tank'){icon('tank',ix+Math.sin(t*.6)*50,gy2-S*.12,S*.9,'#d7e3ea',t)}
    else if(l.icon==='nuke'){ctx.save();ctx.translate(ix,iy);ctx.rotate(t*.6);icon('nuke',0,0,S*.75,GOLD);ctx.restore()}
    else{for(let i=0;i<10;i++){const xx=x+60+((i*97+t*40)%(w-120)),yy=y+60+((t*60*(.5+rnd(i))+i*70)%(h*.45));ctx.globalAlpha=.6;ctx.fillStyle='#e9b52f';ctx.beginPath();ctx.ellipse(xx,yy,9*Math.abs(Math.cos(t*3+i))+2,11,0,0,7);ctx.fill()}ctx.globalAlpha=1;icon(l.icon,ix,iy+Math.sin(t*2)*8,S*.62,GOLD,t)}}
  ctx.restore();
  const lines=wrap(l.fact,V?52:46,w-80,'B');lines.forEach((s,i)=>txt(s,x+w/2,y+h*.66+i*(V?62:56),V?52:46,i===0?WHITE:WHITE,{sw:8}));
  ctx.restore()}

// ======================= ENVIRONMENT (engaging animated backgrounds) =======================
function mix(h1,h2,k){const a=parseInt(h1.slice(1),16),b=parseInt(h2.slice(1),16);const r=Math.round(lerp(a>>16&255,b>>16&255,k)),g=Math.round(lerp(a>>8&255,b>>8&255,k)),bl=Math.round(lerp(a&255,b&255,k));return '#'+((1<<24)+(r<<16)+(g<<8)+bl).toString(16).slice(1)}
const ENVC={};
function skyCanvas(key,ac,gy){const k=key+gy;if(ENVC[k])return ENVC[k];const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');
  const lg=g.createLinearGradient(0,0,0,gy);lg.addColorStop(0,'#05070f');lg.addColorStop(.5,mix('#0a1020',ac,.25));lg.addColorStop(.85,mix(mix(ac,'#ff9a4a',.45),'#000',.25));lg.addColorStop(1,mix(ac,'#ffc27a',.55));g.fillStyle=lg;g.fillRect(0,0,W,gy+2);
  g.fillStyle='#03050a';g.fillRect(0,gy,W,H-gy);
  for(let i=0;i<160;i++){const x=rnd(i*1.7+key.length)*W,y=rnd(i*3.3+1)*gy*.6;g.fillStyle=`rgba(255,255,255,${.15+.5*rnd(i*9.1)*(1-y/(gy*.6))})`;g.fillRect(x,y,1.6,1.6)}
  const sx=W*.5,sy=gy-H*.02,sr=Math.min(W,H)*.09;const rg=g.createRadialGradient(sx,sy,0,sx,sy,sr*6);rg.addColorStop(0,'rgba(255,225,170,.55)');rg.addColorStop(.25,'rgba(255,170,90,.18)');rg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=rg;g.fillRect(0,0,W,gy);
  g.fillStyle='rgba(255,236,200,.85)';g.beginPath();g.arc(sx,sy,sr,Math.PI,0);g.fill();
  ENVC[k]=c;return c}
function ridge(key,gy,hmax,col,seed,step,city){const k='r'+key+gy+seed;if(ENVC[k])return ENVC[k];const c=document.createElement('canvas');c.width=W*2;c.height=H;const g=c.getContext('2d');g.fillStyle=col;g.beginPath();g.moveTo(0,gy+2);
  if(city){let x=0;while(x<W*2){const bw=20+rnd(x*.13+seed)*60,bh=hmax*(.25+rnd(x*.71+seed)*.75)*(rnd(x*.37+seed)>.85?1.6:1);g.lineTo(x,gy-bh);g.lineTo(x+bw,gy-bh);x+=bw+2}g.lineTo(W*2,gy+2);g.fill();
    g.fillStyle='rgba(255,210,120,.5)';for(let i=0;i<260;i++){const x=rnd(i*2.3+seed)*W*2,y=gy-rnd(i*5.1+seed)*hmax*.9;if(rnd(i*7.7)>.5)g.fillRect(x,y,3,4)}}
  else{const n=Math.ceil(W*2/step);const hs=[];for(let i=0;i<=n;i++)hs.push(rnd(i*1.31+seed));for(let i=0;i<=n;i++){const v=(hs[i]*.6+hs[(i+1)%n]*.25+hs[(i+2)%n]*.15);g.lineTo(i*step,gy-hmax*(.3+.7*v))}g.lineTo(W*2,gy+2);g.fill()}
  ENVC[k]=c;return c}
let CLOUD=null;function cloud(){if(CLOUD)return CLOUD;const c=document.createElement('canvas');c.width=700;c.height=220;const g=c.getContext('2d');for(let i=0;i<9;i++){const x=90+i*65+rnd(i)*40,y=130-rnd(i*3)*60,r=60+rnd(i*5)*50;const rg=g.createRadialGradient(x,y,0,x,y,r);rg.addColorStop(0,'rgba(255,255,255,.55)');rg.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=rg;g.fillRect(0,0,700,220)}CLOUD=c;return c}
function drawStrip(c,off,alpha=1){const o=((off%W)+W)%W;ctx.save();ctx.globalAlpha=alpha;ctx.drawImage(c,-o,0);ctx.drawImage(c,W*2-o-W,0,W,H,W*2-o-W<0?0:0,0,0,0);ctx.restore()}
function strip(c,off){const o=((off%(W))+W)%W;ctx.drawImage(c,o,0,W,H,0,0,W,H)}
function flak(t,gy,seed){ctx.save();ctx.globalCompositeOperation='lighter';for(let i=0;i<4;i++){const per=2.7+i*.9,k=Math.floor((t+i*1.3+seed)/per),ph=((t+i*1.3+seed)%per)/per;if(ph>.35)continue;const x=W*(.08+.84*rnd(k*3.1+i+seed)),y=gy*(.25+.45*rnd(k*7.3+i));const q=ph/.35;
  ctx.fillStyle=`rgba(255,${180+60*rnd(k)|0},120,${(1-q)*.55})`;ctx.beginPath();ctx.arc(x,y,6+q*28,0,7);ctx.fill();ctx.fillStyle=`rgba(255,255,230,${(1-q)*.9})`;ctx.beginPath();ctx.arc(x,y,4*(1-q)+1,0,7);ctx.fill()}ctx.restore()}
function jets(t,gy,seed,n=3){for(let i=0;i<n;i++){const per=6.5+i*2.1,ph=((t+seed*1.7+i*2.9)%per)/per;const dir=(Math.floor((t+seed*1.7+i*2.9)/per)+i)%2?1:-1;const y=gy*(.18+.16*i)+Math.sin(ph*6)*8;const x=dir>0?lerp(-W*.12,W*1.12,ph):lerp(W*1.12,-W*.12,ph);const s=(V?85:110)*(1-.18*i);
  ctx.save();const g=ctx.createLinearGradient(x-dir*W*.4,0,x,0);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(255,255,255,.35)');ctx.strokeStyle=g;ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(x-dir*W*.4,y+3);ctx.lineTo(x-dir*s*.45,y+3);ctx.stroke();
  ctx.translate(x,y);ctx.scale(dir,1);ctx.globalCompositeOperation='lighter';const fl=.7+.3*Math.sin(t*50+i);const rg=ctx.createRadialGradient(-s*.5,0,0,-s*.5,0,s*.28*fl);rg.addColorStop(0,'rgba(255,220,140,.95)');rg.addColorStop(1,'rgba(255,90,20,0)');ctx.fillStyle=rg;ctx.beginPath();ctx.arc(-s*.5,0,s*.3,0,7);ctx.fill();ctx.globalCompositeOperation='source-over';
  icon('jet',0,0,s,'#0a0d12');ctx.restore()}}
function sea(t,gy,h,ac){const y0=gy-h;const g=ctx.createLinearGradient(0,y0,0,gy);g.addColorStop(0,mix('#0b2a44',ac,.15));g.addColorStop(1,'#040a12');ctx.fillStyle=g;ctx.fillRect(0,y0,W,h);
  ctx.save();ctx.strokeStyle='rgba(255,220,170,.35)';ctx.lineWidth=2;for(let i=0;i<40;i++){const yy=y0+h*rnd(i*1.9),xx=((rnd(i*3.7)*W+t*(10+20*rnd(i)))%(W+100))-50,len=20+60*rnd(i*5.5)*(1-(gy-yy)/h);ctx.globalAlpha=.3+.4*rnd(i*8.8);ctx.beginPath();ctx.moveTo(xx,yy);ctx.lineTo(xx+len,yy);ctx.stroke()}ctx.restore();
  const ships=window.THEME==='econ'?[['cargo',.0,1],['cargo',.45,.7],['cargo',.75,.55]]:[['carrier',.0,1],['ship',.45,.7],['ship',.75,.55]];ships.forEach(([k,o,s],i)=>{const ph=((t*.012+o)%1);const x=lerp(W*1.1,-W*.1,ph);const S=(V?150:200)*s;icon(k,x,y0+h*.35+Math.sin(t*1.5+i)*2,S,'#05080d')})}
function hud(t,ac){ctx.save();const m=V?30:36,L=V?60:80;ctx.strokeStyle='rgba(255,255,255,.35)';ctx.lineWidth=4;[[m,m,1,1],[W-m,m,-1,1],[m,H-m,1,-1],[W-m,H-m,-1,-1]].forEach(([x,y,a,b])=>{ctx.beginPath();ctx.moveTo(x,y+b*L);ctx.lineTo(x,y);ctx.lineTo(x+a*L,y);ctx.stroke()});
  if(window.THEME==='econ'){const bw=V?200:230,bh=V?110:120,bx=V?W-bw-40:W-bw-50,byy=V?H*.885:H*.80;ctx.globalAlpha=.9;rr(bx,byy,bw,bh,14,'rgba(0,20,12,.6)','rgba(95,209,166,.6)',2);
    ctx.strokeStyle='#5fd1a6';ctx.lineWidth=3;ctx.beginPath();const n=24;let lx,ly;for(let i=0;i<=n;i++){const u=i/n;const v=.15+.6*u+.12*Math.sin(u*9+Math.floor(t*2)*.0)+.05*Math.sin(u*31+t*3);lx=bx+12+u*(bw-24);ly=byy+bh-14-v*(bh-40);i?ctx.lineTo(lx,ly):ctx.moveTo(lx,ly)}ctx.stroke();
    ctx.fillStyle='#8cffc8';ctx.beginPath();ctx.arc(lx,ly,5+2*Math.sin(t*6),0,7);ctx.fill();ctx.font='22px X';ctx.textAlign='left';ctx.textBaseline='top';ctx.fillText('WORLD GDP ▲',bx+12,byy+8)}else{
  // radar
  const rx=V?W*.88:W*.93,ry=V?H*.94:H*.88,r=V?54:62;ctx.globalAlpha=.85;ctx.fillStyle='rgba(0,20,12,.55)';ctx.beginPath();ctx.arc(rx,ry,r,0,7);ctx.fill();ctx.strokeStyle='rgba(95,209,166,.6)';ctx.lineWidth=2;[1,.66,.33].forEach(k=>{ctx.beginPath();ctx.arc(rx,ry,r*k,0,7);ctx.stroke()});
  ctx.beginPath();ctx.moveTo(rx-r,ry);ctx.lineTo(rx+r,ry);ctx.moveTo(rx,ry-r);ctx.lineTo(rx,ry+r);ctx.stroke();const a=t*2.2;const sg=ctx.createConicGradient(a-0.9,rx,ry);sg.addColorStop(0,'rgba(95,209,166,0)');sg.addColorStop(.14,'rgba(95,209,166,.55)');sg.addColorStop(.1401,'rgba(95,209,166,0)');ctx.fillStyle=sg;ctx.beginPath();ctx.arc(rx,ry,r,0,7);ctx.fill();
  for(let i=0;i<4;i++){const bx=rx+r*.7*Math.cos(i*1.9+1),by=ry+r*.7*Math.sin(i*2.3+.4)*.8;const age=((a-(Math.atan2(by-ry,bx-rx)))%(2*Math.PI)+2*Math.PI)%(2*Math.PI);ctx.fillStyle=`rgba(140,255,200,${Math.max(0,1-age/4)})`;ctx.beginPath();ctx.arc(bx,by,4,0,7);ctx.fill()}
  }
  if(window.THEME==='econ')ticker(t);
  // scan line
  ctx.globalAlpha=1;const sy=(t*120)%H;const sg2=ctx.createLinearGradient(0,sy-40,0,sy);sg2.addColorStop(0,'rgba(255,255,255,0)');sg2.addColorStop(1,'rgba(255,255,255,.05)');ctx.fillStyle=sg2;ctx.fillRect(0,sy-40,W,40);ctx.restore()}
function searchlights(t,gy,col){ctx.save();ctx.globalCompositeOperation='lighter';[[.12,0],[.88,2],[.35,4],[.65,6]].forEach(([fx,o],i)=>{const x=W*fx,a=-Math.PI/2+Math.sin(t*.45+o)*.6;const L=H*1.4;const g=ctx.createLinearGradient(x,gy,x+Math.cos(a)*L,gy+Math.sin(a)*L);g.addColorStop(0,hexA(col,.3));g.addColorStop(1,hexA(col,0));ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(x-6,gy);ctx.lineTo(x+Math.cos(a-.045)*L,gy+Math.sin(a-.045)*L);ctx.lineTo(x+Math.cos(a+.045)*L,gy+Math.sin(a+.045)*L);ctx.lineTo(x+6,gy);ctx.fill()});ctx.restore()}
function tanksRoll(t,gy,seed){ctx.save();for(let i=0;i<4;i++){const ph=((t*.03+i*.11+seed*.07)%1);const x=lerp(-W*.1,W*1.1,ph);const s=V?70:95;icon('tank',x,gy-s*.13,s,'#04060a');
  if(((t*1.3+i)%3)<.08){ctx.fillStyle='rgba(255,220,150,.9)';ctx.beginPath();ctx.arc(x+s*.58,gy-s*.29,10,0,7);ctx.fill()}}ctx.restore()}

function coinsFloat(t,gy){ctx.save();for(let i=0;i<16;i++){const sp=.03+rnd(i*4.4)*.05;const y=gy-((t*sp+rnd(i*2.7))%1)*gy*1.05;const x=W*rnd(i*9.3)+Math.sin(t+i)*20;const r=(V?12:14)+10*rnd(i*1.1);const w=Math.abs(Math.cos(t*2+i));
  ctx.globalAlpha=.55;ctx.fillStyle='#e9b52f';ctx.strokeStyle='#8a6410';ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(x,y,r*Math.max(.15,w),r,0,0,7);ctx.fill();ctx.stroke();if(w>.5){ctx.fillStyle='#8a6410';ctx.font=`${r*1.2}px B`;ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText('$',x,y+1)}}ctx.restore()}
function planes(t,gy,seed){for(let i=0;i<2;i++){const per=11+i*4,ph=((t+seed*1.7+i*5)%per)/per;const dir=i%2?-1:1;const y=gy*(.16+.14*i);const x=dir>0?lerp(-W*.12,W*1.12,ph):lerp(W*1.12,-W*.12,ph);const s=(V?90:120)*(1-.2*i);
  ctx.save();const g=ctx.createLinearGradient(x-dir*W*.3,0,x,0);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(255,255,255,.3)');ctx.strokeStyle=g;ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(x-dir*W*.3,y);ctx.lineTo(x-dir*s*.45,y);ctx.stroke();ctx.translate(x,y);ctx.scale(dir,1);icon('plane',0,0,s,'#0a0d12');ctx.restore()}}
function trucks(t,gy,seed){for(let i=0;i<3;i++){const ph=((t*.035+i*.33+seed*.07)%1);const x=lerp(W*1.1,-W*.1,ph);const s=V?70:95;icon('truck',x,gy-s*.12,s,'#04060a')}}
function ticker(t){const h=V?50:44,y=H-h;ctx.save();ctx.fillStyle='rgba(0,0,0,.78)';ctx.fillRect(0,y,W,h);ctx.fillStyle=GOLD;ctx.fillRect(0,y,W,3);
  const items=(DATA.TICK||[]);const s=items.join('     ');ctx.font=`${V?28:26}px X`;const w=ctx.measureText(s+'     ').width;let x=-(t*90%w);ctx.textBaseline='middle';ctx.textAlign='left';
  while(x<W){let xx=x;items.forEach(it=>{const up=it.includes('▲');ctx.fillStyle=up?'#5fd1a6':'#ff7b6b';ctx.fillText(it,xx,y+h/2+2);xx+=ctx.measureText(it+'     ').width});x+=w}ctx.restore()}
// full environment: palette + layers + camera push
function env(t,o){const {key,ac,ac2,gy,naval,seed,flagCode,t0,dur}=o;const z=1+.05*P(t,t0,dur);
  ctx.save();ctx.translate(W/2,gy);ctx.scale(z,z);ctx.translate(-W/2,-gy);
  ctx.drawImage(skyCanvas(key,ac,gy),0,0);
  const cl_=cloud();for(let i=0;i<5;i++){const sp=6+i*3,x=((rnd(i+seed)*W*1.4+t*sp)%(W*1.4))-W*.3,y=gy*(.12+.13*i);ctx.globalAlpha=.16+.06*(i%2);ctx.drawImage(cl_,x,y,(V?420:600)*(1+.2*i),(V?130:190)*(1+.2*i))}ctx.globalAlpha=1;
  if(flagCode){const fw=V?W*1.05:W*.62,fh=fw*.62;wavingFlag(flagCode,(W-fw)/2,gy*(V?.16:.1),fw,fh,t,.33)}
  if(window.THEME==='econ'){coinsFloat(t,gy);searchlights(t,gy,'#ffe6b0');planes(t,gy,seed)}else{flak(t,gy,seed);searchlights(t,gy,'#ffe6b0');jets(t,gy,seed,V?2:3)}
  const far=ridge(key+'f',gy,H*.16,mix(mix(ac,'#1a2433',.6),'#000',.35),seed,70,false);strip(far,t*6+seed*100);
  if(naval){sea(t,gy,H*.07,ac)}
  const near=ridge(key+'n',gy,H*.075,'#05070b',seed+5,40,true);strip(near,t*14+seed*50);
  if(!naval){if(window.THEME==='econ')trucks(t,gy,seed);else tanksRoll(t,gy,seed)}
  ctx.restore()}
function globe(t,x,y,r,col,alpha=.5){ctx.save();ctx.globalAlpha=alpha;const g=ctx.createRadialGradient(x-r*.3,y-r*.3,0,x,y,r);g.addColorStop(0,hexA(col,.25));g.addColorStop(1,hexA(col,.04));ctx.fillStyle=g;ctx.beginPath();ctx.arc(x,y,r,0,7);ctx.fill();
  ctx.fillStyle=col;for(let la=-80;la<=80;la+=10){const phi=la*Math.PI/180;const n=Math.max(6,Math.round(36*Math.cos(phi)));for(let k=0;k<n;k++){const lo=k/n*2*Math.PI+t*.25;const cx=Math.cos(phi)*Math.sin(lo),cz=Math.cos(phi)*Math.cos(lo),cy=Math.sin(phi);if(cz<0)continue;
    const land=Math.sin(lo*2.1+la*.05)+Math.cos(lo*1.3-phi*3)>.6;ctx.globalAlpha=alpha*(land?.95:.25)*(.3+.7*cz);ctx.beginPath();ctx.arc(x+cx*r,y-cy*r,land?3.2:2,0,7);ctx.fill()}}
  ctx.globalAlpha=alpha;ctx.strokeStyle=hexA(col,.7);ctx.lineWidth=3;ctx.beginPath();ctx.arc(x,y,r,0,7);ctx.stroke();
  const sa=t*.9;ctx.beginPath();ctx.ellipse(x,y,r*1.35,r*.35,-.35,0,7);ctx.strokeStyle=hexA(col,.35);ctx.lineWidth=2;ctx.stroke();const sx=x+Math.cos(sa)*r*1.35*Math.cos(-.35)-Math.sin(sa)*r*.35*Math.sin(-.35),sy=y+Math.cos(sa)*r*1.35*Math.sin(-.35)+Math.sin(sa)*r*.35*Math.cos(-.35);ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(sx,sy,6,0,7);ctx.fill();ctx.restore()}
function whyCard(l,x,y,w,h,t){const p=P(t,l.start-.3,.4);if(p<=0)return;const rank=C[l.block].rank;
  ctx.save();ctx.globalAlpha=p;const sc=.9+.1*eB(p);ctx.translate(x+w/2,y+h/2);ctx.scale(sc,sc);ctx.translate(-x-w/2,-y-h/2);
  ctx.shadowColor='rgba(0,0,0,.6)';ctx.shadowBlur=30;rr(x,y,w,h,30,'rgba(6,12,18,.92)');ctx.shadowBlur=0;rr(x,y,w,h,30,null,'#7fc8ff',5);
  const lab=l.block==='pak'?'🔍 STRENGTHS & WEAKNESSES':`🔍 WHY #${rank}?`;const lw=tw(lab,34)+70;rr(x+w/2-lw/2,y-34,lw,68,34,'#7fc8ff','#000',4);txt(lab,x+w/2,y+2,34,'#071018',{stroke:false});
  const rows=[['✔','STRENGTH',l.pro,'#2bd67b'],['✖','WEAKNESS',l.con,RED]];const rh=(h-80)/2;
  rows.forEach(([ic,head,val,col],i)=>{const q=P(t,i?wt(l,['weakness','challenge','but','holds','limits','smallest','gap','experience','imported','no','record','expensive','small'].find(w=>l.words.some(z=>z.w.toLowerCase().startsWith(w)))||'zzz')-.2:l.start+.2,.35);
    const ss2=sentStarts(l);const qq=i?P(t,(ss2.length>1?ss2[Math.min(ss2.length-1,Math.max(1,ss2.length-1))]:l.start+(l.end-l.start)*.5)-.15,.35):q;if(qq<=0)return;const yy=y+60+i*rh;ctx.save();ctx.globalAlpha*=qq;ctx.translate((1-eO(qq))*50,0);
    rr(x+30,yy,w-60,rh-24,22,hexA(col,.13),hexA(col,.8),3);ctx.fillStyle=col;ctx.beginPath();ctx.arc(x+30+70,yy+(rh-24)/2,44,0,7);ctx.fill();txt(ic,x+100,yy+(rh-24)/2+3,52,'#fff',{stroke:false});
    txt(head,x+170,yy+(rh-24)*.3,V?34:32,col,{align:'left',font:'X',stroke:false});const vs=fitSize(val,V?54:50,w-230);txt(val,x+170,yy+(rh-24)*.66,vs,WHITE,{align:'left',stroke:false});ctx.restore()});
  ctx.restore()}

