// ===== 9:16 stacked layout: header band + panning scene + subtitle band =====
if(V){
spkBubble=function(){};hud=function(){};if(window.xhud)xhud=function(){};window.NOEXC=1;
const SS=.9,SY=310,SHh=1080*SS,VW=1080/SS;// visible landscape width
const LABEL=window.VLABEL||{plan:'🎂 THE PLAN',invite:'✉️ 195 INVITATIONS',chat:'✅ EVERYONE SAID YES',prep:'🎉 PARTY DAY',montage:'❌ EVERYONE CANCELLED',sad:'🕯️ ALONE...',knock:'🚪 11:58 PM',reveal:'❓ THE ONLY GUEST',flash:'🕊️ 1999',party:'🎂 BEST. BIRTHDAY. EVER.',next:'☀️ THE NEXT MORNING'};
function targetX(l){if(!l)return 960;if(window.SPKX){if(l.spk==='n')return null;const v=SPKX[l.shot+':'+l.spk];return v==null?960:v}const r=ROOT[l.shot];if(CALLS.includes(l.shot))return l.spk==='phl'?0:1920;if(r==='reveal'||r==='flash')return 1920;if(r==='next')return l.spk==='phl'||l.spk==='tls'?0:1920;if(r==='party')return 960;if(l.shot==='plan_list')return 1500;if(r==='chat'||r==='montage')return 1300;if(l.shot==='sad_sing')return 1250;if(r==='prep')return 700;return 960}
const CAMK=LINES.map(l=>[l.start-.15,l]);
function camX(t){let prev=960,cur=960,t0=0;for(const[s,l]of CAMK){if(s>t)break;const x=targetX(l);if(x==null)continue;prev=cur;cur=x;t0=s}const k=eIO(P(t,t0,.6));const x=lerp(prev,cur,k);return cl(x,VW/2,1920-VW/2)}
function drawScene(t){const sh=shotAt(t),r=ROOT[sh];const l=curLine(t);let shx=0,shy=0;if(l&&l.spk!=='n'&&/[A-Z]{4,}.*[!?]$/.test(l.text)&&t<l.start+.35){shx=Math.sin(t*95)*7;shy=Math.cos(t*80)*5}ctx.translate(shx,shy);
 if(window.VSCENE)return VSCENE(t,sh,r);
 if(r==='hook')sceneHook(t,sh);else if(r==='title')sceneTitle(t,sh);else if(r==='plan')scenePlan(t,sh);else if(r==='invite')sceneInvite(t,sh);else if(r==='chat')sceneChat(t,sh);else if(r==='prep')scenePrep(t,sh);
 else if(/^c[a-z]{3}$/.test(r))sceneCall(t,sh);else if(r==='montage')sceneMontage(t,sh);else if(r==='sad')sceneSad(t,sh);else if(r==='knock')sceneKnock(t,sh);else if(r==='reveal')sceneReveal(t,sh);else if(r==='flash')sceneFlash(t,sh);else if(r==='party')sceneParty(t,sh);else if(r==='moral')sceneMoral(t,sh);else if(r==='next')sceneNext(t,sh);else sceneOutro(t,sh)}
function subCard(t){// dialogue subtitle for the current (or just finished) character line
 let l=null;for(const q of LINES){if(q.start-.1<=t&&t<=q.end+.6)l=q}if(!l||l.spk==='n')return;const nx=LINES[LINES.indexOf(l)+1];if(nx&&t>nx.start-.1)return;
 const a=P(t,l.start-.12,.2)*(1-P(t,l.end+.4,.2));if(a<=0)return;const size=62,maxw=940;const ws=l.words;const rows=[];let cur=[],cw=0;ctx.font=`${size}px B`;
 ws.forEach(w=>{const ww=ctx.measureText(w.w+' ').width;if(cw+ww>maxw&&cur.length){rows.push(cur);cur=[];cw=0}cur.push(w);cw+=ww});if(cur.length)rows.push(cur);
 const vis=rows.length>3?rows.slice(Math.max(0,rows.findIndex(r=>r.some(w=>w.t>t))-1)).slice(0,3):rows;
 const h=100+vis.length*size*1.18;const y0=1320;ctx.save();ctx.globalAlpha=a;const k=eB(P(t,l.start-.12,.25));ctx.translate(540,y0+h/2);ctx.scale(.9+.1*k,.9+.1*k);ctx.translate(-540,-(y0+h/2));
 rr(40,y0,1000,h,34,'rgba(10,10,30,.88)','#ffd54a',5);const im=IMG['flag_'+l.spk];ctx.save();ctx.beginPath();ctx.arc(110,y0+50,34,0,7);ctx.clip();if(im)ctx.drawImage(im,60,y0+16,102,68);ctx.restore();ctx.strokeStyle='#fff';ctx.lineWidth=4;ctx.beginPath();ctx.arc(110,y0+50,34,0,7);ctx.stroke();
 txt(C[l.spk].name,160,y0+50,40,'#ffd54a',{align:'left',stroke:false});
 vis.forEach((row,i)=>{let x=540-row.reduce((s,w)=>s+ctx.measureText(w.w+' ').width,0)/2;const y=y0+120+i*size*1.18;row.forEach(w=>{ctx.font=`${size}px B`;const ww=ctx.measureText(w.w+' ').width;const on=t>=w.t-.03,act=on&&t<w.e+.05;txt(w.w,x+ctx.measureText(w.w).width/2,y,size,act?'#ffd54a':on?'#fff':'rgba(255,255,255,.4)',{sw:size*.14});x+=ww})});ctx.restore()}
render=function(t){ctx.clearRect(0,0,W,H);const sh=shotAt(t),r=ROOT[sh];
 let g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,'#1b0f3d');g.addColorStop(.5,'#2a1458');g.addColorStop(1,'#120a2a');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
 ctx.save();ctx.globalAlpha=.5;confetti(t,.6,9);ctx.restore();
 // scene
 const cx=camX(t);ctx.save();ctx.translate(0,SY);ctx.beginPath();ctx.rect(0,0,1080,SHh);ctx.clip();ctx.scale(SS,SS);ctx.translate(-(cx-VW/2),0);drawScene(t);ctx.restore();
 if(window.VOVERLAY){const k=1080/1920;ctx.save();ctx.beginPath();ctx.rect(0,SY,1080,SHh);ctx.clip();ctx.translate(0,SY+(SHh-1080*k)/2);ctx.scale(k,k);VOVERLAY(t);ctx.restore()}
 ctx.strokeStyle='#ffd54a';ctx.lineWidth=6;ctx.strokeRect(-4,SY,1088,SHh);
 // header
 const HD=window.VHEAD||['195 INVITED.','ONLY 1 CAME 🥺'];txt(HD[0],540,72,74,'#fff',{sw:12});txt(HD[1],540,160,84,'#ffd54a',{sw:13});
 let lab=window.VLABELF?window.VLABELF(t,sh,r):LABEL[r]||'';if(CALLS.includes(sh)){const i=CALLS.indexOf(sh);lab=`EXCUSE #${i+1}: ${EXC[callCode(sh)]}`}
 if(lab){const sz=fitSize(lab,46,1000);const w=tw(lab,sz)+60;rr(540-w/2,218,w,70,22,'#e8102e','#fff',4);txt(lab,540,254,sz,'#fff',{stroke:false})}
 if(SHS.prep_room&&t>SHS.prep_room.s&&t<SHS.sad_room.s+2){const n=stillComing(t);txt('STILL COMING: '+n+' / 195',540,1870,46,n<50?'#ff6b6b':'#fff',{sw:8})}
 subCard(t);
 window.CAPY=1740;if(r!=='moral')captions(t);
 const s0=SHS[sh].s;if(t-s0<.25&&t>.3&&ROOT[sh]!==ROOT[SHORD[Math.max(0,SHORD.indexOf(sh)-1)]]){ctx.fillStyle=`rgba(255,255,255,${.4*(1-(t-s0)/.25)})`;ctx.fillRect(0,SY,1080,SHh)}
 const fi=1-P(t,0,.8),fo=P(t,TL.end-2.2,2);if(fi>0||fo>0){ctx.fillStyle=`rgba(0,0,0,${Math.max(fi,fo)})`;ctx.fillRect(0,0,W,H)}};
window.render=render}
