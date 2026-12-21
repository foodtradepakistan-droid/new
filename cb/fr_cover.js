// 9:16 covers: ?s=CA (Banned) | CB (Balut)
function worldFit(cx,fn){const s=H/1080;ctx.save();ctx.translate(W/2-cx*s,0);ctx.scale(s,s);fn();ctx.restore()}
function stamp(s,x,y,size,rot,col='#ff1f2f'){ctx.save();ctx.translate(x,y);ctx.rotate(rot);ctx.font=`${size}px B`;const w=ctx.measureText(s).width+size*.9,h=size*1.45;ctx.shadowColor='rgba(0,0,0,.5)';ctx.shadowBlur=20;ctx.strokeStyle=col;ctx.lineWidth=size*.13;ctx.strokeRect(-w/2,-h/2,w,h);ctx.shadowBlur=0;ctx.fillStyle=hexA(col,.15);ctx.fillRect(-w/2,-h/2,w,h);txt(s,0,4,size,col,{stroke:false});ctx.restore()}
function sparkle2(x,y,r){ctx.save();ctx.translate(x,y);ctx.globalCompositeOperation='lighter';ctx.fillStyle='#fff';ctx.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4,q=i%2?r*.18:r;ctx.lineTo(Math.cos(a)*q,Math.sin(a)*q)}ctx.fill();spotX(0,0,r*1.6,'#fff6c0');ctx.restore()}
function coverA(){worldFit(1180,()=>{skyHQ('day',3);eiffelHQ(1420,700,.55,'day',3);haussHQ(860,780,660,640,3,{awning:'BOULANGERIE',col:'#f3e7cf'});cobbles(780);
  ctx.fillStyle='#4a2a14';ctx.fillRect(1090,560,200,220);const g=ctx.createRadialGradient(1190,690,10,1190,690,180);g.addColorStop(0,'#fff2c8');g.addColorStop(1,'#e09a3a');ctx.fillStyle=g;ctx.fillRect(1106,576,168,204);ctx.save();ctx.globalCompositeOperation='lighter';spotX(1190,680,260,'#ffcf6a');ctx.restore()});
 ctx.save();ctx.globalCompositeOperation='lighter';spotX(860,330,500,'#fff3c4');ctx.restore();
 // characters (screen coords)
 GB('fra',640,1200,170,3,{mood:'angry',look:'l',talk:.6});
 ctx.save();ctx.translate(330,1020);ctx.rotate(-.5);GB('usa',0,0,190,3,{mood:'angry',look:'r',shadow:false,talk:.9});ctx.restore();for(let i=0;i<5;i++){ctx.strokeStyle='rgba(255,255,255,.8)';ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(560+i*30,880+i*40);ctx.lineTo(680+i*30,860+i*40);ctx.stroke()}emo('🥐',150,800,120,-.6);emo('💨',560,1120,110);
 GB('phl',820,1500,150,3,{mood:'happy',look:'l'});emo('🥐',960,1520,130,.3);sparkle2(980,1430,40);sparkle2(720,1380,26);
 stamp('🚫 BANNED',560,800,96,-.18);
 // text
 ctx.save();ctx.fillStyle='rgba(5,10,40,.35)';ctx.fillRect(0,0,1080,520);ctx.restore();t3d('BANNED',540,170,210,'#ffb0b0','#ff1f2f',{side:'#5a0008'});t3d('IN FRANCE?!',540,370,150,'#ffffff','#cfe3ff',{side:'#1a2a6b'});
 const k=1;rr(240,470,600,74,37,'#0055A4','#fff',5);txt('🇺🇸 USA + 🇵🇭 PH VISIT 🇫🇷',540,508,38,'#fff',{stroke:false});vign()}
function coverB(){worldFit(960,()=>{skyHQ('night',3);eiffelHQ(960,760,.95,'night',3);ctx.fillStyle='rgba(20,10,30,.55)';ctx.fillRect(0,0,1920,1080);for(let i=0;i<40;i++){ctx.save();ctx.globalCompositeOperation='lighter';spotX(1920*rnd(i*3),900*rnd(i*7),30,'#ffcf6a');ctx.restore()}});
 const tg=ctx.createLinearGradient(0,1380,0,1920);tg.addColorStop(0,'#f6f1e6');tg.addColorStop(1,'#d8cfbf');ctx.fillStyle=tg;ctx.fillRect(0,1380,1080,540);ctx.fillStyle='#fff';ctx.beginPath();ctx.ellipse(300,1470,200,56,0,0,7);ctx.fill();for(let i=0;i<6;i++){const a=i/6*Math.PI*2;emo('🐌',300+Math.cos(a)*120,1460+Math.sin(a)*30,60)}emo('🕯️',540,1380,90);
 ctx.save();ctx.globalCompositeOperation='lighter';spotX(540,1340,420,'#ffcf6a');ctx.restore();
 ctx.save();ctx.translate(740,1150);ctx.rotate(.9);GB('fra',0,0,200,3,{mood:'closed',look:'l',shadow:false});ctx.restore();for(let i=0;i<5;i++){const a=i/5*Math.PI*2;emo('⭐',740+Math.cos(a)*170,900+Math.sin(a)*40,50)}emo('💫',900,920,80);
 GB('phl',300,1200,165,3,{mood:'happy',look:'r'});ctx.save();ctx.globalCompositeOperation='lighter';spotX(470,1010,180,'#fff3b0');ctx.restore();emo('🥚',470,1010,150,.2);sparkle2(540,930,40);sparkle2(400,940,28);
 GB('usa',910,1420,105,3,{mood:'sad',look:'l',talk:.9});emo('😱',990,1320,70);
 ctx.save();ctx.fillStyle='rgba(5,10,40,.35)';ctx.fillRect(0,0,1080,560);ctx.restore();t3d('FRANCE',540,170,190,'#ffffff','#cfe3ff',{side:'#1a2a6b'});t3d('vs BALUT',540,360,170,'#fff7c2','#ffb300',{side:'#6b3a00'});
 rr(250,470,580,74,37,'#CE1126','#fff',5);txt('FRANCE FAINTED 💀😂',540,508,40,'#fff',{stroke:false});vign()}
const _rc=render;render=function(t){const k=Q.get('s');if(k==='CA'||k==='CB'){ctx.save();ctx.clearRect(0,0,W,H);(k==='CA'?coverA:coverB)();ctx.restore();return}_rc(t)};window.render=render;
