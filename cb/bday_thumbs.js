// thumbnails: ?s=TA|TB|TC
function sT(s,x,y,size,fill,o={}){ctx.save();ctx.translate(x,y);ctx.rotate(o.rot||0);ctx.font=`${size}px B`;ctx.textAlign=o.align||'center';ctx.textBaseline='middle';const w=ctx.measureText(s).width;if(o.maxw&&w>o.maxw){const k=o.maxw/w;ctx.scale(k,k)}
 ctx.lineJoin='round';ctx.shadowColor='rgba(0,0,0,.6)';ctx.shadowOffsetY=size*.09;ctx.shadowBlur=size*.15;ctx.strokeStyle='#0b0b14';ctx.lineWidth=size*.24;ctx.strokeText(s,0,0);ctx.shadowColor='transparent';
 if(Array.isArray(fill)){const g=ctx.createLinearGradient(0,-size*.42,0,size*.42);g.addColorStop(0,fill[0]);g.addColorStop(1,fill[1]);ctx.fillStyle=g}else ctx.fillStyle=fill;ctx.fillText(s,0,0);ctx.restore()}
function tears(x,y,R){[-1,1].forEach(d=>{const x0=x+d*R*.3,y0=y-R*.02,w=R*.07,L=R*.9;const g=ctx.createLinearGradient(0,y0,0,y0+L);g.addColorStop(0,'rgba(140,215,255,.95)');g.addColorStop(1,'rgba(60,170,255,.95)');ctx.fillStyle=g;ctx.strokeStyle='rgba(10,40,90,.9)';ctx.lineWidth=R*.02;ctx.beginPath();ctx.moveTo(x0-w,y0);ctx.quadraticCurveTo(x0-w*1.4,y0+L*.6,x0-w*.9,y0+L);ctx.arc(x0,y0+L,w*.95,Math.PI,0,true);ctx.quadraticCurveTo(x0+w*1.4,y0+L*.6,x0+w,y0);ctx.closePath();ctx.fill();ctx.stroke()})}
function ribbon(s,x,y,size,bg='#e8102e',rot=0){ctx.save();ctx.translate(x,y);ctx.rotate(rot);ctx.font=`${size}px B`;const w=ctx.measureText(s).width+size*1.1,h=size*1.45;ctx.shadowColor='rgba(0,0,0,.45)';ctx.shadowBlur=20;ctx.fillStyle=bg;ctx.beginPath();ctx.roundRect(-w/2,-h/2,w,h,h*.22);ctx.fill();ctx.shadowColor='transparent';ctx.lineWidth=6;ctx.strokeStyle='#fff';ctx.stroke();ctx.fillStyle='#fff';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(s,0,size*.04);ctx.restore()}
function excuseB(s,x,y,size,rot,code){ctx.save();ctx.translate(x,y);ctx.rotate(rot);const w=tw(s,size,'B')+60,h=size*1.6;rr(-w/2,-h/2,w,h,h*.4,'#fff','#000',6);ctx.beginPath();ctx.moveTo(-20,h/2-3);ctx.lineTo(-40,h/2+36);ctx.lineTo(10,h/2-3);ctx.fillStyle='#fff';ctx.fill();txt(s,0,3,size,'#111',{stroke:false});ctx.restore();if(code)ball(code,x-w/2-30,y+30,70,{mood:'smug',shadow:false},0)}
function thumbA(t){room(9,{tod:'night',dark:.4,candle:.35,lit:1,candleGlow:1,sad:.7,cold:1,chairs:{n:6,dec:CHAIRS},clock:[11,58],door:{light:1,sil:true}});
 ball('phl',960,560,215,{mood:'sad',look:'c'},0);partyHat(960,560,215);tears(960,560,215);
 const k=.5;txt('?',1795,560,220,'#ffd54a',{sw:24,glow:'#ffd54a'});vignette(.55);
 sT('195 INVITED',960,120,150,['#fff6b0','#ffc400']);sT('ONLY 1 CAME',960,960,170,'#ff3b3b');}
