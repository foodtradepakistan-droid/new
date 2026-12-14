// ====================== BASKETBALL BATTLE: PHILIPPINES vs USA ======================
function skyG(c1,c2,y1=1080){const g=ctx.createLinearGradient(0,0,0,y1);g.addColorStop(0,c1);g.addColorStop(1,c2);ctx.fillStyle=g;ctx.fillRect(0,0,1920,1080)}
function ground(y,c1,c2){const g=ctx.createLinearGradient(0,y,0,1080);g.addColorStop(0,c1);g.addColorStop(1,c2);ctx.fillStyle=g;ctx.fillRect(0,y,1920,1080-y)}
function spotX(x,y,r,col){const g=ctx.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,hexA(col,.6));g.addColorStop(1,hexA(col,0));ctx.fillStyle=g;ctx.fillRect(x-r,y-r,r*2,r*2)}
function notes(t,x,y,n=4,col='#fff'){ctx.save();for(let i=0;i<n;i++){const ph=((t*.5+i/n)%1);ctx.globalAlpha=1-ph;txt(i%2?'♪':'♫',x+Math.sin(ph*6+i)*60,y-ph*200,50,col,{sw:6})}ctx.restore()}
const SPKX={};window.SPKX=SPKX;
function bub(ls,t,map){ls.forEach(l=>{const p=map[l.spk];if(p){SPKX[l.shot+':'+l.spk]=p[0];spkBubble(l,t,p[0],p[1],{w:p[2]||740,size:p[3]||48})}})}
function gagT(sh,g){const l=SH[sh]&&SH[sh].find(z=>z.gag===g);return l?l.start:1e9}
// ---------- props ----------
function bball(x,y,r,rot=0){ctx.save();ctx.translate(x,y);ctx.rotate(rot);const g=ctx.createRadialGradient(-r*.35,-r*.35,r*.1,0,0,r);g.addColorStop(0,'#ffb056');g.addColorStop(1,'#d9601a');ctx.fillStyle=g;ctx.beginPath();ctx.arc(0,0,r,0,7);ctx.fill();ctx.strokeStyle='#2a1206';ctx.lineWidth=r*.07;ctx.stroke();
 ctx.beginPath();ctx.moveTo(-r,0);ctx.lineTo(r,0);ctx.moveTo(0,-r);ctx.lineTo(0,r);ctx.stroke();ctx.beginPath();ctx.arc(-r*1.3,0,r*.95,-.75,.75);ctx.stroke();ctx.beginPath();ctx.arc(r*1.3,0,r*.95,Math.PI-.75,Math.PI+.75);ctx.stroke();ctx.restore()}
function hoop(x,y,s,o={}){ctx.save();ctx.translate(x,y);ctx.rotate(o.rot||0);ctx.scale(s,s);if(o.board!==false){ctx.fillStyle=o.glass?'rgba(220,240,255,.75)':'#fff';ctx.strokeStyle='#333';ctx.lineWidth=5;ctx.fillRect(-90,-120,180,120);ctx.strokeRect(-90,-120,180,120);ctx.strokeStyle='#e8102e';ctx.strokeRect(-36,-70,72,52)}
 ctx.strokeStyle='#ff5a1f';ctx.lineWidth=8;ctx.beginPath();ctx.ellipse(0,0,46,10,0,0,7);ctx.stroke();ctx.strokeStyle='rgba(255,255,255,.9)';ctx.lineWidth=3;for(let i=-4;i<=4;i++){ctx.beginPath();ctx.moveTo(i*11,4);ctx.lineTo(i*7,60);ctx.stroke()}ctx.beginPath();ctx.moveTo(-30,30);ctx.lineTo(30,30);ctx.moveTo(-26,50);ctx.lineTo(26,50);ctx.stroke();ctx.restore()}
