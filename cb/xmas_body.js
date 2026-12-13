// ====================== THE LONGEST CHRISTMAS (Philippines x USA) ======================
// reuses helpers from bday_body.js (room, B_, popTxt, spkBubble, emo, confetti, fireworksW, jeep, vignette ...)
function parol(x,y,s,t,col='#ffd54a',ph=0){ctx.save();ctx.translate(x,y);ctx.rotate(Math.sin(t*1.2+ph)*.05);ctx.scale(s,s);
 ctx.save();ctx.globalCompositeOperation='lighter';const g=ctx.createRadialGradient(0,0,10,0,0,170);g.addColorStop(0,hexA(col,.55));g.addColorStop(1,hexA(col,0));ctx.fillStyle=g;ctx.fillRect(-170,-170,340,340);ctx.restore();
 ctx.strokeStyle='rgba(60,40,20,.8)';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(0,-80);ctx.lineTo(0,-400);ctx.stroke();
 // tails
 ['#e8102e','#ffd54a','#2b6cff'].forEach((c,i)=>{ctx.strokeStyle=c;ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(-20+i*20,40);ctx.quadraticCurveTo(-30+i*20+Math.sin(t*2+i)*14,110,-20+i*20,170);ctx.stroke()});
 const pts=[];for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,r=i%2?32:80;pts.push([Math.cos(a)*r,Math.sin(a)*r])}
 ctx.beginPath();pts.forEach(([a,b],i)=>i?ctx.lineTo(a,b):ctx.moveTo(a,b));ctx.closePath();const g2=ctx.createRadialGradient(0,0,4,0,0,80);g2.addColorStop(0,'#fffbe0');g2.addColorStop(.5,col);g2.addColorStop(1,hexA(col,.85));ctx.fillStyle=g2;ctx.fill();ctx.strokeStyle='#7a3a00';ctx.lineWidth=4;ctx.stroke();
 ctx.fillStyle='#e8102e';ctx.beginPath();ctx.arc(0,0,20,0,7);ctx.fill();ctx.strokeStyle='#fff';ctx.lineWidth=3;ctx.stroke();
 for(let i=0;i<5;i++){const a=-Math.PI/2+i*Math.PI*2/5;const on=(Math.floor(t*4)+i)%2;ctx.fillStyle=on?'#fff':'#7cff6b';ctx.beginPath();ctx.arc(Math.cos(a)*55,Math.sin(a)*55,7,0,7);ctx.fill()}ctx.restore()}
function xtree(x,y,s,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#6b4423';ctx.fillRect(-20,-40,40,40);ctx.fillStyle='#b8322a';ctx.fillRect(-60,-30,120,30);
 [[0,-60,210,150],[0,-170,170,130],[0,-270,125,110]].forEach(([cx,cy,w,h])=>{const g=ctx.createLinearGradient(0,cy-h,0,cy);g.addColorStop(0,'#2e9a4a');g.addColorStop(1,'#16602c');ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(cx-w,cy);ctx.lineTo(cx,cy-h);ctx.lineTo(cx+w,cy);ctx.closePath();ctx.fill()});
 const cols=['#ff4f7b','#ffd54a','#4fc3ff','#7cff6b','#fff'];for(let i=0;i<26;i++){const yy=-60-rnd(i*3)*320,half=(380+yy)*.55*(1-(-yy-60)/420)+30,xx=(rnd(i*7)*2-1)*Math.max(20,half);const on=(Math.floor(t*3)+i)%3;ctx.fillStyle=on?cols[i%5]:'#555';ctx.beginPath();ctx.arc(xx,yy,9,0,7);ctx.fill();if(on){ctx.save();ctx.globalCompositeOperation='lighter';spotX(xx,yy,26,cols[i%5]);ctx.restore()}}
 star(0,-395,42,'#ffd54a');ctx.restore();
 // gifts
 [[-150,0,'#e8102e'],[-60,0,'#2b6cff'],[110,0,'#7cff6b'],[200,0,'#ffd54a']].forEach(([gx,gy,c],i)=>{const w=70+i*8;rr(x+gx*s-w/2,y-w*.8,w,w*.8,6,c,'#000',3);ctx.fillStyle='#fff';ctx.fillRect(x+gx*s-5,y-w*.8,10,w*.8)})}
function spotX(x,y,r,col){const g=ctx.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,hexA(col,.6));g.addColorStop(1,hexA(col,0));ctx.fillStyle=g;ctx.fillRect(x-r,y-r,r*2,r*2)}
function xLights(y,t,sag=40){const cols=['#ff4f7b','#ffd54a','#4fc3ff','#7cff6b','#ff9a3c'];ctx.strokeStyle='#1a3a1a';ctx.lineWidth=4;ctx.beginPath();for(let x=0;x<=1920;x+=20){const yy=y+Math.abs(Math.sin(x/1920*Math.PI*3))*sag;x?ctx.lineTo(x,yy):ctx.moveTo(x,yy)}ctx.stroke();
 for(let i=0;i<40;i++){const x=i*48+20,yy=y+Math.abs(Math.sin(x/1920*Math.PI*3))*sag+12;const on=(Math.floor(t*2.5)+i)%4!==0;ctx.fillStyle=on?cols[i%5]:'#333';ctx.beginPath();ctx.ellipse(x,yy,8,12,0,0,7);ctx.fill();if(on){ctx.save();ctx.globalCompositeOperation='lighter';spotX(x,yy,30,cols[i%5]);ctx.restore()}}}