function thumbB(t){let g=ctx.createRadialGradient(960,540,100,960,540,1200);g.addColorStop(0,'#ffcf3a');g.addColorStop(1,'#ff6a00');ctx.fillStyle=g;ctx.fillRect(0,0,1920,1080);
 ctx.save();ctx.translate(960,600);ctx.fillStyle='rgba(255,255,255,.2)';for(let i=0;i<24;i+=2){ctx.beginPath();ctx.moveTo(0,0);ctx.arc(0,0,2000,i*Math.PI/12,(i+1)*Math.PI/12);ctx.fill()}ctx.restore();
 ball('phl',960,690,230,{mood:'angry',look:'c'},0);partyHat(960,690,230);
 excuseB('"I\'M ON STRIKE"',420,330,52,-.08,'fra');excuseB('"SPIDER STOLE MY CAR"',1500,300,46,.06,'aus');excuseB('"SIESTA 😴"',330,640,52,.05,'esp');excuseB('"TOO HOT (32°C)"',1580,620,50,-.05,'rus');excuseB('"MOOSE IN MY DRIVEWAY"',420,900,42,-.04,'can');excuseB('"5-DAY CRICKET MATCH"',1500,900,44,.05,'ind');
 sT('WORST EXCUSES',960,110,140,'#fff');emo('😂',1680,110,120)}
function thumbC(t){room(9,{tod:'night',dark:.35,candle:.03,lit:0,cold:1,melt:1,sad:.8,clock:[11,58],door:{open:1,outsideFn:outsideSea}});
 ctx.save();ctx.globalCompositeOperation='lighter';const gg=ctx.createRadialGradient(1795,600,20,1795,600,700);gg.addColorStop(0,'rgba(255,220,160,.6)');gg.addColorStop(1,'rgba(255,220,160,0)');ctx.fillStyle=gg;ctx.fillRect(0,0,1920,1080);ctx.restore();
 ctx.save();ctx.filter='brightness(0)';ball('tls',1640,690,150,{mood:'happy',look:'l',shadow:false},0);ctx.restore();txt('?',1640,680,170,'#ffd54a',{sw:18,glow:'#ffd54a'});
 ball('phl',760,640,240,{mood:'happy',look:'r'},0);partyHat(760,640,240);tears(760,640,240);vignette(.5);
 sT('ONLY ONE',620,120,140,['#fff6b0','#ffc400']);sT('SHOWED UP...',620,265,110,'#fff');ribbon('WHO?! 👀',1640,300,74,'#e8102e',.06)}