function headband(x,y,R){ctx.save();ctx.beginPath();ctx.arc(x,y,R*1.01,0,7);ctx.clip();ctx.fillStyle='#e8102e';ctx.fillRect(x-R,y-R*.62,R*2,R*.2);ctx.fillStyle='#fff';ctx.fillRect(x-R,y-R*.55,R*2,R*.05);ctx.restore();ctx.strokeStyle='#000';ctx.lineWidth=R*.03;ctx.beginPath();ctx.arc(x,y,R,0,7);ctx.stroke()}
function capB(x,y,R){ctx.save();ctx.fillStyle='#1d3a8a';ctx.strokeStyle='#000';ctx.lineWidth=R*.04;ctx.beginPath();ctx.arc(x,y-R*.55,R*.78,Math.PI*1.05,Math.PI*1.95);ctx.closePath();ctx.fill();ctx.stroke();ctx.beginPath();ctx.ellipse(x-R*.85,y-R*.6,R*.4,R*.1,.2,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#e8102e';ctx.beginPath();ctx.arc(x,y-R*1.3,R*.09,0,7);ctx.fill();ctx.restore()}
function lolaD(x,y,R){ctx.save();ctx.fillStyle='#d9d9d9';ctx.strokeStyle='#111';ctx.lineWidth=R*.04;ctx.beginPath();ctx.arc(x,y-R*1.02,R*.32,0,7);ctx.fill();ctx.stroke();ctx.lineWidth=R*.05;ctx.beginPath();ctx.arc(x-R*.3,y-R*.12,R*.24,0,7);ctx.arc(x+R*.3,y-R*.12,R*.24,0,7);ctx.stroke();ctx.restore()}
function sando(x,y,s,name){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#fff';ctx.strokeStyle='#333';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-90,-140);ctx.lineTo(-45,-140);ctx.quadraticCurveTo(0,-90,45,-140);ctx.lineTo(90,-140);ctx.lineTo(110,140);ctx.lineTo(-110,140);ctx.closePath();ctx.fill();ctx.stroke();ctx.font='46px "Comic Sans MS", X';ctx.fillStyle='#1d3a8a';ctx.textAlign='center';ctx.fillText(name,0,10);ctx.fillText('#1',0,70);ctx.restore()}
function crowdRows(y0,rows,cols,R,colsL,colsR,t,jump=0){for(let r=0;r<rows;r++)for(let i=0;i<cols;i++){const x=(i+.5)*1920/cols+(r%2)*20,y=y0+r*R*1.6;const c=x<960?colsL[(i+r)%colsL.length]:colsR[(i+r)%colsR.length];const h=jump?Math.abs(Math.sin(t*8+i*1.3+r))*jump:Math.abs(Math.sin(t*2+i+r))*3;ctx.fillStyle=c;ctx.beginPath();ctx.arc(x,y-h,R,0,7);ctx.fill()}}
function arenaBG(t,o={}){skyG('#070b24','#18205a',700);
 ctx.save();ctx.globalCompositeOperation='lighter';['#4fc3ff','#ff4f7b','#ffd54a'].forEach((c,i)=>{const a=Math.sin(t*.7+i*2)*.5;ctx.fillStyle=hexA(c,.08);ctx.beginPath();ctx.moveTo(300+i*660,0);ctx.lineTo(960+Math.sin(a)*700-160,900);ctx.lineTo(960+Math.sin(a)*700+160,900);ctx.fill()});ctx.restore();
 crowdRows(380,5,40,13,['#0038A8','#CE1126','#FCD116','#fff'],['#B22234','#fff','#3C3B6E'],t,o.jump||0);
 ctx.fillStyle='#0b0f2a';ctx.fillRect(0,640,1920,30);
 // floor
 const g=ctx.createLinearGradient(0,670,0,1080);g.addColorStop(0,'#c98b4a');g.addColorStop(1,'#e8b06a');ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(200,670);ctx.lineTo(1720,670);ctx.lineTo(1920,1080);ctx.lineTo(0,1080);ctx.closePath();ctx.fill();ctx.fillStyle='#b8783a';ctx.fillRect(0,670,200,410);ctx.fillRect(1720,670,200,410);
 ctx.strokeStyle='rgba(120,60,20,.25)';ctx.lineWidth=2;for(let i=0;i<30;i++){const x=200+i*52;ctx.beginPath();ctx.moveTo(x,670);ctx.lineTo((x-960)*1.25+960,1080);ctx.stroke()}
 ctx.strokeStyle='#fff';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(960,670);ctx.lineTo(960,1080);ctx.stroke();ctx.beginPath();ctx.ellipse(960,860,200,60,0,0,7);ctx.stroke();
 ctx.save();ctx.globalAlpha=.8;ctx.beginPath();ctx.ellipse(960,860,70,22,0,0,7);ctx.fillStyle='#0038A8';ctx.fill();ctx.restore()}
// ---------- score ----------
const PTS=LINES.filter(l=>l.point).map(l=>[l.start+.3,l.point]);const RNDS=LINES.filter(l=>l.rnd).map(l=>[l.start-1.3,l.rnd]);
const TOPIC=['','HISTORY','PRO LEAGUES','COURTS','GEAR','THE FANS','TROPHIES','FINAL: 1-ON-1'];
function scoreAt(t){let p=0,u=0,last=-1e9,who=null;for(const[s,w]of PTS)if(t>=s){if(w==='phl')p++;else u++;last=s;who=w}const fin=SH.fin_play&&SH.fin_play.find(l=>l.gag==='score');if(fin&&t>=fin.start+.3){p++;last=Math.max(last,fin.start+.3);who='phl'}return{p,u,last,who}}
function roundAt(t){let r=0;for(const[s,n]of RNDS)if(t>=s)r=n;return r}
function scoreboard(t,y=60,sc=1,x=960){if(window.CAMON)return;const S=scoreAt(t),r=roundAt(t);if(!r)return;ctx.save();ctx.translate(x,y);ctx.scale(sc,sc);rr(-360,-46,720,120,22,'rgba(8,10,30,.92)','#ffd54a',5);
 txt(`ROUND ${r} · ${TOPIC[r]}`,0,-16,30,'#ffd54a',{font:'X',stroke:false});const k=1+.35*Math.exp(-(t-S.last)*5);
 ['phl','usa'].forEach((c,i)=>{const im=IMG['flag_'+c];const x=i?250:-250;ctx.save();ctx.beginPath();ctx.arc(x,36,26,0,7);ctx.clip();if(im)ctx.drawImage(im,x-40,10,80,54);ctx.restore();txt(i?'USA':'PHL',i?170:-170,36,34,'#fff',{stroke:false})});
 txt(String(S.p),-60,36,58,'#fff',{stroke:false,scale:S.who==='phl'?k:1});txt('—',0,36,40,'#888',{stroke:false});txt(String(S.u),60,36,58,'#fff',{stroke:false,scale:S.who==='usa'?k:1});ctx.restore()}
function pointFx(t){if(window.CAMON)return;const S=scoreAt(t);if(t-S.last<0||t-S.last>1.6)return;const k=eB(P(t,S.last,.3)),a=1-P(t,S.last+1.2,.4);txt(S.who==='phl'?'+1 🇵🇭 PHILIPPINES':'+1 🇺🇸 USA',960,300,96,S.who==='phl'?'#ffd54a':'#7fd3ff',{scale:k,alpha:a,sw:14,glow:'#fff'});confetti(t,a*.9,S.who==='phl'?1:2)}
function roundSlam(t){for(const[s,n]of RNDS){const d=t-s;if(d<0||d>1.5)continue;const k=eB(P(t,s,.3)),a=1-P(t,s+1.1,.4);ctx.fillStyle=`rgba(0,0,0,${.45*a})`;ctx.fillRect(0,0,1920,1080);txt(`ROUND ${n}`,960,440,170,'#ffd54a',{scale:k,alpha:a,sw:20,glow:'#ff8a00'});txt(TOPIC[n],960,590,80,'#fff',{scale:k,alpha:a,sw:12});bball(960+Math.cos(t*6)*0,300,60*k,t*8)}}
// ---------- studio ----------
function studio(t,sh,o={}){const ls=SH[sh];arenaBG(t,o);
 // judge desk
 const jy=470;B_('can',960,jy-40,100,t,{mood:moodOf('can',t,'normal'),look:'c'});rr(780,jy+20,360,150,16,'#5a3a1e','#2a1a0a',5);rr(860,jy+50,200,50,10,'#ffd54a','#7a5a00',3);txt('JUDGE',960,jy+76,30,'#5a3a1e',{stroke:false});
 const gv=ls&&ls.find(l=>l.spk==='can'&&t>l.start&&t<l.start+.4);emo('🔨',1100,jy+10,70,gv?-.8:-.2);
 const pm=moodOf('phl',t,'normal'),um=moodOf('usa',t,'normal');const bounce=v=>Math.abs(Math.sin(t*Math.PI*2*.9+v))*8;
 B_('phl',380,760-bounce(0),150,t,{mood:pm,look:'r'});headband(380,760-bounce(0),150);B_('usa',1540,760-bounce(1),150,t,{mood:um,look:'l'});capB(1540,760-bounce(1),150);
 bball(560,900,40,t*3);bball(1360,900,40,-t*3);
 if(ls)bub(ls,t,{phl:[380,600,760,50],usa:[1540,600,760,50],can:[960,330,860,50]});scoreboard(t);pointFx(t)}
// ---------- cutaway scenes ----------
function smallPair(t,ls,ph=[230,900],us=[1690,900],R=90){B_('phl',ph[0],ph[1],R,t,{mood:moodOf('phl',t,'normal'),look:'r'});headband(ph[0],ph[1],R);B_('usa',us[0],us[1],R,t,{mood:moodOf('usa',t,'normal'),look:'l'});capB(us[0],us[1],R);bub(ls,t,{phl:[ph[0],ph[1]-R-30,620],usa:[us[0],us[1]-R-30,620],can:[960,200,700]})}
function sHistory(t,sh){const ls=SH[sh];const ph=ls.find(l=>/brought it/.test(l.text));const toPH=ph&&t>ph.start;
 ctx.save();ctx.filter='sepia(.7)';if(!toPH){skyG('#c9a46a','#8a6a3a');ctx.fillStyle='#7a5228';for(let x=0;x<1920;x+=60)ctx.fillRect(x,0,30,700);ctx.fillStyle='#5a3a1e';ctx.fillRect(0,330,1920,24);ground(700,'#a8783a','#6b4a22');
  [[400,330],[1520,330]].forEach(([x,y])=>{ctx.fillStyle='#c48a3a';ctx.beginPath();ctx.moveTo(x-60,y);ctx.lineTo(x+60,y);ctx.lineTo(x+44,y+90);ctx.lineTo(x-44,y+90);ctx.closePath();ctx.fill();ctx.strokeStyle='#6b4423';ctx.lineWidth=4;for(let i=1;i<4;i++){ctx.beginPath();ctx.moveTo(x-60+i*4,y+i*22);ctx.lineTo(x+60-i*4,y+i*22);ctx.stroke()}});
  const lad=ls.find(l=>/ladder/.test(l.text));if(lad&&t>wt(lad,'ladder')){ctx.strokeStyle='#5a3a1e';ctx.lineWidth=10;ctx.beginPath();ctx.moveTo(1440,700);ctx.lineTo(1500,330);ctx.moveTo(1520,700);ctx.lineTo(1580,330);ctx.stroke();for(let i=1;i<8;i++){ctx.beginPath();ctx.moveTo(1440+i*7.5,700-i*46);ctx.lineTo(1520+i*7.5,700-i*46);ctx.stroke()}ball('usa',1540,520-Math.abs(Math.sin(t*3))*40,50,{mood:'sad',shadow:false},t)}
  bball(400,380,30,0);}
 else{skyG('#9ad0ff','#fff1c9',700);ground(700,'#c9b48a','#9a845a');ctx.strokeStyle='#5a3a1e';ctx.lineWidth=14;ctx.beginPath();ctx.moveTo(1300,700);ctx.lineTo(1300,300);ctx.stroke();hoop(1300,310,1,{board:true});ctx.fillStyle='#2e7a3a';ctx.beginPath();ctx.arc(300,300,160,0,7);ctx.fill();ctx.fillStyle='#6b4423';ctx.fillRect(285,300,30,400);
  for(let i=0;i<5;i++)ball('phl',700+i*110,660-Math.abs(Math.sin(t*4+i))*30,45,{mood:'happy',shadow:false},t);bball(900,560-Math.abs(Math.sin(t*4))*80,26,t*4)}
 ctx.restore();for(let i=0;i<90;i++){ctx.fillStyle=`rgba(0,0,0,${.12*rnd(i+Math.floor(t*24))})`;ctx.fillRect(1920*rnd(i*3+Math.floor(t*24)),1080*rnd(i*7+Math.floor(t*24)),3,3)}
 popTxt(toPH?'1910s · PHILIPPINES 🇵🇭':'1891 · SPRINGFIELD, MASSACHUSETTS 🇺🇸',960,90,56,'#fff',toPH?ph.start:SHS[sh].s+.2,t);
 const nv=ls.find(l=>/NEVER/.test(l.text));if(nv)popTxt('...AND NEVER GAVE IT BACK 😏',960,190,64,'#ffd54a',wt(nv,'NEVER'),t,{rot:-.03});
 smallPair(t,ls);scoreboard(t,1010,.55)}
function card(x,y,w,h,title,lines_,col,k){if(k<=0)return;ctx.save();ctx.translate(x,y);ctx.scale(k,k);ctx.shadowColor='rgba(0,0,0,.5)';ctx.shadowBlur=30;rr(-w/2,-h/2,w,h,28,'#fff');ctx.shadowBlur=0;ctx.fillStyle=col;ctx.beginPath();ctx.roundRect(-w/2,-h/2,w,130,[28,28,0,0]);ctx.fill();txt(title,0,-h/2+65,70,'#fff',{stroke:false});lines_.forEach((s,i)=>txt(s,0,-h/2+190+i*62,38,'#222',{font:'X',stroke:false}));ctx.restore()}
function sLeagues(t,sh){const ls=SH[sh];arenaBG(t);ctx.fillStyle='rgba(0,0,0,.35)';ctx.fillRect(0,0,1920,1080);
 const tn=ls[0].start,tp=ls[1].start;card(1400,470,700,520,'NBA 🇺🇸',['Founded 1946','Richest league on Earth','Billion-dollar teams','Watched worldwide'],'#1d3a8a',eB(P(t,tn,.35)));
 card(520,470,700,520,'PBA 🇵🇭',['Founded 1975','Asia\'s FIRST pro league','Shampoo ads 🧴','Some became senators 🏛️'],'#CE1126',eB(P(t,tp,.35)));
 const kc=ls.find(l=>/kiss cam/.test(l.text)),vc=ls.find(l=>/videoke cam/.test(l.text));
 if(kc&&t>kc.start){ctx.fillStyle='rgba(0,0,0,.6)';ctx.fillRect(0,0,1920,1080);rr(1100,180,620,380,20,'#111','#fff',6);txt('KISS CAM 💋',1410,230,48,'#ff4f7b',{stroke:false});ball('usa',1330,400,70,{mood:'happy',shadow:false},t);ball('usa',1490,400,70,{mood:'happy',shadow:false},t);emo('💕',1410,330,60)}
 if(vc&&t>vc.start){rr(200,180,620,380,20,'#111','#fff',6);txt('VIDEOKE CAM 🎤',510,230,48,'#ffd54a',{stroke:false});ball('phl',510,410,90,{mood:'happy',talk:Math.abs(Math.sin(t*10)),shadow:false},t);emo('🎤',600,440,60,-.4);notes(t,510,330,4,'#ffd54a')}
 smallPair(t,ls,[230,920],[1690,920],80);scoreboard(t,1010,.55)}
function postHoop(x,y,s,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#777';ctx.fillRect(-16,-560,32,560);ctx.fillRect(-120,-540,240,14);ctx.strokeStyle='#222';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-400,-500);ctx.quadraticCurveTo(-200,-470,-120,-530);ctx.moveTo(120,-530);ctx.quadraticCurveTo(300,-480,500,-510);ctx.stroke();ctx.restore();hoop(x+40*s,y-360*s,s*.9,{board:true})}
function treeHoop(x,y,s,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#6b4423';ctx.fillRect(-26,-420,52,420);ctx.fillStyle='#2e8a3a';[[0,-460,190],[-140,-400,120],[140,-400,120],[0,-560,130]].forEach(([a,b,r])=>{ctx.beginPath();ctx.arc(a,b,r,0,7);ctx.fill()});emo('🥭',-60,-420,50);emo('🥭',90,-470,44);ctx.restore();hoop(x+70*s,y-300*s,s*.8,{board:false})}
function sCourts(t,sh){const ls=SH[sh];
 if(sh==='r3_usa'){ctx.save();ctx.beginPath();ctx.rect(0,0,960,1080);ctx.clip();skyG('#3a4a6a','#c9d4e6',600);ctx.fillStyle='#dfe8f2';ctx.fillRect(0,0,960,600);ground(600,'#e8b06a','#c98b4a');hoop(480,330,1.1,{glass:true});ctx.save();ctx.globalCompositeOperation='lighter';spotX(480,250,300,'#ffffff');ctx.restore();txt('❄️ A/C',800,120,40,'#2a5a9a',{stroke:false});ctx.restore();
  ctx.save();ctx.beginPath();ctx.rect(960,0,960,1080);ctx.clip();skyG('#4fb8ff','#d9f2ff',650);ground(650,'#9a9a9a','#6a6a6a');ctx.strokeStyle='#fff';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(1100,820);ctx.lineTo(1500,700);ctx.stroke();postHoop(1600,650,.8,t);
  const ck=gagT(sh,'chicken'),ch=ls.find(l=>/chicken/.test(l.text));const ct=Math.min(ck,ch?ch.start:1e9);if(t>ct-.3)emo('🐔',lerp(2000,1300,eO(P(t,ct-.3,.8))),780,120);ctx.restore();
  ctx.fillStyle='#fff';ctx.fillRect(955,0,10,1080);txt('🇺🇸 USA',480,90,60,'#fff',{sw:10});txt('🇵🇭 PHILIPPINES',1440,90,60,'#fff',{sw:10});smallPair(t,ls,[230,900],[1690,900],80);scoreboard(t,1000,.6)}
 else if(sh==='r3_mont'){const l0=ls[0];const tp=wt(l0,'electric'),tt=wt(l0,'mango'),ts=wt(l0,'street');const car=gagT(sh,'car');
  skyG('#4fb8ff','#e6f6ff',650);ground(650,'#9aa0a8','#6a7078');
  if(t<tt){postHoop(960,700,1.1,t);ball('phl',700,620,70,{mood:'happy'},t);bball(820,560-Math.abs(Math.sin(t*5))*100,30,t*4);popTxt('🔌 ELECTRIC POST',960,140,70,'#ffd54a',tp,t)}
  else if(t<ts){skyG('#ffd28a','#fff1c9',650);ground(650,'#8a6a3a','#5a4422');treeHoop(960,690,1.1,t);ball('phl',650,620,70,{mood:'happy'},t);bball(780,540-Math.abs(Math.sin(t*5))*90,30,t*4);popTxt('🌳 MANGO TREE',960,140,70,'#ffd54a',tt,t)}
  else{ctx.fillStyle='#4a4f5a';ctx.fillRect(0,650,1920,430);ctx.fillStyle='#ffd54a';for(let x=0;x<1920;x+=160)ctx.fillRect(x,880,80,10);ctx.fillStyle='#d9c9a8';for(let i=0;i<7;i++)ctx.fillRect(i*290,320,250,330);
   hoop(300,450,.9,{board:true});const aside=t>car&&t<car+4.5;const xs=[700,900,1100,1300];xs.forEach((x,i)=>{const y=aside?(i%2?720:1020):860;ball(i%2?'phl':'kid',x,y,55,{mood:'happy'},t)});
   if(t>car){const jx=lerp(2200,-300,P(t,car+.4,3.2));jeep(jx,920,t,'BACLARAN')}popTxt('🛣️ THE MIDDLE OF THE STREET',960,140,62,'#ffd54a',ts,t);if(t>car&&t<car+1.6)popTxt('🚙 CAR!!',960,330,140,'#ff3b3b',car,t)}
  smallPair(t,ls,[180,960],[1740,960],70);scoreboard(t,1010,.55)}
 else{const l0=ls[0];const tw_=wt(l0,'wedding'),tf=wt(l0,'fiesta'),tr=wt(l0,'rice');skyG('#4fb8ff','#e6f6ff',650);ground(650,'#9aa0a8','#6a7078');
  const pans=[[tw_,'💒 WEDDING','#ffe6f0'],[tf,'🎉 FIESTA','#fff1c9'],[tr,'🌾 RICE DRYING','#fff7d0']];pans.forEach(([tt,lab,c],i)=>{if(t<tt)return;const k=eB(P(t,tt,.35));const x=330+i*630;ctx.save();ctx.translate(x,500);ctx.scale(k,k);rr(-290,-300,580,560,24,c,'#333',6);hoop(170,-160,.6,{board:true});
   if(i===0){ball('phl',-60,80,70,{mood:'happy',shadow:false},t);ball('phl',80,80,64,{mood:'happy',shadow:false},t);ctx.fillStyle='rgba(255,255,255,.85)';ctx.beginPath();ctx.moveTo(40,20);ctx.quadraticCurveTo(80,-40,130,20);ctx.lineTo(150,160);ctx.lineTo(40,160);ctx.fill();emo('💐',0,170,50)}
   if(i===1){ctx.fillStyle='#8b5a2b';ctx.fillRect(-240,60,480,40);['#0038A8','#CE1126','#FCD116'].forEach((cc,j)=>{for(let q=0;q<6;q++){ctx.fillStyle=[ '#0038A8','#CE1126','#FCD116'][(q+j)%3];ctx.beginPath();ctx.moveTo(-250+q*90,-60+j*30);ctx.lineTo(-210+q*90,-60+j*30);ctx.lineTo(-230+q*90,-30+j*30);ctx.fill()}});ball('phl',-60,10,50,{mood:'happy',shadow:false,talk:Math.abs(Math.sin(t*8))},t);emo('🎤',0,20,40)}
   if(i===2){ctx.fillStyle='#e6c25a';ctx.fillRect(-250,-20,500,250);for(let q=0;q<120;q++){ctx.fillStyle='#c49a2a';ctx.fillRect(-250+500*rnd(q*3),-20+250*rnd(q*7),5,3)}ball('phl',-150,-60,50,{mood:'happy',shadow:false},t);emo('🧹',-80,-40,50)}
   txt(lab,0,220,46,'#222',{stroke:false});ctx.restore()});
  const rq=ls.find(l=>/RICE/.test(l.text));if(rq)popTxt('🍚 ON A BASKETBALL COURT?!',960,90,60,'#ff3b3b',rq.start,t);smallPair(t,ls,[180,960],[1740,960],80);scoreboard(t,1010,.55)}}
function sGear(t,sh){const ls=SH[sh];arenaBG(t);ctx.fillStyle='rgba(0,0,0,.4)';ctx.fillRect(0,0,1920,1080);
 rr(1080,160,620,560,30,'rgba(29,58,138,.9)','#fff',6);emo('👟',1390,400,260,-.1);const pr=gagT(sh,'price');if(t>ls[0].start){txt('$200',1390,630,90,'#7fff9a',{sw:10})}
 const sl=gagT(sh,'slipper');if(t>sl){const k=eB(P(t,sl,.4));ctx.save();ctx.translate(540,440);ctx.scale(k,k);rr(-310,-280,620,560,30,'rgba(206,17,38,.9)','#fff',6);emo('🩴',0,-40,260,.2);if(t>pr)txt('$2',0,190,90,'#ffd54a',{sw:10});ctx.restore()}
 const ff=ls.find(l=>/flies off/.test(l.text));if(ff&&t>wt(ff,'flies')){const q=P(t,wt(ff,'flies'),1.4);emo('🩴',lerp(540,960,q),lerp(400,120,Math.sin(q*Math.PI))-q*100,120,q*12,1-P(t,wt(ff,'flies')+1.2,.3))}
 const sd=gagT(sh,'sando');if(t>sd){ctx.fillStyle='rgba(0,0,0,.5)';ctx.fillRect(0,0,1920,1080);sando(560,500,1.6,'PHIL.');const fr=t;ctx.save();ctx.translate(1390,470);rr(-220,-260,440,520,10,'#5a3a1e','#2a1a0a',10);rr(-180,-220,360,440,6,'#1d3a8a');txt('USA',0,-40,90,'#fff',{stroke:false});txt('23',0,80,110,'#e8102e',{stroke:false});ctx.restore()}
 if(t>pr&&t<sd)popTxt('SAME LOVE FOR THE GAME ❤️',960,980,56,'#fff',pr+1.5,t);smallPair(t,ls,[200,920],[1720,920],80);scoreboard(t,1010,.55)}
function sFans(t,sh){const ls=SH[sh];
 if(sh==='r5_usa'){arenaBG(t);ctx.fillStyle='rgba(0,0,0,.45)';ctx.fillRect(0,0,1920,1080);ctx.strokeStyle='#fff';ctx.lineWidth=5;for(let side=0;side<2;side++)for(let r=0;r<4;r++){const n=8>>r;for(let i=0;i<n;i++){const x=side?1700-r*160:220+r*160,y=180+(i+.5)*(560/n);ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+(side?-120:120),y);ctx.stroke()}}
  txt('🏀 MARCH MADNESS',960,220,80,'#ffd54a',{sw:12});txt('68 TEAMS',960,330,56,'#fff',{sw:8});const sb=ls.find(l=>/Super Bowl/.test(l.text));if(sb&&t>wt(sb,'Super')){emo('🏈',960,520,200);const no=ls.find(l=>/football/.test(l.text));if(no&&t>no.start)popTxt('❌ WRONG SPORT',960,700,80,'#ff3b3b',no.start,t)}
  smallPair(t,ls,[230,900],[1690,900],90);scoreboard(t,1010,.55)}
 else if(sh==='r5_arena'){skyG('#050a24','#162060');const jump=60;crowdRows(140,14,48,14,['#0038A8','#CE1126','#FCD116','#fff'],['#0038A8','#CE1126','#FCD116','#fff'],t,10);
  ctx.save();ctx.globalCompositeOperation='lighter';for(let i=0;i<40;i++)spotX(1920*rnd(i*3),600*rnd(i*7),30,'#ffffff');ctx.restore();ctx.fillStyle='#c98b4a';ctx.fillRect(560,720,800,360);ctx.strokeStyle='#fff';ctx.lineWidth=5;ctx.strokeRect(600,760,720,280);
  const l1=ls.find(l=>l.spk==='n');const n=l1?Math.round(38115*eO(P(t,l1.start,3))):0;if(l1&&t>l1.start-.2){rr(560,330,800,230,26,'rgba(8,10,30,.9)','#ffd54a',6);txt(n.toLocaleString('en-US'),960,410,120,'#ffd54a',{stroke:false});txt('FANS · FIBA WORLD CUP RECORD',960,510,40,'#fff',{font:'X',stroke:false})}
  popTxt('2023 · PHILIPPINE ARENA 🇵🇭',960,90,60,'#fff',ls[0].start,t);smallPair(t,ls,[230,940],[1690,940],80);scoreboard(t,1010,.55)}
 else{const g=ctx.createLinearGradient(0,0,0,1080);g.addColorStop(0,'#ffe0b0');g.addColorStop(1,'#e8a868');ctx.fillStyle=g;ctx.fillRect(0,0,1920,1080);ground(820,'#c98b4a','#8d5a33');
  rr(1060,200,720,440,20,'#111');ctx.save();ctx.beginPath();ctx.rect(1080,220,680,400);ctx.clip();arenaBG(t);ctx.restore();txt('🇵🇭 GILAS PILIPINAS',1420,250,36,'#fff',{sw:6});
  const lt=ls.find(l=>l.spk==='lol');const sh_=lt&&t>lt.start&&t<lt.end?Math.sin(t*60)*10:0;B_('lol',640+sh_,720,150,t,{mood:moodOf('lol',t,'angry'),look:'r'});lolaD(640+sh_,720,150);if(lt&&t>lt.start)emo('🩴',800,560,90,Math.sin(t*10)*.5);
  B_('phl',220,760,100,t,{mood:moodOf('phl',t,'happy'),look:'r'});headband(220,760,100);B_('usa',1700,820,90,t,{mood:moodOf('usa',t,'normal'),look:'l'});capB(1700,820,90);
  const lt2=ls[0];[['🚙 JEEPNEYS: STOPPED','Jeepney'],['🏢 OFFICES: STOPPED','Offices']].forEach(([s,w],i)=>{const tt=wt(lt2,w);if(t>tt&&t<(lt?lt.start:1e9))popTxt(s,960,120+i*90,56,'#ffd54a',tt,t)});
  bub(ls,t,{phl:[260,620,620],lol:[700,520,760],usa:[1650,690,600]});scoreboard(t,1010,.55)}}
function sCups(t,sh){const ls=SH[sh];arenaBG(t);ctx.fillStyle='rgba(0,0,0,.45)';ctx.fillRect(0,0,1920,1080);
 rr(1000,150,800,600,20,'#5a3a1e','#2a1a0a',8);for(let r=0;r<3;r++)ctx.fillRect(1020,330+r*170,760,14);const tu=ls[0].start;for(let i=0;i<17;i++){const tt=tu+.2+i*.18;if(t<tt)continue;const k=eB(P(t,tt,.2));emo('🥇',1080+(i%7)*105,280+Math.floor(i/7)*170,80*k)}
 for(let i=0;i<8;i++){const tt=wt(ls[0],'Eight')+i*.12;if(t<tt)continue;emo('🏅',1080+i*90,620,60)}txt('USA: 17 MEN · 8 WOMEN (IN A ROW)',1400,710,30,'#ffd54a',{sw:5});
 const pb=ls.find(l=>/bronze/.test(l.text));if(pb&&t>wt(pb,'bronze')){rr(160,330,560,420,20,'#5a3a1e','#2a1a0a',8);emo('🥉',440,500,180);txt('1954 · WORLD CHAMPIONSHIP',440,650,34,'#fff',{sw:5});txt('Best ever by an Asian team',440,700,28,'#ffd54a',{font:'X',sw:4})}
 const sh2=ls.find(l=>/shiny/.test(l.text));if(sh2&&t>sh2.start){ctx.save();ctx.globalCompositeOperation='lighter';spotX(440,500,200,'#ffd27a');ctx.restore()}
 smallPair(t,ls,[230,930],[1690,930],80);scoreboard(t,1010,.55)}
function bgyCourt(t,o={}){skyG(o.eve?'#ff8a5c':'#4fb8ff',o.eve?'#ffd28a':'#e6f6ff',650);ctx.fillStyle='#d9c9a8';for(let i=0;i<8;i++){const h=180+90*rnd(i);ctx.fillRect(i*250-30,650-h,220,h);ctx.fillStyle='#b8322a';ctx.fillRect(i*250-40,650-h-20,240,24);ctx.fillStyle='#d9c9a8'}
 ground(640,'#a8a8a8','#7a7a7a');ctx.strokeStyle='#fff';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(960,640);ctx.lineTo(960,1080);ctx.stroke();ctx.beginPath();ctx.ellipse(960,850,180,50,0,0,7);ctx.stroke();
 ctx.fillStyle='#fff3b0';ctx.beginPath();ctx.arc(1700,140,o.eve?60:80,0,7);ctx.fill();if(!o.eve){ctx.save();ctx.globalCompositeOperation='lighter';spotX(1700,140,300,'#fff3b0');ctx.restore();rr(1450,40,220,80,16,'#fff','#e8102e',5);txt('35°C 🥵',1560,82,40,'#e8102e',{stroke:false})}
 const ringFall=o.fall||0;ctx.save();ctx.fillStyle='#777';ctx.fillRect(184,140,32,500);ctx.restore();if(ringFall<1)hoop(260+ringFall*40,330+ringFall*ringFall*300,.9,{board:true,rot:ringFall*1.2});else hoop(320,620,.9,{board:true,rot:1.4});
 treeHoop(1680,640,1,t)}
function sFinal(t,sh){const ls=SH[sh];
 if(sh==='fin_intro'){studio(t,sh);return}
 if(sh==='fin_court'){bgyCourt(t);for(let i=0;i<14;i++){const x=80+i*135,y=i%2?720:1000;if(Math.abs(x-960)<300&&y>900)continue;ball(i%3?'phl':'kid',x,y-Math.abs(Math.sin(t*3+i))*10,44,{mood:'happy'},t)}
  B_('kid',1200,880,60,t,{mood:'happy',look:'l'});emo('🍢',1290,900,60);txt('FISHBALL ₱10',1240,970,24,'#fff',{sw:5});ctx.fillStyle='#e8102e';ctx.fillRect(420,880,90,70);B_('phl',465,830,55,t,{mood:'happy',look:'r',talk:Math.abs(Math.sin(t*7))*.5});emo('🎤',520,840,40);txt('TITO',465,980,24,'#fff',{sw:5});
  B_('lol',1500,880,60,t,{mood:'normal',look:'l'});lolaD(1500,880,60);
  const rf=ls.find(l=>/referee/.test(l.text));if(rf&&t>rf.start){B_('phl',960,700,60,t,{mood:'smug',look:'c'});emo('📣',1010,720,40);txt('MANG TONY',960,790,24,'#fff',{sw:5});const r2=ls.find(l=>/barangay captain/.test(l.text));if(r2)[['👨‍⚖️ REFEREE','referee'],['🏅 BARANGAY CAPTAIN','captain'],['📋 COACH','coach'],['👨 UNCLE','uncle']].forEach(([s,w],i)=>{const tt=wt(r2,w);if(t>tt)popTxt(s,1500,180+i*70,40,'#ffd54a',tt,t)})}
  B_('usa',1250,700,110,t,{mood:moodOf('usa',t,'smug'),look:'l'});capB(1250,700,110);B_('phl',680,700,100,t,{mood:moodOf('phl',t,'smug'),look:'r'});headband(680,700,100);bball(800,760-Math.abs(Math.sin(t*4))*80,26,t*5);
  popTxt('2 P.M. · BARANGAY COURT',960,90,56,'#fff',ls[0].start,t);bub(ls,t,{usa:[1250,560,600],phl:[680,560,600],kid:[1200,780,560]});scoreboard(t,1010,.55);return}
 // fin_play
 const td=gagT(sh,'dunk'),tf=gagT(sh,'fall'),tl=gagT(sh,'layup'),ts=gagT(sh,'score');const fall=cl((t-tf-.5)/1.0);bgyCourt(t,{fall});
 crowdRows(980,1,16,40,['#0038A8','#CE1126','#FCD116'],['#0038A8','#CE1126','#FCD116'],t,t>ts?50:6);
 let ux=1250,uy=700,px=680,py=700,bx=800,by=700;
 if(t>td&&t<tl){const q=P(t,td,1.6);ux=lerp(1250,420,eIO(q));uy=700-Math.sin(q*Math.PI)*260;bx=ux-60;by=uy-60}
 if(t>=tl){ux=420;uy=760;const q=P(t,tl,4.5);px=lerp(680,1500,eIO(cl(q*1.3)));py=700-(q>.7?Math.sin((q-.7)/.3*Math.PI)*200:0);bx=t<ts?lerp(px+60,1750,cl((q-.75)/.25)):1750;by=t<ts?lerp(py-60,360,cl((q-.75)/.25))-Math.sin(cl((q-.75)/.25)*Math.PI)*200:380+(t-ts)*200;if(by>600)by=600;
  const ffk=cl((q-.3)/.4);if(ffk>0&&ffk<1)emo('🩴',lerp(px,px-200,ffk),py-Math.sin(ffk*Math.PI)*300,70,ffk*10)}
 B_('usa',ux,uy,110,t,{mood:moodOf('usa',t,'smug'),look:t>tl?'r':'l'});capB(ux,uy,110);B_('phl',px,py,100,t,{mood:moodOf('phl',t,'happy'),look:'r'});headband(px,py,100);bball(bx,by,26,t*6);
 if(t>tf+.5&&t<tl)popTxt('💥 THE RING FELL OFF!',960,140,80,'#ff3b3b',tf+.6,t);if(t>ts){popTxt('🏀 SCORE!',960,200,150,'#ffd54a',ts,t,{glow:'#ff8a00'});confetti(t,1,4)}
 B_('lol',1500,880,60,t,{mood:moodOf('lol',t,'normal'),look:'l'});lolaD(1500,880,60);const nod=ls.find(l=>/nods once/.test(l.text));if(nod&&t>wt(nod,'nods')&&t<wt(nod,'nods')+2)popTxt('👵 *nods*',1500,760,44,'#fff',wt(nod,'nods'),t);
 B_('can',1800,600,70,t,{mood:moodOf('can',t,'normal'),look:'l'});
 bub(ls,t,{usa:[ux,uy-150,600],lol:[1500,780,560],kid:[960,900,700],can:[1750,500,560]});scoreboard(t,1010,.55)}
function sVerdict(t,sh){const ls=SH[sh];
 if(sh==='ver_judge'){studio(t,sh);ctx.save();ctx.globalCompositeOperation='lighter';spotX(960,400,600,'#ffd27a');ctx.restore();const cr=gagT(sh,'crown');
  if(t>cr){const k=eB(P(t,cr,.4));ctx.save();ctx.translate(1540,420);ctx.scale(k,k);rr(-230,-50,460,100,24,'#1d3a8a','#ffd54a',5);txt('🏆 KING OF BASKETBALL',0,2,34,'#fff',{stroke:false});ctx.restore();ctx.save();ctx.translate(380,420);ctx.scale(k,k);rr(-230,-50,460,100,24,'#CE1126','#ffd54a',5);txt('❤️ HEART OF BASKETBALL',0,2,34,'#fff',{stroke:false});ctx.restore();confetti(t,1,6)}
  const life=ls.find(l=>/It's life/.test(l.text));if(life)popTxt('BASKETBALL IS LIFE 🇵🇭',960,190,70,'#ffd54a',wt(life,'life'),t);return}
 bgyCourt(t,{eve:1});const dn=gagT(sh,'dinner');const run=t>dn+1?P(t,dn+1,2):0;
 B_('usa',lerp(1250,2200,run),720,110,t,{mood:moodOf('usa',t,'happy'),look:'r'});capB(lerp(1250,2200,run),720,110);B_('phl',lerp(680,-300,run),720,100,t,{mood:moodOf('phl',t,'smug'),look:'l'});headband(lerp(680,-300,run),720,100);
 B_('can',1000,760,80,t,{mood:moodOf('can',t,'happy'),look:'l'});const hk=ls.find(l=>/hockey/.test(l.text));if(hk&&t>hk.start)emo('🏒',1080,770,70,.4);
 const lx=t>dn-1?lerp(2100,1550,eO(P(t,dn-1,.6))):2400;B_('lol',lx,760,100,t,{mood:moodOf('lol',t,'angry'),look:'l'});lolaD(lx,760,100);if(t>dn)emo('🍲',lx-120,800,60);
 if(t>dn)popTxt('🍚 DINNER = GAME OVER',960,120,70,'#ffd54a',dn+.3,t);bub(ls,t,{usa:[1250,570,600],phl:[680,570,600],can:[1000,640,640],lol:[1550,620,600]})}
function sOutro(t,sh){const ls=SH[sh];arenaBG(t,{jump:6});ctx.fillStyle='rgba(0,0,0,.4)';ctx.fillRect(0,0,1920,1080);
 B_('phl',560,760,150,t,{mood:'happy',look:'r'});headband(560,760,150);B_('usa',1360,760,150,t,{mood:'happy',look:'l'});capB(1360,760,150);bball(960,820,50,t*3);
 const k=eB(P(t,ls[0].start,.4));ctx.save();ctx.translate(960,250);ctx.scale(k,k);rr(-700,-150,1400,300,30,'#fff','#ffd54a',8);txt('WHO LOVES BASKETBALL MORE?',0,-70,64,'#111',{stroke:false});txt('🇵🇭 PHILIPPINES   or   🇺🇸 USA',0,40,60,'#CE1126',{font:'X',stroke:false});ctx.restore();
 txt('COMMENT 👇',960,470,60,'#fff',{sw:10,alpha:P(t,ls[0].start+1,.4)});
 if(ls[1]&&t>ls[1].start){const k2=eB(P(t,ls[1].start+.3,.4));ctx.save();ctx.translate(960,960);ctx.scale(k2,k2);rr(-230,-60,460,120,60,'#e8102e');txt('SUBSCRIBE',0,2,60,'#fff',{stroke:false});ctx.restore()}}
function sHook(t,sh){studio(t,sh);const ls=SH[sh];const l4=ls.find(l=>/Seven rounds/.test(l.text));
 if(l4&&t>l4.start&&t<l4.end+.3){const items=['HISTORY','LEAGUES','COURTS','GEAR','FANS','TROPHIES','1-ON-1'],ws=['History','Leagues','Courts','Gear','Fans','Trophies','final'];
  items.forEach((s_,i)=>{const tt=wt(l4,ws[i]);if(t<tt)return;const k=eB(P(t,tt,.25));const x=960+(i-3)*250,y=150;ctx.save();ctx.translate(x,y);ctx.scale(k,k);rr(-115,-36,230,72,20,i===6?'#e8102e':'#ffd54a','#000',4);txt(s_,0,2,30,i===6?'#fff':'#111',{stroke:false});ctx.restore()})}
 popTxt('🇵🇭 VS 🇺🇸',960,150,120,'#fff',ls[0].start,t,{life:3})}
function sTitle(t,sh){const t0=SHS[sh].s;arenaBG(t,{jump:20});ctx.fillStyle='rgba(0,0,0,.45)';ctx.fillRect(0,0,1920,1080);
 const k=eB(P(t,t0+.2,.5));B_('phl',620,760,150*k,t,{mood:'angry',look:'r'});if(k>.1)headband(620,760,150*k);B_('usa',1300,760,150*k,t,{mood:'angry',look:'l'});if(k>.1)capB(1300,760,150*k);bball(960,700,60*k,t*4);
 txt('COUNTRYBALLS',960,170,60,'#fff',{sw:10,scale:eB(P(t,t0,.4))});txt('BASKETBALL BATTLE',960,300,140,'#ffd54a',{sw:20,scale:eB(P(t,t0+.25,.45)),glow:'#ff8a00'});popTxt('🇵🇭 PHILIPPINES vs USA 🇺🇸',960,420,56,'#fff',t0+.9,t)}
// ---------- dispatcher ----------
function bbScene(t,sh,r){if(r==='cold')return sFinal(t,sh);if(r==='hook')return sHook(t,sh);if(r==='title')return sTitle(t,sh);if(r==='outro')return sOutro(t,sh);if(r==='fin')return sFinal(t,sh);if(r==='ver')return sVerdict(t,sh);
 const ph=sh.split('_')[1];if(ph==='intro'||ph==='judge'){studio(t,sh);return}
 if(r==='r1')return sHistory(t,sh);if(r==='r2')return sLeagues(t,sh);if(r==='r3')return sCourts(t,sh);if(r==='r4')return sGear(t,sh);if(r==='r5')return sFans(t,sh);if(r==='r6')return sCups(t,sh);studio(t,sh)}
// ---------- events ----------
EVS.length=0;SHORD.forEach((s,i)=>{if(i&&ROOT[s]!==ROOT[SHORD[i-1]])E('whoosh',SHS[s].s)});
RNDS.forEach(([s])=>E('buzzer',s));PTS.forEach(([s])=>{E('ding',s);E('cheer',s+.1,.6)});E('horn',SHS.title_card.s+.2);
LINES.filter(l=>l.spk==='can'&&/Order/.test(l.text)).forEach(l=>{E('knock',l.start);E('knock',l.start+.35)});
{const c=gagT('r3_mont','car');E('horn',c+.3)}{const d=gagT('fin_play','dunk'),f=gagT('fin_play','fall'),s=gagT('fin_play','score');for(let i=0;i<4;i++)E('bounce',d-1.5+i*.4,.7);E('boom',f+.5,.6);E('swish',s);E('cheer',s+.1);E('whistle',s+.6)}
{const dn=gagT('ver_end','dinner');E('boing',dn)}
{const d=gagT('cold_ring','dunk'),f=gagT('cold_ring','fall'),rw=gagT('cold_ring','rewind');for(let i=0;i<4;i++)E('bounce',d-1.5+i*.4,.7);E('boom',f+.5,.6);E('whoosh',rw+.8);E('whoosh',rw+1.3)}
LINES.filter(l=>l.punch).forEach(l=>E('vboom',l.end+.02));
LINES.filter(l=>l.point).forEach(l=>{[2.1,1.45,.8].forEach(d=>E('tick',l.start-d))});
window.EVENTS=EVS;window.END=TL.end;
window.VSCENE=bbScene;window.VHEAD=['PHILIPPINES vs USA','🏀 BASKETBALL BATTLE'];window.VLABELF=(t,sh,r)=>{const rr_=roundAt(t);if(!rr_)return '';const S=scoreAt(t);return `ROUND ${rr_}: ${TOPIC[rr_]} · 🇵🇭 ${S.p} – ${S.u} 🇺🇸`};
const SPOS={phl:[380,690],usa:[1540,690],can:[960,420]};
function isStudio(sh){const r=ROOT[sh];return r==='hook'||/_(intro|judge)$/.test(sh)||sh==='ver_judge'}
function camTarget(l){if(!l||l.spk==='n'||!SPOS[l.spk])return {x:960,y:540,z:1};const p=SPOS[l.spk];const z=1.3;const hw=960/z,hh=540/z;return {x:cl(p[0],hw,1920-hw),y:cl(p[1]-60,hh,1080-hh),z}}
function camAt(t,sh){if(!isStudio(sh)){const k=P(t,SHS[sh].s,9);return {x:960,y:540,z:1+.05*k}}let prev={x:960,y:540,z:1},cur=prev,t0=SHS[sh].s;for(const l of SH[sh]){if(l.start-.2>t)break;prev=cur;cur=camTarget(l);t0=l.start-.2}const k=eIO(P(t,t0,.45));return {x:lerp(prev.x,cur.x,k),y:lerp(prev.y,cur.y,k),z:lerp(prev.z,cur.z,k)}}
function punchAt(t){for(const l of LINES){if(!l.punch)continue;const s0=l.end-.05;if(t>=s0&&t<s0+1.1)return {l,k:t-s0}}return null}
function punchFx(t,pu,cam){let sx,sy;if(isStudio(pu.l.shot)){const p=SPOS[pu.l.spk]||[960,540];sx=(p[0]-cam.x)*cam.z+960;sy=(p[1]-cam.y)*cam.z+540;sx=cl(sx+(sx<960?260:-260)*cam.z,200,1720);sy=cl(sy+40,260,900)}else{const bx=SPKX[pu.l.shot+':'+pu.l.spk]??960;sx=cl(bx+(bx<960?320:-320),300,1620);sy=720}const k=eB(P(pu.k,0,.25)),a=1-P(pu.k,.8,.3);
 ctx.save();ctx.globalAlpha=a;ctx.translate(sx,sy);ctx.scale(k,k);ctx.font='170px "Noto Color Emoji"';ctx.textAlign='center';ctx.textBaseline='middle';ctx.shadowColor='rgba(0,0,0,.5)';ctx.shadowBlur=30;ctx.fillText(pu.l.punch,0,0);ctx.restore();
 const em=['😂','💀','🔥','😭','🤣'];for(let i=0;i<9;i++){const ph=P(pu.k,i*.04,1);if(ph<=0||ph>=1)continue;ctx.save();ctx.globalAlpha=1-ph;ctx.font=`${50+20*rnd(i)}px "Noto Color Emoji"`;ctx.textAlign='center';ctx.fillText(em[i%5],200+1520*rnd(i*3.7+pu.l.i),1080-ph*500,0);ctx.restore()}}
function quizFx(t){for(const l of LINES){if(!l.point)continue;const a0=l.start-2.25,a1=l.start-.1;if(t<a0||t>a1)continue;const q=P(t,a0,.2)*(1-P(t,a1-.15,.15));ctx.fillStyle=`rgba(5,5,25,${.62*q})`;ctx.fillRect(0,0,1920,1080);
  const k=eB(P(t,a0,.3));ctx.save();ctx.globalAlpha=q;ctx.translate(960,330);ctx.scale(k,k);txt('🤔 WHO GETS THE POINT?',0,0,96,'#ffd54a',{sw:14,glow:'#ff8a00'});ctx.restore();
  ctx.save();ctx.globalAlpha=q;['phl','usa'].forEach((c,i)=>{const x=i?1260:660,s_=1+.08*Math.sin(t*10+i*3);ball(c,x,600,110*s_,{mood:i?'smug':'happy',shadow:false},t)});txt('VS',960,600,90,'#fff',{sw:12});
  const n=3-Math.min(2,Math.floor(P(t,a0,2.05)*3));txt(String(n),960,860,120,'#ff4f4f',{sw:14,scale:1+.3*(1-((t-a0)*3/2.05%1))});txt('Comment your guess! 👇',960,970,40,'#fff',{sw:6});ctx.restore()}}
function rewindFx(t){const rw=gagT('cold_ring','rewind');if(t<rw+.6||t>SHS.hook_face.s+.1)return;const q=P(t,rw+.6,.3);ctx.save();ctx.globalAlpha=.25*q;ctx.fillStyle='#000';ctx.fillRect(0,0,1920,1080);ctx.restore();ctx.save();ctx.globalAlpha=.35*q;ctx.fillStyle='#fff';for(let i=0;i<14;i++){const y=(i*83+t*900)%1080;ctx.fillRect(0,y,1920,3)}ctx.restore();txt('⏪ REWIND',1640,90,64,'#fff',{sw:10,alpha:q*(.6+.4*Math.sin(t*12))})}
render=function(t){ctx.save();const sh=shotAt(t),r=ROOT[sh];ctx.clearRect(0,0,W,H);const l=curLine(t);let shx=0,shy=0;if(l&&l.spk!=='n'&&/[A-Z]{4,}.*[!?]$/.test(l.text)&&t<l.start+.35){shx=Math.sin(t*95)*7;shy=Math.cos(t*80)*5}
 const cam=camAt(t,sh);const pu=punchAt(t);let z=cam.z,cx=cam.x,cy=cam.y;if(pu){const pk=Math.exp(-pu.k*3)*eB(P(pu.k,0,.18));const sp=SPOS[pu.l.spk];if(sp&&isStudio(sh)){cx=lerp(cx,sp[0],.3*pk);cy=lerp(cy,sp[1]-60,.3*pk)}z*=1+.16*pk;if(pu.k<.3){shx+=Math.sin(t*120)*10;shy+=Math.cos(t*97)*8}}
 const hw=960/z,hh=540/z;cx=cl(cx,hw,1920-hw);cy=cl(cy,hh,1080-hh);
 ctx.translate(960+shx,540+shy);ctx.scale(z,z);ctx.translate(-cx,-cy);window.CAMON=1;bbScene(t,sh,r);window.CAMON=0;ctx.restore();
 if(isStudio(sh))scoreboard(t,60,1);else if(r!=='title'&&r!=='outro'&&r!=='cold')scoreboard(t,52,.52,1700);pointFx(t);roundSlam(t);if(pu)punchFx(t,pu,{x:cx,y:cy,z});quizFx(t);if(r==='cold')rewindFx(t);
 window.CAPY=H*.9;captions(t);
 const s0=SHS[sh].s;if(t-s0<.25&&t>.3&&ROOT[sh]!==ROOT[SHORD[Math.max(0,SHORD.indexOf(sh)-1)]]){ctx.fillStyle=`rgba(255,255,255,${.5*(1-(t-s0)/.25)})`;ctx.fillRect(0,0,W,H)}
 const fi=1-P(t,0,.5),fo=P(t,TL.end-2.2,2);if(fi>0||fo>0){ctx.fillStyle=`rgba(0,0,0,${Math.max(fi,fo)})`;ctx.fillRect(0,0,W,H)}};
window.render=render;