function xmasDeco(t,o){xLights(30,t);parol(640,380,.75,t,'#ffd54a',0);parol(1290,380,.75,t,'#ff4f7b',1);xtree(1560,820,1.0,t)}
function santaHat(x,y,R,rot=-.2){ctx.save();ctx.translate(x,y-R*.8);ctx.rotate(rot);ctx.fillStyle='#d61f2c';ctx.strokeStyle='#000';ctx.lineWidth=R*.035;ctx.beginPath();ctx.moveTo(-R*.62,R*.05);ctx.quadraticCurveTo(-R*.1,-R*.9,R*.5,-R*.55);ctx.quadraticCurveTo(R*.2,-R*.3,R*.62,R*.05);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle='#fff';ctx.beginPath();ctx.roundRect(-R*.72,-R*.06,R*1.44,R*.22,R*.1);ctx.fill();ctx.stroke();ctx.beginPath();ctx.arc(R*.52,-R*.55,R*.14,0,7);ctx.fill();ctx.stroke();ctx.restore()}
function curlers(x,y,R){ctx.save();['#ff8ab8','#7fd3ff','#ffd54a','#ff8ab8'].forEach((c,i)=>{const a=-2.4+i*.45;ctx.fillStyle=c;ctx.strokeStyle='#000';ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(x+Math.cos(a)*R*.95,y+Math.sin(a)*R*.95,R*.16,R*.11,a,0,7);ctx.fill();ctx.stroke()});emo('🪭',x+R*1.05,y+R*.2,R*.6,-.3);ctx.restore()}
function polka(x,y,R){ctx.save();ctx.beginPath();ctx.arc(x,y,R*.98,0,7);ctx.clip();ctx.fillStyle='rgba(255,255,255,.85)';for(let i=-3;i<=3;i++)for(let j=-3;j<=3;j++){ctx.beginPath();ctx.arc(x+i*R*.32+(j%2)*R*.16,y+j*R*.3,R*.07,0,7);ctx.fill()}ctx.restore()}
function notes(t,x,y,n=4,col='#fff'){ctx.save();for(let i=0;i<n;i++){const ph=((t*.5+i/n)%1);ctx.globalAlpha=1-ph;txt(i%2?'♪':'♫',x+Math.sin(ph*6+i)*60,y-ph*200,50,col,{sw:6});}ctx.restore()}
const SPKX={};window.SPKX=SPKX;
function bub(ls,t,map){ls.forEach(l=>{const p=map[l.spk];if(p)SPKX[l.shot+':'+l.spk]=p[0];if(p)spkBubble(l,t,p[0],p[1],{w:p[2]||680,size:p[3]||42})})}
// ---------- HUD ----------
const DAY={hook:115,title:115,sept:1,oct:45,nov:80,simbang:107,party:112,noche:115,ny:122,jan:124,home:1};
const DAYSHOT={party_vk:111,sept_count:15,oct_hallo:61,nov_bonus:88,nov_carol:95,party_gift:110,party_ninong:113,party_hide:116,ny_jump:122,jan_end:128,home_ita:'FEB'};
const ENER=[];LINES.forEach(l=>{const m=/energy: ([a-z -]+) percent/.exec(l.text);if(m){const w={'one hundred':100,'eighty':80,'sixty':60,'forty':40,'twenty':20,'zero':0}[m[1].trim()];if(w!=null)ENER.push([l.start,w])}});
function energyAt(t){let e=100;for(const[s,v]of ENER)if(t>=s+.5)e=v;if(ROOT[shotAt(t)]==='jan'&&t>(SH.jan_over.find(l=>l.gag==='faint')||{start:1e9}).start)e=0;if(ROOT[shotAt(t)]==='home')e=100;return e}
function xhud(t){const sh=shotAt(t),r=ROOT[sh];if(r==='title'||r==='outro')return;let d=DAYSHOT[sh]??DAY[r];if(d==null)return;
 rr(26,24,410,90,20,'rgba(10,30,15,.82)','#ffd54a',4);txt('🎄 CHRISTMAS DAY',230,52,28,'#ffd54a',{font:'X',stroke:false});txt(d==='FEB'?'FEBRUARY?!':`${d} / 128`,230,92,40,'#fff',{stroke:false});
 if(r==='home')return;const e=energyAt(t);const k=e/100;rr(1490,24,404,90,20,'rgba(10,10,30,.82)','#fff',4);txt('USA CHRISTMAS ENERGY',1692,50,24,'#fff',{font:'X',stroke:false});rr(1512,70,360,28,12,'#333');rr(1512,70,Math.max(14,360*k),28,12,k>.5?'#22c55e':k>.25?'#ffb300':'#ff3b3b');txt(e+'%',1692,85,24,'#fff',{sw:5})}
// ---------- outdoor helpers ----------
function skyG(c1,c2,y1=1080){const g=ctx.createLinearGradient(0,0,0,y1);g.addColorStop(0,c1);g.addColorStop(1,c2);ctx.fillStyle=g;ctx.fillRect(0,0,1920,1080)}
function starsN(n=80){for(let i=0;i<n;i++){ctx.fillStyle=`rgba(255,255,255,${.3+.6*rnd(i)})`;ctx.beginPath();ctx.arc(1920*rnd(i*3.1),600*rnd(i*5.3),2,0,7);ctx.fill()}}
function houses(t,y,col='#2a2048',lit=true){for(let i=0;i<7;i++){const x=i*290-40,w=260,h=280+40*rnd(i);ctx.fillStyle=['#3a2f66','#2f3a6b','#4a2f55'][i%3];ctx.fillRect(x,y-h,w,h);ctx.fillStyle='#1d1638';ctx.beginPath();ctx.moveTo(x-14,y-h);ctx.lineTo(x+w/2,y-h-90);ctx.lineTo(x+w+14,y-h);ctx.fill();
  ctx.fillStyle=lit?'#ffcf6a':'#334';[[40,80],[160,80]].forEach(([a,b])=>ctx.fillRect(x+a,y-h+b,60,70));parol(x+w/2,y-h+40,.55,t,['#ffd54a','#ff4f7b','#4fc3ff','#7cff6b'][i%4],i)}}
function ground(y,c1,c2){const g=ctx.createLinearGradient(0,y,0,1080);g.addColorStop(0,c1);g.addColorStop(1,c2);ctx.fillStyle=g;ctx.fillRect(0,y,1920,1080-y)}
function calendar(x,y,s,mon,day,col='#CE1126'){ctx.save();ctx.translate(x,y);ctx.scale(s,s);rr(-120,-130,240,260,18,'#fff','#333',5);ctx.fillStyle=col;ctx.fillRect(-120,-130,240,70);txt(mon,0,-95,40,'#fff',{stroke:false});txt(String(day),0,25,110,'#222',{stroke:false});ctx.restore()}
function tv(x,y,w,h,fn){rr(x-14,y-14,w+28,h+28,20,'#111');ctx.save();ctx.beginPath();ctx.rect(x,y,w,h);ctx.clip();fn();ctx.restore();ctx.fillStyle='#111';ctx.fillRect(x+w/2-50,y+h+14,100,40)}
function fruit12(x,y,s){const F=['🍇','🍊','🍈','🍎','🍐','🍑','🥥','🍒','🍉','🍋','🫐','🍏'];F.forEach((f,i)=>emo(f,x+((i%6)-2.5)*80*s,y+Math.floor(i/6)*80*s,64*s))}
// ---------- scenes ----------
function sHook(t,sh){const ls=SH[sh];room(t,{tod:'night',xmas:1,banner:'MALIGAYANG PASKO!',table:()=>{emo('🎁',800,650,90);emo('🎁',1000,660,80);emo('🍝',1180,660,80)},clock:[11,30]});
 B_('usa',700,760,130,t,{mood:'sad',look:'u',rot:1.45});
 const hop=Math.abs(Math.sin(t*Math.PI*1.6))*30;B_('phl',1150,690-hop,140,t,{mood:'happy',look:'l'});santaHat(1150,690-hop,140);
 bub(ls,t,{usa:[760,560,700],phl:[1150,520,640]});popTxt('DAY 115 😵',960,140,110,'#ff4f4f',ls[0].start+.3,t,{rot:-.04});
 const l4=ls[3];if(l4)popTxt('128 DAYS OF CHRISTMAS 🎄',960,140,90,'#ffd54a',wt(l4,'hundred'),t);vignette(.45)}
function sTitle(t,sh){const t0=SHS[sh].s;room(t,{tod:'night',xmas:1,banner:'MALIGAYANG PASKO!',table:false});ctx.fillStyle='rgba(10,40,20,.55)';ctx.fillRect(0,0,1920,1080);snow(t,.6);
 const k=eB(P(t,t0+.2,.5));B_('phl',800,720,150*k,t,{mood:'happy',look:'r'});if(k>.1)santaHat(800,720,150*k);B_('usa',1120,740,130*k,t,{mood:'normal',look:'l'});if(k>.1)santaHat(1120,740,130*k,.2);
 txt('COUNTRYBALLS',960,170,60,'#fff',{sw:10,scale:eB(P(t,t0,.4))});txt('THE LONGEST CHRISTMAS',960,300,130,'#ffd54a',{sw:20,scale:eB(P(t,t0+.25,.45)),glow:'#ff4f4f'});popTxt('🇵🇭 128 days vs 🇺🇸 1 day',960,420,52,'#fff',t0+.9,t)}