const _r0=render;render=function(t){const k=Q.get('s');if(k==='TA')return thumbA(t);if(k==='TB')return thumbB(t);if(k==='TC')return thumbC(t);_r0(t)};window.render=render;
// ===== v2 =====
function gBall(code,x,y,R,o={}){ctx.save();ctx.shadowColor=o.glow||'#fff';ctx.shadowBlur=R*.35;ctx.fillStyle=o.rim||'#fff';ctx.beginPath();ctx.arc(x,y,R*1.07,0,7);ctx.fill();ctx.restore();ball(code,x,y,R,Object.assign({shadow:false},o),0)}
function arrow(x0,y0,x1,y1,w=34,col='#ff2b2b'){const a=Math.atan2(y1-y0,x1-x0),L=Math.hypot(x1-x0,y1-y0);ctx.save();ctx.translate(x0,y0);ctx.rotate(a);ctx.lineJoin='round';ctx.beginPath();ctx.moveTo(0,-w/2);ctx.quadraticCurveTo(L*.5,-w*1.6,L-w*2,-w/2);ctx.lineTo(L-w*2,-w*1.5);ctx.lineTo(L,0);ctx.lineTo(L-w*2,w*1.5);ctx.lineTo(L-w*2,w/2);ctx.quadraticCurveTo(L*.5,-w*.6,0,w/2);ctx.closePath();ctx.lineWidth=w*.45;ctx.strokeStyle='#fff';ctx.stroke();ctx.fillStyle=col;ctx.fill();ctx.restore()}
function spot(x,y,r,col='255,240,190',a=.75){const g=ctx.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(${col},${a})`);g.addColorStop(1,`rgba(${col},0)`);ctx.fillStyle=g;ctx.fillRect(x-r,y-r,r*2,r*2)}
function burst(x,y,n,c1,c2){ctx.save();ctx.translate(x,y);const R=3000;for(let i=0;i<n;i++){ctx.fillStyle=i%2?c1:c2;ctx.beginPath();ctx.moveTo(0,0);ctx.arc(0,0,R,i*2*Math.PI/n,(i+1)*2*Math.PI/n);ctx.fill()}ctx.restore()}
function stampT(s,x,y,size,rot){ctx.save();ctx.translate(x,y);ctx.rotate(rot);const w=tw(s,size)+50,h=size*1.35;ctx.strokeStyle='#ff1f1f';ctx.lineWidth=size*.14;ctx.strokeRect(-w/2,-h/2,w,h);txt(s,0,3,size,'#ff1f1f',{stroke:false});ctx.restore()}
function tA2(){const v=V;// ONLY 1 CAME
 let g=ctx.createLinearGradient(0,0,W,H);g.addColorStop(0,'#1a0b3d');g.addColorStop(1,'#05030f');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
 // wall of declined guests
 const codes=Object.keys(C).filter(c=>c!=='phl'&&c!=='tls');const cols=v?6:10,rows=v?5:3;for(let i=0;i<cols*rows;i++){const c=codes[i%codes.length];const x=(i%cols+.5)*W/cols,y=(v?H*.47:H*.22)+Math.floor(i/cols)*(v?150:150)+(i%2)*20;ctx.save();ctx.globalAlpha=.85;ctx.filter='grayscale(.5) brightness(.8)';ball(c,x,y,58,{mood:'smug',shadow:false},0);ctx.restore();ctx.strokeStyle='#ff2b2b';ctx.lineWidth=10;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(x-38,y-38);ctx.lineTo(x+38,y+38);ctx.moveTo(x+38,y-38);ctx.lineTo(x-38,y+38);ctx.stroke()}
 const px=v?W*.5:W*.34,py=v?H*.74:H*.62,R=v?280:300;ctx.save();ctx.globalCompositeOperation='lighter';spot(px,py,R*2.2,'255,210,120',.8);ctx.restore();
 ctx.fillStyle='rgba(255,230,160,.25)';ctx.beginPath();ctx.moveTo(px-120,0);ctx.lineTo(px+120,0);ctx.lineTo(px+R*1.5,py+R);ctx.lineTo(px-R*1.5,py+R);ctx.fill();
 gBall('phl',px,py,R,{mood:'sad',glow:'#ffd54a'});partyHat(px,py,R);tears(px,py,R);
 cake(px+R*1.05,py+R*.55,v?.8:.95,.25,1,3);
 // door silhouette
 if(!v){const dx=W*.84,dy=H*.6;rr(dx-130,dy-260,260,520,16,'#3a2410','#000',6);ctx.save();ctx.globalCompositeOperation='lighter';spot(dx,dy,330,'255,220,120',.9);ctx.restore();ctx.fillStyle='#000';ctx.beginPath();ctx.arc(dx,dy+40,120,0,7);ctx.fill();txt('?',dx,dy+40,170,'#ffd54a',{sw:16,glow:'#ffd54a'})}
 else{txt('?',W*.85,H*.58,190,'#ffd54a',{sw:18,glow:'#ffd54a'})}
 if(v){sT('195 INVITED',W/2,H*.08,130,'#fff');sT('ONLY',W/2,H*.19,150,['#fff6b0','#ffc400']);sT('1 CAME',W/2,H*.3,190,'#ff3b3b')}
 else{sT('195 INVITED',W*.5,H*.085,110,'#fff');sT('ONLY 1 CAME',W*.62,H*.89,190,['#fff6b0','#ffc400'],{maxw:W*.72});arrow(W*.6,H*.36,W*.76,H*.5,30,'#ffd54a')}}
function tB2(){const v=V;burst(W/2,H*.55,28,'#ff7a00','#ffb300');vignette(.35);
 const px=W/2,py=v?H*.6:H*.62,R=v?260:250;gBall('phl',px,py,R,{mood:'angry',glow:'#fff'});partyHat(px,py,R);
 const ex=[['fra','"ON STRIKE"'],['aus','"SPIDER STOLE MY CAR"'],['esp','"SIESTA"'],['rus','"TOO HOT"'],['can','"MOOSE!"'],['pol','"CANNOT INTO SPACE"']];
 const pos=v?[[.22,.31],[.78,.31],[.2,.84],[.8,.84],[.2,.57],[.8,.57]]:[[.13,.3],[.87,.3],[.12,.56],[.88,.56],[.15,.82],[.85,.82]];
 ex.forEach(([c,s],i)=>{const[x,y]=pos[i];const X=W*x,Y=H*y,r=v?95:88;gBall(c,X,Y,r,{mood:'smug'});const sz=v?34:36;const w=tw(s,sz)+40;ctx.save();ctx.translate(X,Y+r+(v?40:36));ctx.rotate((i%2?1:-1)*.05);rr(-w/2,-sz*.8,w,sz*1.6,16,'#fff','#000',5);txt(s,0,2,sz,'#111',{stroke:false});ctx.restore();stampT('DECLINED',X,Y+r*.62,v?26:26,-.18)});
 if(v){sT('WORST',W/2,H*.08,170,'#fff');sT('EXCUSES',W/2,H*.18,160,['#fff6b0','#ffc400']);emo('😂',W*.86,H*.08,130)}
 else{sT('WORST EXCUSES',W*.46,H*.1,150,'#fff');emo('😂',W*.86,H*.1,140)}}
function tC2(){const v=V;let g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,'#0b1033');g.addColorStop(1,'#2a1a5e');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
 const dx=v?W*.5:W*.72,dy=v?H*.37:H*.55,dw=v?420:460,dh=v?640:760;ctx.save();ctx.globalCompositeOperation='lighter';spot(dx,dy,dh*1.1,'255,230,170',1);ctx.restore();
 rr(dx-dw/2-24,dy-dh/2-24,dw+48,dh+24,10,'#5a3a1e');let gg=ctx.createRadialGradient(dx,dy,10,dx,dy,dh*.7);gg.addColorStop(0,'#fffbe8');gg.addColorStop(1,'#ffc86b');ctx.fillStyle=gg;ctx.fillRect(dx-dw/2,dy-dh/2,dw,dh);
 ctx.fillStyle='#8b5a2b';ctx.beginPath();ctx.moveTo(dx-dw/2,dy-dh/2);ctx.lineTo(dx-dw/2-110,dy-dh/2+40);ctx.lineTo(dx-dw/2-110,dy+dh/2-40);ctx.lineTo(dx-dw/2,dy+dh/2);ctx.fill();
 ctx.save();ctx.filter='brightness(0)';ball('tls',dx,dy+dh*.16,dw*.36,{mood:'happy',look:'l',shadow:false},0);ctx.restore();txt('?',dx,dy+dh*.14,dw*.42,'#ffd54a',{sw:18,glow:'#ffd54a'});
 const px=v?W*.38:W*.27,py=v?H*.78:H*.64,R=v?250:270;gBall('phl',px,py,R,{mood:'happy',look:'r',glow:'#4fc3ff'});partyHat(px,py,R);tears(px,py,R);
 if(v){arrow(W*.55,H*.72,W*.62,H*.55,26,'#ff2b2b');sT('ONLY ONE',W/2,H*.07,150,['#fff6b0','#ffc400']);sT('SHOWED UP',W/2,H*.15,120,'#fff');ribbon('WHO?! 👀',W*.75,H*.92,80,'#e8102e',.05)}
 else{arrow(W*.42,H*.5,W*.6,H*.56,30,'#ff2b2b');sT('ONLY ONE',W*.28,H*.12,140,['#fff6b0','#ffc400']);sT('SHOWED UP',W*.28,H*.26,110,'#fff');ribbon('WHO?! 👀',W*.72,H*.1,84,'#e8102e',.05)}}
const _r1=render;render=function(t){const k=Q.get('s');ctx.save();ctx.scale(W/(V?1080:1920),H/(V?1920:1080));const r=(k==='A2'?tA2:k==='B2'?tB2:k==='C2'?tC2:null);ctx.restore();if(r){ctx.save();r();ctx.restore();return}_r1(t)};window.render=render;