function snow(t,a=1){ctx.save();ctx.globalAlpha=a;ctx.fillStyle='#fff';for(let i=0;i<90;i++){const ph=(t*.08*(1+rnd(i))+rnd(i*2))%1;ctx.beginPath();ctx.arc(1920*rnd(i*5.1)+Math.sin(t+i)*30,ph*1100-10,2+3*rnd(i),0,7);ctx.fill()}ctx.restore()}
function sSept(t,sh){const ls=SH[sh];
 if(sh==='sept_arrive'){skyG('#4fb8ff','#c9ecff',620);ctx.fillStyle='#fff3b0';ctx.beginPath();ctx.arc(1600,170,80,0,7);ctx.fill();ctx.save();ctx.globalCompositeOperation='lighter';spotX(1600,170,260,'#fff3b0');ctx.restore();
  ctx.fillStyle='#1fb5c9';ctx.fillRect(0,560,1920,140);ground(690,'#f6dca0','#e4bb6c');
  // house with parol
  ctx.fillStyle='#ffe0b0';ctx.fillRect(1180,250,560,440);ctx.fillStyle='#b8322a';ctx.beginPath();ctx.moveTo(1150,250);ctx.lineTo(1460,90);ctx.lineTo(1770,250);ctx.fill();ctx.fillStyle='#8b5a2b';ctx.fillRect(1400,480,130,210);ctx.fillStyle='#7fd3ff';ctx.fillRect(1230,330,120,110);ctx.fillRect(1580,330,120,110);
  const hung=P(t,ls[3].start,1.2);parol(1465,lerp(120,330,eO(hung)),.8,t);ctx.fillStyle='#8b5a2b';ctx.save();ctx.translate(1650,690);ctx.rotate(-.25);for(let k=0;k<6;k++)ctx.fillRect(-60,-k*70,120,10);ctx.fillRect(-60,-420,12,420);ctx.fillRect(48,-420,12,420);ctx.restore();
  B_('phl',1620,380,95,t,{mood:moodOf('phl',t,'happy',sh),look:'l'});santaHat(1620,380,95);
  B_('usa',520,600,150,t,{mood:moodOf('usa',t,'happy',sh),look:'r'});emo('🕶️',520,580,100);emo('🧳',690,670,110);emo('🩴',430,760,60);
  rr(60,150,330,120,18,'#fff','#e8102e',5);txt('SEPT 1',225,185,44,'#e8102e',{stroke:false});txt('34°C ☀️',225,240,44,'#222',{stroke:false});
  const sg=ls.find(l=>l.gag==='song');if(sg&&t>sg.start-1.5){emo('📻',1000,640,100);notes(t,1000,560,5,'#e8102e');popTxt('🎵 A CHRISTMAS SONG... IN SEPTEMBER 🎵',960,90,56,'#ffd54a',sg.start-1.2,t)}
  bub(ls,t,{usa:[520,430,700],phl:[1620,270,560]})}
 else if(sh==='sept_ber'){skyG('#0b3d1f','#1a6b38');snow(t,.15);const M=[['SEPTEM','BER'],['OCTO','BER'],['NOVEM','BER'],['DECEM','BER']];const t0=wt(ls[0],'SeptemBER');
  M.forEach(([a,b],i)=>{const tt=t0+i*.55;if(t<tt)return;const k=eB(P(t,tt,.25));const y=200+i*150;ctx.save();ctx.translate(960,y);ctx.scale(k,k);const w1=tw(a,110),w2=tw(b,110);txt(a,-w2/2,0,110,'#fff',{sw:14});txt(b,w1/2,0,110,'#ff3b3b',{sw:14,glow:'#ff3b3b',scale:1+.06*Math.sin(t*8)});ctx.restore()});
  if(t>ls[1].start)popTxt('= CHRISTMAS 🎄',960,820,100,'#ffd54a',wt(ls[1],'B-E-R'),t);B_('phl',220,880,120,t,{mood:moodOf('phl',t,'happy',sh),look:'r'});santaHat(220,880,120);B_('usa',1700,880,120,t,{mood:moodOf('usa',t,'normal',sh),look:'l'});bub(ls,t,{phl:[300,740,700],usa:[1650,740,600]})}
 else{room(t,{tod:'day',xmas:1,banner:'MALIGAYANG PASKO!',table:false,clock:[8,0]});tv(620,280,680,400,()=>{skyG('#0b3d1f','#167a3a');const d=115;txt('COUNTDOWN',960,350,50,'#ffd54a',{stroke:false});txt(String(d),960,470,170,'#fff',{sw:10,glow:'#ff4f4f'});txt('DAYS TO CHRISTMAS 🎄',960,600,44,'#fff',{stroke:false})});
  B_('phl',360,720,140,t,{mood:moodOf('phl',t,'happy',sh),look:'r'});santaHat(360,720,140);B_('usa',1230,760,130,t,{mood:moodOf('usa',t,'normal',sh),look:'l'});bub(ls,t,{phl:[380,560,640],usa:[1230,600,700]})}
 xhud(t)}
function sOct(t,sh){const ls=SH[sh];
 if(sh==='oct_parol'){skyG('#060b26','#2a2560',700);starsN();houses(t,760);ground(760,'#3a3a48','#1a1a24');
  const lb=ls[3];if(lb&&t>lb.start){const k=eB(P(t,lb.start,.6));ctx.save();ctx.translate(960,330);ctx.scale(k,k);ctx.globalCompositeOperation='lighter';for(let i=0;i<24;i++){ctx.fillStyle=hexA(['#ff4f7b','#ffd54a','#4fc3ff','#7cff6b'][(i+Math.floor(t*6))%4],.5);ctx.beginPath();ctx.moveTo(0,0);ctx.arc(0,0,320,i*Math.PI/12+t*.6,(i+.6)*Math.PI/12+t*.6);ctx.fill()}ctx.restore();parol(960,330,2.4*k,t,'#ffd54a');
   const k2=eB(P(t,lb.start+.6,.4));ctx.save();ctx.translate(960,720);ctx.scale(k2,k2);rr(-470,-60,940,120,24,'rgba(10,10,30,.88)','#ffd54a',5);txt('SAN FERNANDO, PAMPANGA',0,-18,44,'#ffd54a',{stroke:false});txt('Christmas Capital of the Philippines',0,30,32,'#fff',{font:'X',stroke:false});ctx.restore()}
  else{B_('usa',700,880,110,t,{mood:moodOf('usa',t,'happy',sh),look:'u'});B_('phl',1150,880,120,t,{mood:moodOf('phl',t,'happy',sh),look:'l'});santaHat(1150,880,120)}
  bub(ls,t,{usa:[700,740,600],phl:[1150,730,700]})}
 else if(sh==='oct_make'){room(t,{tod:'eve',xmas:1,banner:'MALIGAYANG PASKO!',table:false,clock:[7,0]});parol(760,560,1.1,t,'#ff4f7b');
  const bd=ls.find(l=>l.gag==='bad');if(t>ls[1].start+1.5){ctx.save();ctx.translate(1200,560);ctx.rotate(.2+Math.sin(t*2)*.05);ctx.fillStyle='#d9a15a';ctx.strokeStyle='#5a3a1a';ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(0,-110);ctx.lineTo(110,90);ctx.lineTo(-100,80);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore();emo('🧦',1220,600,90,.4)}
  if(bd)popTxt('MODERN ART? 🎨',1200,320,70,'#ffd54a',wt(ls[ls.length-1],'modern'),t,{rot:.05});
  B_('phl',330,760,130,t,{mood:moodOf('phl',t,'happy',sh),look:'r'});santaHat(330,760,130);B_('usa',1580,780,120,t,{mood:moodOf('usa',t,'happy',sh),look:'l'});bub(ls,t,{phl:[360,600,640],usa:[1560,620,620]})}
 else{room(t,{tod:'night',xmas:1,banner:'MALIGAYANG PASKO!',table:()=>{emo('🎃',800,650,90);emo('🍬',1000,670,60);emo('🎄',1180,650,80)},clock:[7,0]});
  ctx.fillStyle='#111';ctx.beginPath();ctx.moveTo(500,650);ctx.lineTo(320,900);ctx.lineTo(680,900);ctx.fill();ctx.fillStyle='#8b0000';ctx.beginPath();ctx.moveTo(500,660);ctx.lineTo(380,890);ctx.lineTo(620,890);ctx.fill();
  B_('usa',500,700,130,t,{mood:moodOf('usa',t,'happy',sh),look:'r'});ctx.fillStyle='#fff';[[-20],[20]].forEach(([dx])=>{ctx.beginPath();ctx.moveTo(500+dx-8,745);ctx.lineTo(500+dx,775);ctx.lineTo(500+dx+8,745);ctx.fill()});emo('🦇',380,520,60);emo('🦇',640,500,50);
  B_('phl',1150,700,130,t,{mood:moodOf('phl',t,'happy',sh),look:'l'});santaHat(1150,700,130);ctx.fillStyle='#fff';ctx.beginPath();ctx.moveTo(1060,740);ctx.quadraticCurveTo(1150,900,1240,740);ctx.quadraticCurveTo(1150,790,1060,740);ctx.fill();
  popTxt('🎃 HALLOWEEN  vs  CHRISTMAS 🎄',960,130,70,'#fff',SHS[sh].s+.4,t);bub(ls,t,{usa:[520,540,640],phl:[1150,540,700]})}
 xhud(t)}
function sNov(t,sh){const ls=SH[sh];
 if(sh==='nov_traffic'){skyG('#ff9a5c','#ffd28a',600);ctx.fillStyle='#5a5f7a';for(let i=0;i<16;i++){const h=150+250*rnd(i*3);ctx.fillRect(i*125,600-h,110,h)}ground(600,'#4a4f5a','#2a2d35');ctx.fillStyle='#ffd54a';for(let x=0;x<1920;x+=160)ctx.fillRect(x,820,80,10);
  rr(80,120,240,90,10,'#0b6b2f','#fff',4);txt('EDSA',200,165,56,'#fff',{stroke:false});
  for(let r=0;r<3;r++)for(let i=0;i<5;i++){const x=i*420-100+r*140+Math.sin(t*.3+i)*4,y=700+r*120;if(r===1&&i===2)continue;jeep(x,y,t*.1,['BACLARAN','CUBAO','MONUMENTO','QUIAPO'][(i+r)%4])}
  jeep(960,820,t*.1,'CHRISTMAS RUSH');B_('usa',880,690,70,t,{mood:moodOf('usa',t,'normal',sh),look:'r',shadow:false});B_('phl',1050,690,72,t,{mood:moodOf('phl',t,'happy',sh),look:'l',shadow:false});santaHat(1050,690,72);
  const n=Math.min(4,1+Math.floor((t-SHS[sh].s)/2));popTxt(`⏱️ ${n} HOURS`,1600,170,70,'#ff3b3b',SHS[sh].s+.5,t);bub(ls,t,{usa:[880,580,660],phl:[1050,580,640]})}
 else if(sh==='nov_bonus'){skyG('#fff1d6','#ffd9a8');ctx.fillStyle='#e8d4b0';ctx.fillRect(0,780,1920,300);[300,960,1620].forEach((x,i)=>xtree(x,780,.9+.2*(i===1),t));
  rr(560,60,800,110,20,'#e8102e','#fff',6);txt('MEGA CHRISTMAS SALE 50%',960,116,58,'#fff',{stroke:false});popTxt('💰 13TH MONTH PAY!',960,240,70,'#ffd54a',ls[0].start+.5,t);
  for(let i=0;i<70;i++){const x=1920*rnd(i*2.7),y=820+230*rnd(i*4.1);ball('phl',x+Math.sin(t*2+i)*8,y,30+10*rnd(i),{mood:'happy',shadow:false},t)}
  B_('usa',620,700,120,t,{mood:moodOf('usa',t,'normal',sh),look:'r'});B_('phl',1300,700,120,t,{mood:moodOf('phl',t,'happy',sh),look:'l'});santaHat(1300,700,120);bub(ls,t,{usa:[620,560,680],phl:[1300,560,660]})}
 else{skyG('#060b26','#1d2459',800);starsN();ctx.fillStyle='#3a2f66';ctx.fillRect(900,150,1020,700);ctx.fillStyle='#ffcf6a';ctx.fillRect(1000,250,180,160);parol(1450,230,.7,t);ground(840,'#2a2a3a','#121218');
  ctx.fillStyle='#ffe9b0';ctx.fillRect(1300,420,240,420);ctx.save();ctx.globalCompositeOperation='lighter';spotX(1420,700,400,'#ffcf6a');ctx.restore();
  B_('usa',1420,700,120,t,{mood:moodOf('usa',t,'happy',sh),look:'l'});
  [[420,780],[620,800],[820,780]].forEach(([x,y],i)=>{const h=Math.abs(Math.sin(t*6+i))*14;B_('kid',x,y-h,70,t,{mood:'happy',look:'r'});santaHat(x,y-h,70,.1)});emo('🥁',520,880,70);emo('🥫',720,880,60);
  const dol=ls.find(l=>/dollar/.test(l.text));if(dol&&t>wt(dol,'dollar'))emo('💵',lerp(1300,700,P(t,wt(dol,'dollar'),.8)),700,70);
  const lc=ls.find(l=>/fourteenth/.test(l.text));if(lc)popTxt('CAROLERS TODAY: 14',960,140,80,'#ffd54a',lc.start,t);
  const nx=ls.find(l=>/next night/.test(l.text));if(nx&&t>nx.start&&!(lc&&t>lc.start)){const n=1+Math.floor((t-nx.start)/1.2);popTxt(`NIGHT ${Math.min(n,4)}... 🎶`,960,140,70,'#fff',nx.start,t)}
  bub(ls,t,{kid:[620,640,760],usa:[1420,560,640]})}
 xhud(t)}
function church(t){ctx.fillStyle='#e8dcc4';ctx.fillRect(660,300,600,520);ctx.beginPath();ctx.moveTo(620,300);ctx.lineTo(960,120);ctx.lineTo(1300,300);ctx.fillStyle='#c4b49a';ctx.fill();ctx.fillStyle='#d8ccb4';ctx.fillRect(1240,140,160,680);ctx.fillStyle='#8a7a60';ctx.beginPath();ctx.moveTo(1225,140);ctx.lineTo(1320,40);ctx.lineTo(1415,140);ctx.fill();ctx.fillStyle='#555';ctx.fillRect(1310,20,20,40);ctx.fillRect(1296,30,48,10);
 ctx.fillStyle='#ffcf6a';ctx.beginPath();ctx.moveTo(880,820);ctx.lineTo(880,600);ctx.arc(960,600,80,Math.PI,0);ctx.lineTo(1040,820);ctx.fill();[[740,420],[1120,420]].forEach(([x,y])=>{ctx.beginPath();ctx.moveTo(x,y+120);ctx.lineTo(x,y);ctx.arc(x+40,y,40,Math.PI,0);ctx.lineTo(x+80,y+120);ctx.fill()});
 ctx.save();ctx.globalCompositeOperation='lighter';spotX(960,700,380,'#ffcf6a');ctx.restore();parol(960,260,.5,t);ctx.fillStyle='#ffcf6a';ctx.beginPath();ctx.arc(1320,220,36,0,7);ctx.fill()}
function sSimbang(t,sh){const ls=SH[sh];
 if(sh==='simbang_church'){skyG('#0a1240','#3b4a8a',800);starsN(60);church(t);ground(820,'#2a2a3a','#141420');clockFace(200,200,70,4,0);
  const sl=ls.find(l=>/SLEEP/.test(l.text));B_('usa',500,780,110,t,{mood:sl&&t>sl.start?'closed':moodOf('usa',t,'sad',sh),look:'r'});if(sl&&t>sl.start){for(let i=0;i<3;i++){const ph=(t*.6+i/3)%1;txt('Z',540+ph*80,640-ph*120,30+ph*30,'#fff',{alpha:1-ph,sw:5})}}
  B_('phl',1500,780,120,t,{mood:moodOf('phl',t,'happy',sh),look:'l'});santaHat(1500,780,120);
  const m=ls.find(l=>/nine days/.test(l.text));if(m){popTxt('9 DAYS · 9 MASSES · 4 AM ⛪',960,120,64,'#ffd54a',wt(m,'Nine'),t)}const w=ls.find(l=>/wish/.test(l.text));if(w)popTxt('✨ ALL 9 = 1 WISH ✨',960,1000,60,'#fff',wt(w,'wish'),t);
  bub(ls,t,{usa:[520,640,660],phl:[1480,630,720]})}
 else{skyG('#ff9a6b','#ffd9a8',800);church(t);ctx.fillStyle='rgba(255,200,150,.35)';ctx.fillRect(0,0,1920,1080);ground(820,'#6b4a2a','#3a2414');
  rr(300,640,700,40,10,'#8b5a2b');ctx.fillStyle='#5a3a1a';ctx.fillRect(320,680,24,200);ctx.fillRect(956,680,24,200);
  // bibingka
  ctx.fillStyle='#7a4a26';ctx.beginPath();ctx.ellipse(500,620,110,36,0,0,7);ctx.fill();ctx.fillStyle='#3fae49';ctx.beginPath();ctx.ellipse(500,600,100,30,0,0,7);ctx.fill();ctx.fillStyle='#f0c060';ctx.beginPath();ctx.ellipse(500,590,85,26,0,0,7);ctx.fill();ctx.fillStyle='#fff';ctx.beginPath();ctx.ellipse(500,585,30,10,0,0,7);ctx.fill();ctx.fillStyle='#ff9a3c';ctx.beginPath();ctx.ellipse(500,585,14,6,0,0,7);ctx.fill();
  for(let i=0;i<5;i++){ctx.fillStyle='#7b3fa0';ctx.beginPath();ctx.roundRect(720+i*0,600-i*14,200,22,10);ctx.fill();ctx.fillStyle='#fff';ctx.fillRect(740,603-i*14,160,5)}
  ctx.strokeStyle='rgba(255,255,255,.6)';ctx.lineWidth=5;for(let i=0;i<4;i++){ctx.beginPath();ctx.moveTo(460+i*30,560);ctx.quadraticCurveTo(445+i*30,520,460+i*30,480);ctx.stroke()}
  txt('BIBINGKA',500,700,30,'#fff',{sw:5});txt('PUTO BUMBONG',820,700,30,'#fff',{sw:5});
  B_('phl',1250,700,120,t,{mood:moodOf('phl',t,'happy',sh),look:'l'});santaHat(1250,700,120);B_('usa',1600,720,120,t,{mood:moodOf('usa',t,'happy',sh),look:'l'});bub(ls,t,{phl:[1200,560,760],usa:[1600,580,640]})}
 xhud(t)}
function sParty(t,sh){const ls=SH[sh];
 if(sh==='party_tita'){room(t,{tod:'night',xmas:1,banner:'MALIGAYANG PASKO!',clock:[8,0],table:()=>{emo('🍗',800,650,80);emo('🍰',1000,650,80);emo('🥤',1180,650,70)}});
  B_('tit',1100,690,150,t,{mood:moodOf('tit',t,'happy',sh),look:'l'});curlers(1100,690,150);B_('usa',520,720,130,t,{mood:moodOf('usa',t,'normal',sh),look:'r'});
  const q=[['YOU GOT FAT! 😱','fat'],['WHEN ARE YOU GETTING MARRIED? 💍','married'],['WHERE IS YOUR GIRLFRIEND? 👀','girlfriend'],['HOW MUCH IS YOUR SALARY? 💸','salary']];
  q.forEach(([s,w],i)=>{const l=ls.find(z=>z.spk==='tit'&&new RegExp(w).test(z.text));if(!l)return;const tt=wt(l,w==='fat'?'fat':w);if(t<tt)return;const k=eB(P(t,tt,.25));ctx.save();ctx.translate(1500,180+i*100);ctx.scale(k,k);ctx.rotate((i%2?1:-1)*.03);const sz=40,ww=tw(s,sz)+50;rr(-ww/2,-34,ww,68,20,'#fff','#e8102e',5);txt(s,0,2,sz,'#e8102e',{stroke:false});ctx.restore()});
  if(t>ls[2].start)emo('💦',600,560,60);bub(ls,t,{usa:[520,560,640],phl:[520,560,640],tit:[1050,520,700]})}
 else if(sh==='party_gift'){skyG('#dfe8f2','#b8c8d8');ctx.fillStyle='#8a9aa8';ctx.fillRect(0,800,1920,280);xLights(40,t);rr(120,140,700,520,20,'#fff','#333',6);txt('GIFT EXCHANGE 🎁',470,200,48,'#CE1126',{stroke:false});
  [['WEEK 1: SOMETHING SOFT 🧸','soft'],['WEEK 2: SOMETHING RED 🧦','red'],['WEEK 3: SOMETHING SWEET 🍫','sweet'],['WEEK 4: SOMETHING ROUND ⚽',''],['WEEK 5: ??? 😵','']].forEach(([s,w],i)=>{const tt=w?wt(ls[1],w):wt(ls[1],'sweet')+.6+i*.3;if(t<tt)return;txt(s,160,280+i*80,34,'#222',{align:'left',font:'X',stroke:false})});
  const fc=ls.find(l=>/fruit cake/.test(l.text));if(fc&&t>wt(fc,'fruit')){const n=Math.min(4,1+Math.floor((t-wt(fc,'fruit'))/.4));for(let i=0;i<n;i++)emo('🍞',1400+i*90,900-i*30,90);popTxt('FRUIT CAKES: 4',1500,700,60,'#ffd54a',wt(fc,'fourth'),t)}
  B_('phl',1150,640,110,t,{mood:moodOf('phl',t,'happy',sh),look:'l'});santaHat(1150,640,110);B_('usa',1600,640,120,t,{mood:moodOf('usa',t,'normal',sh),look:'l'});bub(ls,t,{phl:[1150,500,700],usa:[1550,500,700]})}
 else if(sh==='party_ninong'){room(t,{tod:'day',xmas:1,banner:'MALIGAYANG PASKO!',clock:[10,0],table:false});
  const many=ls.find(l=>/Forty-seven/.test(l.text));const nShow=many&&t>many.start-1.2?47:t>ls[2].start-.3?1:0;
  for(let i=0;i<nShow;i++){const row=Math.floor(i/12),col=i%12;const x=200+col*125+(row%2)*60,y=980-row*60;const k=eB(P(t,(many?many.start-1.2:ls[2].start)+i*.04,.25));if(k<=0)continue;B_('kid',x,y,48*k,t,{mood:'happy',look:'r',shadow:false})}
  if(nShow===1)B_('kid',900,860,60,t,{mood:'happy',look:'r'});
  if(many)popTxt('INAANAK (GODCHILDREN): 47',960,140,72,'#ffd54a',many.start-.8,t);
  B_('usa',1500,600,140,t,{mood:moodOf('usa',t,'happy',sh),look:'l'});B_('phl',300,560,110,t,{mood:moodOf('phl',t,'happy',sh),look:'r'});santaHat(300,560,110);
  const w=ls.find(l=>/wallet/.test(l.text));if(w&&t>w.start){emo('👛',1650,760,90);for(let i=0;i<5;i++){const ph=(t*.8+i/5)%1;emo('💸',1650+ph*-300+i*20,760-ph*300,50,0,1-ph)}}
  bub(ls,t,{usa:[1500,440,680],phl:[340,420,680],kid:[900,780,600]})}
 else if(sh==='party_vk'){room(t,{tod:'night',xmas:1,banner:'MALIGAYANG PASKO!',clock:[10,0],table:false});
  const s62=ls.find(l=>l.gag==='score62'),s100=ls.find(l=>l.gag==='score100');const sc=s100&&t>s100.start?100:s62&&t>s62.start?62:null;const sing=ls.find(l=>l.gag==='sing'),sing2=ls.find(l=>l.gag==='sing2');
  videoke(960,760,1.25,t,{score:sc,lyric:'♪ JINGLE BELLS ♪'});if(sc===100){ctx.save();ctx.globalCompositeOperation='lighter';spotX(960,500,500,'#ffd54a');ctx.restore();confetti(t,1)}
  const singer=sing2&&t>sing2.start?'phl':'usa';
  B_('usa',380,720,120,t,{mood:moodOf('usa',t,'happy',sh),look:'r'});santaHat(380,720,120);emo('🎤',480,740,60,.4);
  B_('phl',1560,720,120,t,{mood:moodOf('phl',t,'happy',sh),look:'l'});santaHat(1560,720,120);if(singer==='phl')emo('🎤',1460,740,60,-.4);
  B_('tit',1760,840,90,t,{mood:moodOf('tit',t,'happy',sh),look:'l'});curlers(1760,840,90);
  if(sing&&t>sing.start&&t<(s62?s62.start:1e9))notes(t,380,560,4,'#ffd54a');if(sing2&&t>sing2.start&&t<(s100?s100.start:1e9))notes(t,1560,560,5,'#ffd54a');
  if(sc===62)popTxt('62 😬',960,180,120,'#ff3b3b',s62.start,t);if(sc===100)popTxt('💯 PERFECT!',960,180,120,'#ffd54a',s100.start,t);
  bub(ls,t,{usa:[420,560,640],phl:[1540,560,640],tit:[1680,720,560]})}
 else{room(t,{tod:'day',xmas:1,banner:'MALIGAYANG PASKO!',clock:[9,0],table:false});
  ctx.fillStyle='#6b4423';ctx.fillRect(1250,300,420,520);ctx.strokeStyle='#3a2410';ctx.lineWidth=6;ctx.strokeRect(1250,300,420,520);ctx.fillStyle='#000';ctx.fillRect(1456,310,8,500);
  ctx.save();ctx.beginPath();ctx.rect(1450,310,20,500);ctx.clip();ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(1460,520,9,0,7);ctx.fill();ctx.beginPath();ctx.arc(1460,555,9,0,7);ctx.fill();ctx.restore();
  emo('👀',1460,460,46);[[500,800],[680,820],[860,800],[1040,820]].forEach(([x,y],i)=>{B_('kid',x,y,60,t,{mood:'happy',look:'r'});});
  const sh2=Math.sin(t*30)*(talk('usa',t)>0.05?4:0);ctx.save();ctx.translate(sh2,0);ctx.restore();
  bub(ls,t,{usa:[1460,330,660],kid:[760,660,640]})}
 xhud(t)}
function dinner(t){// noche buena table
 rr(360,600,1200,60,16,'#fff','#ccc',3);ctx.fillStyle='#e9e9ef';ctx.fillRect(380,660,1160,180);ctx.fillStyle='#CE1126';ctx.fillRect(380,820,1160,20);
 ctx.fillStyle='#e88ba0';ctx.beginPath();ctx.ellipse(560,580,110,70,-.2,0,7);ctx.fill();ctx.strokeStyle='#8a3a4a';ctx.lineWidth=4;ctx.stroke();ctx.fillStyle='#f6c3cf';ctx.beginPath();ctx.ellipse(540,560,60,30,-.2,0,7);ctx.fill();txt('HAM',560,670,26,'#fff',{sw:5});
 ctx.fillStyle='#d61f2c';ctx.beginPath();ctx.arc(760,560,62,0,7);ctx.fill();ctx.strokeStyle='#7a0a10';ctx.stroke();ctx.fillStyle='#ffd54a';ctx.beginPath();ctx.moveTo(760,560);ctx.arc(760,560,60,-.3,.5);ctx.fill();txt('QUESO DE BOLA',760,670,20,'#fff',{sw:4});
 lechonP(1020,560,.7,0);
 ctx.fillStyle='#fff';ctx.beginPath();ctx.ellipse(1300,600,110,32,0,0,7);ctx.fill();ctx.fillStyle='#e8622a';ctx.beginPath();ctx.ellipse(1300,585,90,30,0,Math.PI,0);ctx.fill();ctx.strokeStyle='#ffb070';ctx.lineWidth=3;for(let i=0;i<8;i++){ctx.beginPath();ctx.arc(1240+i*16,590,18,Math.PI*1.1,Math.PI*1.9);ctx.stroke()}ctx.fillStyle='#c4142c';[[1260,570],[1300,560],[1340,572]].forEach(([a,b])=>{ctx.beginPath();ctx.arc(a,b,10,0,7);ctx.fill()});txt('SPAGHETTI',1300,670,24,'#fff',{sw:5});
 emo('🍌',1450,600,50);emo('🥗',1480,560,60)}
function sNoche(t,sh){const ls=SH[sh];room(t,{tod:'night',xmas:1,banner:'NOCHE BUENA!',clock:[12,0],table:false});dinner(t);
 const yum=ls[ls.length-1];B_('phl',220,720,120,t,{mood:moodOf('phl',t,'happy',sh),look:'r'});santaHat(220,720,120);
 B_('usa',1720,720,120,t,{mood:t>yum.start?'happy':moodOf('usa',t,'normal',sh),look:'l'});santaHat(1720,720,120,.2);
 if(t>yum.start){for(let i=0;i<6;i++){const a=i/6*Math.PI*2+t;star(1720+Math.cos(a)*170,720+Math.sin(a)*170,14,'#ffd54a')}popTxt('🍝 + 🌭 + 🍌 = ❤️',960,420,90,'#ffd54a',yum.start+.3,t)}
 popTxt('12:00 AM · DEC 24',960,140,64,'#fff',ls[0].start,t);bub(ls,t,{phl:[300,560,680],usa:[1650,560,680]});xhud(t)}
function sNY(t,sh){const ls=SH[sh];
 if(sh==='ny_fruits'){room(t,{tod:'night',xmas:1,banner:'HAPPY NEW YEAR!',clock:[11,0],table:false});rr(360,600,1200,60,16,'#fff','#ccc',3);ctx.fillStyle='#e9e9ef';ctx.fillRect(380,660,1160,180);
  const tf=wt(ls[1],'Twelve');if(t>tf){fruit12(960,560,1);popTxt('12 ROUND FRUITS = 12 LUCKY MONTHS',960,140,62,'#ffd54a',tf,t)}
  const pd=wt(ls[1],'polka');B_('phl',230,720,120,t,{mood:moodOf('phl',t,'happy',sh),look:'r'});if(t>pd)polka(230,720,120);B_('usa',1720,720,120,t,{mood:moodOf('usa',t,'happy',sh),look:'l'});
  const no=ls.find(l=>l.text==='No.');if(no)popTxt('❌ STRIPES',1720,520,60,'#ff3b3b',no.start,t);bub(ls,t,{phl:[300,560,760],usa:[1650,560,700]})}
 else{skyG('#060b26','#2a2560');starsN();const l0=ls[0];const cd=['10','9','8','7','6','5','4','3','2','1'];const hn=ls.find(l=>/Happy New Year/.test(l.text));
  const mid=hn?hn.start:1e9;if(t<mid){const k=Math.floor(P(t,l0.start,mid-l0.start)*10);txt(cd[Math.min(9,k)],960,300,260,'#fff',{sw:20,glow:'#ffd54a'})}
  else{fireworksW(t,0,0,1920,700);fireworksW(t+1.1,0,0,1920,700);txt('HAPPY NEW YEAR! 🎆',960,260,120,'#ffd54a',{sw:16,scale:eB(P(t,mid,.4))})}
  ground(860,'#2a2a3a','#121218');const jump=t>mid?Math.abs(Math.sin((t-mid)*Math.PI*1.6))*160:0;
  B_('phl',700,760-jump,120,t,{mood:moodOf('phl',t,'happy',sh),look:'r'});polka(700,760-jump,120);B_('usa',1220,760-Math.abs(Math.sin((t-mid)*Math.PI*1.6+.6))*(t>mid?160:0),120,t,{mood:moodOf('usa',t,'happy',sh),look:'l'});
  if(t>mid){emo('📯',520,640,80,-.5);emo('🥘',1420,640,70);popTxt('JUMP = TALLER? 📏',960,980,60,'#fff',mid+1.5,t)}
  bub(ls,t,{phl:[700,560,700],usa:[1220,560,700]})}
 xhud(t)}
function sJan(t,sh){const ls=SH[sh];
 if(sh==='jan_over'){room(t,{tod:'day',xmas:1,banner:'MALIGAYANG PASKO!',clock:[9,0],table:false});calendar(960,300,1,'JANUARY',2);
  const tk=ls.find(l=>/Three Kings/.test(l.text));if(tk&&t>wt(tk,'Three')){const k=eB(P(t,wt(tk,'Three'),.3));ctx.save();ctx.translate(960,560);ctx.scale(k,k);rr(-330,-60,660,120,20,'#3a1a6b','#ffd54a',5);txt('👑👑👑 THREE KINGS · JAN 6',0,4,44,'#ffd54a',{stroke:false});ctx.restore()}
  const f=ls.find(l=>l.gag==='faint');const rot=f&&t>f.start?eO(P(t,f.start,.5))*1.5:0;B_('usa',1450,720,130,t,{mood:f&&t>f.start?'closed':moodOf('usa',t,'happy',sh),look:'l',rot});
  B_('phl',420,720,130,t,{mood:moodOf('phl',t,'happy',sh),look:'r'});santaHat(420,720,130);if(f)popTxt('💫 USA HAS FAINTED',1450,450,56,'#fff',f.start+.2,t);bub(ls,t,{usa:[1450,560,680],phl:[440,560,700]})}
 else{skyG('#9ad9ff','#e6f6ff',700);ground(700,'#b9c2cc','#8a939c');emo('✈️',1500+Math.sin(t)*10,220,180,-.2);
  const items=['🏮 Parols','🎶 Carols in September','⛪ 9 dawn masses','👵 Tita questions','🧒 47 godchildren','🍝 Sweet spaghetti','🎆 New Year jump'];const l0=ls[0];
  rr(80,120,720,640,24,'rgba(255,255,255,.92)','#CE1126',6);txt('128 DAYS SURVIVED ✅',440,180,44,'#CE1126',{stroke:false});items.forEach((s,i)=>{const tt=l0.start+.5+i*.9;if(t<tt)return;txt(s,140,260+i*70,36,'#222',{align:'left',font:'X',stroke:false})});
  B_('usa',1150,760,130,t,{mood:moodOf('usa',t,'sad',sh),look:'r'});emo('🧳',1310,840,100);B_('phl',1600,760,130,t,{mood:moodOf('phl',t,'happy',sh),look:'l'});santaHat(1600,760,130);bub(ls,t,{usa:[1150,600,680],phl:[1600,600,640]})}
 xhud(t)}
function usHome(t,o={}){skyG('#2a3f6b','#3b5a8a',820);ctx.fillStyle='rgba(255,255,255,.06)';for(let x=0;x<1920;x+=80)ctx.fillRect(x,0,30,820);ground(820,'#9a6a40','#6b4423');
 ctx.fillStyle='#6b4423';ctx.fillRect(140,180,420,320);ctx.fillStyle=o.snow?'#cfe0ff':'#9ad9ff';ctx.fillRect(160,200,380,280);if(o.snow){ctx.save();ctx.beginPath();ctx.rect(160,200,380,280);ctx.clip();snow(t,1);ctx.restore()}parol(350,330,.6,t);
 rr(620,120,680,110,20,'#B22234','#fff',5);txt('MERRY CHRISTMAS 🇺🇸🇵🇭',960,176,54,'#fff',{stroke:false});xtree(1560,820,1,t);rr(700,640,520,40,10,'#8b5a2b');ctx.fillStyle='#5a3a1a';ctx.fillRect(720,680,20,150);ctx.fillRect(1180,680,20,150);emo('🍌',820,600,60);txt('BANANA KETCHUP',960,610,24,'#e8102e',{sw:4,sc:'#fff'})}
function sHome(t,sh){const ls=SH[sh];
 if(sh==='home_sept'){usHome(t);calendar(1120,380,.8,'SEPTEMBER',1,'#3C3B6E');const sg=ls.find(l=>l.gag==='song');if(sg&&t>sg.start+.8){emo('📻',1000,560,90);notes(t,1000,480,5,'#ffd54a');popTxt('DAY 1 OF 128 🎄',960,300,90,'#ffd54a',sg.start+1,t)}
  B_('usa',600,720,140,t,{mood:moodOf('usa',t,'happy',sh),look:'r'});santaHat(600,720,140);bub(ls,t,{usa:[600,560,700]})}
 else{usHome(t,{snow:1});calendar(1120,380,.8,'FEBRUARY',14,'#3C3B6E');B_('usa',600,720,140,t,{mood:moodOf('usa',t,'normal',sh),look:'r'});santaHat(600,720,140);
  const ix=lerp(2100,1350,eO(P(t,SHS[sh].s+.4,.8)));B_('ita',ix,740,120,t,{mood:moodOf('ita',t,'happy',sh),look:'l'});santaHat(ix,740,120,.2);emo('🎁',ix-120,800,70);
  const l2=ls.find(l=>/February/.test(l.text));if(l2)popTxt('🇮🇹 ARRIVED: 52 DAYS LATE',960,140,64,'#ffd54a',l2.end,t);bub(ls,t,{usa:[600,560,640],ita:[1350,560,700]})}
 xhud(t)}
function sOutro(t,sh){const ls=SH[sh];room(t,{tod:'night',xmas:1,banner:'MALIGAYANG PASKO!',table:false});snow(t,.4);ctx.fillStyle='rgba(10,30,15,.55)';ctx.fillRect(0,0,1920,1080);
 B_('phl',760,780,150,t,{mood:'happy',look:'r'});santaHat(760,780,150);B_('usa',1080,800,130,t,{mood:'happy',look:'l'});santaHat(1080,800,130,.2);
 const k=eB(P(t,ls[0].start,.4));ctx.save();ctx.translate(960,260);ctx.scale(k,k);rr(-720,-170,1440,340,30,'#fff','#ffd54a',8);txt('WHEN DO YOU PUT UP YOUR TREE? 🎄',0,-90,62,'#CE1126',{stroke:false});txt('🇵🇭 SEPTEMBER 1st',0,0,52,'#0038A8',{font:'X',stroke:false});txt('🇺🇸 After Thanksgiving',0,80,52,'#B22234',{font:'X',stroke:false});ctx.restore();
 if(ls[1]&&t>ls[1].start){const k2=eB(P(t,ls[1].start+.3,.4));ctx.save();ctx.translate(1500,820);ctx.scale(k2,k2);rr(-230,-60,460,120,60,'#e8102e');txt('SUBSCRIBE',0,2,60,'#fff',{stroke:false});ctx.restore()}}
// ---------- events ----------
EVS.length=0;
SHORD.forEach((s,i)=>{if(i&&ROOT[s]!==ROOT[SHORD[i-1]])E('whoosh',SHS[s].s)});E('jingle',SHS.title_card.s+.1);
{const sg=SH.sept_arrive.find(l=>l.gag==='song');E('jingle',sg.start-1.4)}
{const l=SH.sept_ber[0];for(let i=0;i<4;i++)E('pop',wt(l,'SeptemBER')+i*.55)}
E('knock',SHS.nov_carol.s+1.0);E('knock',SHS.nov_carol.s+1.4);E('bell',SHS.simbang_church.s+.6);E('bell',SHS.simbang_church.s+2.2);
SH.party_tita.filter(l=>l.spk==='tit').forEach(l=>E('boing',l.start));{const m=SH.party_ninong.find(l=>/Forty-seven/.test(l.text));for(let i=0;i<12;i++)E('pop',m.start-1.2+i*.16,.6)}
E('cheer',SH.ny_jump.find(l=>/Happy New Year/.test(l.text)).start);E('horn',SH.ny_jump.find(l=>/Happy New Year/.test(l.text)).start+.4);E('boom',SH.ny_jump.find(l=>/Happy New Year/.test(l.text)).start+.8);
E('boing',SH.jan_over.find(l=>l.gag==='faint').start);E('doorbell',SHS.home_ita.s+.2);E('jingle',SHS.home_sept.s+.4);
window.EVENTS=EVS;window.END=TL.end;
window.VHEAD=['128 DAYS OF','CHRISTMAS 🎄'];
window.VSCENE=(t,sh,r)=>({hook:sHook,title:sTitle,sept:sSept,oct:sOct,nov:sNov,simbang:sSimbang,party:sParty,noche:sNoche,ny:sNY,jan:sJan,home:sHome,outro:sOutro})[r](t,sh);
window.VLABELF=(t,sh,r)=>{if(r==='title'||r==='outro')return '';const d=DAYSHOT[sh]??DAY[r];if(d==null)return '';if(d==='FEB')return '🇮🇹 FEBRUARY?!';if(r==='home')return '🇺🇸 BACK IN AMERICA · DAY 1';return `🎄 DAY ${d}/128 · USA ENERGY ${energyAt(t)}%`};
render=function(t){ctx.save();const sh=shotAt(t),r=ROOT[sh];ctx.clearRect(0,0,W,H);const l=curLine(t);let shx=0,shy=0;if(l&&l.spk!=='n'&&/[A-Z]{4,}.*[!?]$/.test(l.text)&&t<l.start+.35){shx=Math.sin(t*95)*7;shy=Math.cos(t*80)*5}ctx.translate(shx,shy);
 ({hook:sHook,title:sTitle,sept:sSept,oct:sOct,nov:sNov,simbang:sSimbang,party:sParty,noche:sNoche,ny:sNY,jan:sJan,home:sHome,outro:sOutro})[r](t,sh);
 ctx.restore();window.CAPY=H*.9;captions(t);
 const s0=SHS[sh].s;if(t-s0<.25&&t>.3&&ROOT[sh]!==ROOT[SHORD[Math.max(0,SHORD.indexOf(sh)-1)]]){ctx.fillStyle=`rgba(255,255,255,${.5*(1-(t-s0)/.25)})`;ctx.fillRect(0,0,W,H)}
 const fi=1-P(t,0,.8),fo=P(t,TL.end-2.2,2);if(fi>0||fo>0){ctx.fillStyle=`rgba(0,0,0,${Math.max(fi,fo)})`;ctx.fillRect(0,0,W,H)}};
window.render=render;
