// ====================== HQ GRAPHICS LAYER for "Welcome to France" ======================
// Loaded after fr_body.js: overrides characters, bubbles, backgrounds, overlays with higher-quality versions.
// ---------- glossy 3D countryball ----------
const MOODMAP={normal:{},happy:{happy:1},sad:{sad:1},angry:{angry:1},smug:{smug:1},closed:{closed:1}};
function GB(code,x,y,R,t,o={}){const mood=o.mood||'normal';const e=Object.assign({},MOODMAP[mood]||{});const talkV=o.talk??0;
 const lk=o.look==='l'?-.55:o.look==='r'?.55:o.look==='u'?0:(o.lookv||0);const bob=o.still?0:Math.sin(t*2.2+hash(code)%7)*R*.02;const sq=talkV*.05;
 ctx.save();ctx.translate(x,y+bob);if(o.rot)ctx.rotate(o.rot);ctx.scale(1+sq*.6,1-sq);
 // ground shadow
 if(o.shadow!==false){ctx.save();ctx.globalAlpha=.32;const sg=ctx.createRadialGradient(0,R*1.02,0,0,R*1.02,R*1.0);sg.addColorStop(0,'rgba(0,0,0,.8)');sg.addColorStop(1,'rgba(0,0,0,0)');ctx.fillStyle=sg;ctx.scale(1,.2);ctx.beginPath();ctx.arc(0,R*1.02/.2,R,0,7);ctx.fill();ctx.restore()}
 const im=IMG['flag_'+code];
 ctx.save();ctx.beginPath();ctx.arc(0,0,R,0,7);ctx.clip();if(im){if(code==='fra'||code==='ita')ctx.drawImage(im,-R*1.08,-R,R*2.16,R*2);else if(code==='usa')ctx.drawImage(im,-R*1.25,-R,R*3,R*2);else ctx.drawImage(im,-R*1.02,-R,R*3,R*2)}
 let g=ctx.createRadialGradient(-R*.38,-R*.48,R*.05,0,0,R*1.05);g.addColorStop(0,'rgba(255,255,255,.42)');g.addColorStop(.38,'rgba(255,255,255,.04)');g.addColorStop(.82,'rgba(0,0,30,.16)');g.addColorStop(1,'rgba(0,0,30,.5)');ctx.fillStyle=g;ctx.fillRect(-R,-R,R*2,R*2);
 ctx.globalCompositeOperation='lighter';g=ctx.createRadialGradient(R*.75,R*.25,0,R*.75,R*.25,R*.75);g.addColorStop(0,hexA(o.rim||'#ffcf8a',.28));g.addColorStop(1,'rgba(0,0,0,0)');ctx.fillStyle=g;ctx.fillRect(-R,-R,R*2,R*2);
 g=ctx.createRadialGradient(-R*.4,-R*.55,0,-R*.4,-R*.55,R*.42);g.addColorStop(0,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(-R*.38,-R*.52,R*.38,R*.24,-.5,0,7);ctx.fill();ctx.restore();
 ctx.lineWidth=R*.04;ctx.strokeStyle='#0b0b10';ctx.beginPath();ctx.arc(0,0,R,0,7);ctx.stroke();
 // eyes
 const blink=!e.closed&&((t*.37+rnd(hash(code)))%1)<.03;const ey=-R*.06,ex=R*.31,rx=R*.2,ry=R*.25;
 if(o.blush||e.happy){ctx.fillStyle='rgba(255,90,130,.38)';[-1,1].forEach(d=>{ctx.beginPath();ctx.ellipse(d*R*.56,R*.24,R*.12,R*.065,0,0,7);ctx.fill()})}
 [-1,1].forEach(d=>{const ex_=d*ex;if(e.closed||blink){ctx.strokeStyle='#0b0b10';ctx.lineWidth=R*.05;ctx.lineCap='round';ctx.beginPath();ctx.arc(ex_,ey+ry*.1,rx*.85,Math.PI*.15,Math.PI*.85);ctx.stroke();return}
  ctx.save();ctx.beginPath();ctx.ellipse(ex_,ey,rx,ry,0,0,7);ctx.fillStyle='#fff';ctx.fill();ctx.clip();
  const ix=ex_+lk*rx*.42,iy=ey+ry*(e.happy?0:e.sad?.16:.08),ir=rx*.78;g=ctx.createLinearGradient(0,iy-ir,0,iy+ir);g.addColorStop(0,'#08080f');g.addColorStop(.6,'#1d2c5a');g.addColorStop(1,'#5aa8ff');ctx.fillStyle=g;ctx.beginPath();ctx.arc(ix,iy,ir,0,7);ctx.fill();ctx.fillStyle='#000';ctx.beginPath();ctx.arc(ix,iy,ir*.45,0,7);ctx.fill();
  ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(ix-ir*.36,iy-ir*.38,ir*.34,0,7);ctx.fill();ctx.beginPath();ctx.arc(ix+ir*.38,iy+ir*.34,ir*.14,0,7);ctx.fill();
  ctx.fillStyle='#0b0b10';if(e.sad){ctx.beginPath();ctx.moveTo(ex_-rx*1.3,ey-ry*1.2);ctx.lineTo(ex_+rx*1.3,ey-ry*1.2);ctx.lineTo(ex_+rx*1.3,ey-ry*(d<0?.5:.9));ctx.lineTo(ex_-rx*1.3,ey-ry*(d<0?.9:.5));ctx.fill()}
  if(e.happy)ctx.fillRect(ex_-rx*1.3,ey+ry*.5,rx*2.6,ry);if(e.angry){ctx.beginPath();ctx.moveTo(ex_-rx*1.3,ey-ry*1.2);ctx.lineTo(ex_+rx*1.3,ey-ry*1.2);ctx.lineTo(ex_+rx*1.3,ey-ry*(d<0?.15:.75));ctx.lineTo(ex_-rx*1.3,ey-ry*(d<0?.75:.15));ctx.fill()}
  if(e.smug)ctx.fillRect(ex_-rx*1.3,ey-ry*1.2,rx*2.6,ry*.85);ctx.restore();ctx.lineWidth=R*.03;ctx.strokeStyle='#0b0b10';ctx.beginPath();ctx.ellipse(ex_,ey,rx,ry,0,0,7);ctx.stroke();
  ctx.lineCap='round';ctx.lineWidth=R*.05;ctx.beginPath();if(e.sad){ctx.moveTo(ex_+d*rx*.9,ey-ry*1.05);ctx.quadraticCurveTo(ex_,ey-ry*1.45,ex_-d*rx*.9,ey-ry*1.3)}else if(e.angry){ctx.moveTo(ex_-d*rx*.9,ey-ry*1.05);ctx.lineTo(ex_+d*rx*1.0,ey-ry*1.45)}else if(e.smug&&d>0){ctx.moveTo(ex_-rx*.8,ey-ry*1.55);ctx.quadraticCurveTo(ex_,ey-ry*1.85,ex_+rx*.8,ey-ry*1.5)}else{ctx.moveTo(ex_-rx*.8,ey-ry*1.32);ctx.quadraticCurveTo(ex_,ey-ry*1.55,ex_+rx*.8,ey-ry*1.32)}ctx.stroke()});
 // mouth
 ctx.lineWidth=R*.035;ctx.strokeStyle='#0b0b10';ctx.lineCap='round';const mo=talkV>.04?talkV:0;
 if(mo){ctx.fillStyle='#3a0d12';ctx.beginPath();ctx.ellipse(lk*R*.08,R*.42,R*(.1+.06*mo),R*(.05+.13*mo),0,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#ff6b81';ctx.beginPath();ctx.ellipse(lk*R*.08,R*(.45+.06*mo),R*.07,R*.04*mo+R*.01,0,0,7);ctx.fill()}
 else if(e.happy){ctx.fillStyle='#3a0d12';ctx.beginPath();ctx.moveTo(-R*.18,R*.32);ctx.quadraticCurveTo(0,R*.6,R*.18,R*.32);ctx.closePath();ctx.fill();ctx.stroke()}
 else if(e.sad||e.angry){ctx.beginPath();ctx.moveTo(-R*.14,R*.46);ctx.quadraticCurveTo(0,R*.34,R*.14,R*.46);ctx.stroke()}
 else if(e.smug){ctx.beginPath();ctx.moveTo(-R*.14,R*.4);ctx.quadraticCurveTo(R*.02,R*.48,R*.18,R*.34);ctx.stroke()}else{ctx.beginPath();ctx.moveTo(-R*.12,R*.42);ctx.quadraticCurveTo(0,R*.47,R*.12,R*.42);ctx.stroke()}
 // accessories
 if(code==='fra')beret(0,0,R);if(code==='ita')chefHat(0,0,R);ctx.restore()}
function beret(x,y,R){ctx.save();ctx.translate(x,y-R*.78);ctx.rotate(-.18);const g=ctx.createRadialGradient(-R*.15,-R*.12,R*.05,0,0,R*.7);g.addColorStop(0,'#3a3a44');g.addColorStop(1,'#0c0c12');ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(0,0,R*.68,R*.26,0,0,7);ctx.fill();ctx.strokeStyle='#000';ctx.lineWidth=R*.03;ctx.stroke();ctx.fillStyle='#111';ctx.fillRect(-R*.03,-R*.36,R*.06,R*.14);ctx.restore()}
function chefHat(x,y,R){ctx.save();ctx.translate(x,y-R*.82);ctx.fillStyle='#fff';ctx.strokeStyle='#999';ctx.lineWidth=R*.03;[[-.3,-.42,.3],[0,-.55,.34],[.3,-.42,.3]].forEach(([a,b,r])=>{ctx.beginPath();ctx.arc(a*R,b*R,r*R,0,7);ctx.fill();ctx.stroke()});ctx.fillRect(-R*.5,-R*.32,R,R*.34);ctx.strokeRect(-R*.5,-R*.32,R,R*.34);ctx.restore()}
// route old helpers to GB
B_=function(code,x,y,R,t,o={}){GB(code,x,y,R,t,Object.assign({talk:talk(code,t)},o))};
F=function(t,x,y,R,o={}){GB('fra',x,y,R,t,Object.assign({},o,{talk:talk('fra',t),look:o.look||'l',mood:o.mood==='closed'?'closed':moodOf('fra',t,o.mood||'normal')}))};
U=function(t,x,y,R,o={}){GB('usa',x,y,R,t,Object.assign({talk:talk('usa',t),look:o.look||'r'},o,{mood:moodOf('usa',t,o.mood||'normal')}))};
Pp=function(t,x,y,R,o={}){GB('phl',x,y,R,t,Object.assign({talk:talk('phl',t),look:o.look||'r'},o,{mood:moodOf('phl',t,o.mood||'happy')}))};
ball=function(code,x,y,R,o={},t=0){GB(code,x,y,R,t,Object.assign({still:true},o,{mood:o.mood||'normal'}))};
// ---------- speech bubble with name tag ----------
const NAMEC={fra:'#0055A4',usa:'#B22234',phl:'#0038A8',ita:'#009246'};
spkBubble=function(l,t,tx,ty,o={}){const p=P(t,l.start-.12,.22)*(1-P(t,l.end+.5,.2));if(p<=0)return;const size=o.size||46,w0=o.w||740;const lines_=wrap(l.text,size,w0-70,'X');const w=Math.min(w0,Math.max(...lines_.map(q=>tw(q,size,'X')))+80),h=lines_.length*size*1.24+54;
 let x=cl(tx-w/2,24,1920-w-24),y=ty-h-46;y=cl(y,70,1080-h-20);const sc=eB(cl(p));ctx.save();ctx.translate(tx,ty);ctx.scale(sc,sc);ctx.translate(-tx,-ty);
 ctx.shadowColor='rgba(0,0,0,.35)';ctx.shadowBlur=24;ctx.shadowOffsetY=8;const bx=cl(tx,x+50,x+w-50);ctx.fillStyle='#fff';ctx.beginPath();ctx.roundRect(x,y,w,h,30);ctx.fill();ctx.beginPath();ctx.moveTo(bx-26,y+h-2);ctx.lineTo(tx,ty-6);ctx.lineTo(bx+22,y+h-2);ctx.fill();ctx.shadowColor='transparent';
 ctx.strokeStyle='#111';ctx.lineWidth=5;ctx.beginPath();ctx.roundRect(x,y,w,h,30);ctx.stroke();ctx.fillStyle='#fff';ctx.fillRect(bx-24,y+h-6,46,10);ctx.beginPath();ctx.moveTo(bx-26,y+h-2);ctx.lineTo(tx,ty-6);ctx.lineTo(bx+22,y+h-2);ctx.stroke();ctx.fillRect(bx-22,y+h-8,42,9);
 // name tag
 const nm=C[l.spk]?C[l.spk].name:'';const ns=26,nw=tw(nm,ns)+70;rr(x+22,y-24,nw,46,16,NAMEC[l.spk]||'#333','#fff',4);const im=IMG['flag_'+l.spk];ctx.save();ctx.beginPath();ctx.arc(x+46,y-1,15,0,7);ctx.clip();if(im)ctx.drawImage(im,x+26,y-16,44,30);ctx.restore();txt(nm,x+68+tw(nm,ns)/2,y,ns,'#fff',{stroke:false});
 const nwds=l.words.filter(q=>q.t<=t+.05).length;let k=0;lines_.forEach((ln,i)=>{const ws=ln.split(' ');let xx=x+w/2-tw(ln,size,'X')/2;ws.forEach(wd=>{const on=k<Math.max(1,nwds),cur=k===nwds-1&&t<l.end;ctx.font=`${size}px X`;const ww=ctx.measureText(wd+' ').width;txt(wd,xx+ctx.measureText(wd).width/2,y+34+size*.6+i*size*1.24,size,on?(cur?'#c4142c':'#111'):'rgba(0,0,0,.18)',{font:'X',stroke:false});xx+=ww;k++})});ctx.restore()};
// ---------- HQ Paris ----------
function softCloud(x,y,s,a=.9){ctx.save();ctx.globalAlpha=a;[[0,0,1],[.8,.1,.75],[-.8,.12,.7],[.35,-.35,.7],[-.4,-.3,.6]].forEach(([dx,dy,r])=>{const g=ctx.createRadialGradient(x+dx*s,y+dy*s,0,x+dx*s,y+dy*s,r*s);g.addColorStop(0,'rgba(255,255,255,.95)');g.addColorStop(.7,'rgba(255,255,255,.6)');g.addColorStop(1,'rgba(255,255,255,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(x+dx*s,y+dy*s,r*s,0,7);ctx.fill()});ctx.restore()}
function skyHQ(tod,t){const S={day:['#2f86e6','#8fcdff','#e9f7ff'],sunset:['#3b2a78','#e0607a','#ffc37a'],night:['#050a26','#141c4a','#2e3a78']}[tod];const g=ctx.createLinearGradient(0,0,0,780);g.addColorStop(0,S[0]);g.addColorStop(.6,S[1]);g.addColorStop(1,S[2]);ctx.fillStyle=g;ctx.fillRect(0,0,1920,1080);
 if(tod==='night'){for(let i=0;i<110;i++){ctx.fillStyle=`rgba(255,255,255,${.25+.6*Math.abs(Math.sin(t*.8+i))})`;ctx.beginPath();ctx.arc(1920*rnd(i*3.1),520*rnd(i*5.7),1.2+1.5*rnd(i),0,7);ctx.fill()}ctx.fillStyle='#f4efd6';ctx.beginPath();ctx.arc(300,150,46,0,7);ctx.fill();ctx.save();ctx.globalCompositeOperation='lighter';spotX(300,150,200,'#cfd8ff');ctx.restore()}
 else{const sx=tod==='day'?1700:1250,sy=tod==='day'?150:560;ctx.save();ctx.globalCompositeOperation='lighter';spotX(sx,sy,tod==='day'?420:700,tod==='day'?'#fff6d0':'#ffb060');ctx.restore();ctx.fillStyle=tod==='day'?'#fffbe8':'#ffe0a0';ctx.beginPath();ctx.arc(sx,sy,tod==='day'?70:90,0,7);ctx.fill();
  for(let i=0;i<5;i++)softCloud(((i*460+t*14)%2400)-240,120+60*rnd(i*3),90+40*rnd(i),tod==='day'?.85:.45)}}
function eiffelHQ(x,y,s,tod,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);const dark=tod!=='day';const g=ctx.createLinearGradient(-170,0,170,0);g.addColorStop(0,dark?'#1c1528':'#5a4636');g.addColorStop(.5,dark?'#2e2440':'#8a6e54');g.addColorStop(1,dark?'#171222':'#4a3828');
 ctx.fillStyle=g;const leg=(sgn)=>{ctx.beginPath();ctx.moveTo(sgn*175,0);ctx.quadraticCurveTo(sgn*100,-190,sgn*48,-420);ctx.lineTo(sgn*16,-420);ctx.quadraticCurveTo(sgn*45,-200,sgn*112,0);ctx.closePath();ctx.fill()};leg(-1);leg(1);
 ctx.beginPath();ctx.moveTo(-132,-262);ctx.quadraticCurveTo(0,-170,132,-262);ctx.lineTo(132,-236);ctx.quadraticCurveTo(0,-150,-132,-236);ctx.fill();
 ctx.beginPath();ctx.moveTo(-50,-430);ctx.lineTo(-17,-770);ctx.lineTo(-6,-870);ctx.lineTo(6,-870);ctx.lineTo(17,-770);ctx.lineTo(50,-430);ctx.closePath();ctx.fill();
 ctx.fillStyle=dark?'#3a3050':'#6e5642';[[-135,-286,270,26],[-66,-470,132,22],[-28,-780,56,16]].forEach(([a,b,w,h])=>{ctx.fillRect(a,b,w,h);ctx.fillStyle=dark?'#5a4a70':'#a88c70';ctx.fillRect(a,b,w,4);ctx.fillStyle=dark?'#3a3050':'#6e5642'});ctx.fillRect(-3,-930,6,70);
 ctx.save();ctx.globalAlpha=dark?.25:.4;ctx.strokeStyle=dark?'#8a7aa8':'#d8c4a8';ctx.lineWidth=1.6;for(let i=0;i<22;i++){const yy=-12-i*19;const w=lerp(160,46,i/22);ctx.beginPath();ctx.moveTo(-w,yy);ctx.lineTo(-w+40,yy-19);ctx.moveTo(-w+40,yy);ctx.lineTo(-w,yy-19);ctx.moveTo(w,yy);ctx.lineTo(w-40,yy-19);ctx.moveTo(w-40,yy);ctx.lineTo(w,yy-19);ctx.stroke()}for(let i=0;i<18;i++){const yy=-480-i*18,w=lerp(46,14,i/18);ctx.beginPath();ctx.moveTo(-w,yy);ctx.lineTo(w,yy-18);ctx.moveTo(w,yy);ctx.lineTo(-w,yy-18);ctx.stroke()}ctx.restore();
 if(tod==='night'){ctx.save();ctx.globalCompositeOperation='lighter';for(let i=0;i<70;i++){const yy=-900*rnd(i*3.3),w=lerp(170,8,-yy/900);const on=Math.sin(t*9+i*3)>.2;if(on)spotX((rnd(i*7.1)*2-1)*w,yy,10,'#fff6c0')}spotX(0,-900,60,'#ffe9a0');ctx.restore()}ctx.restore()}
function haussHQ(x,y,w,h,t,o={}){const night=o.night;const st=ctx.createLinearGradient(0,y-h,0,y);st.addColorStop(0,o.col||'#f1e4c9');st.addColorStop(1,o.col2||'#d9c6a2');ctx.fillStyle=st;ctx.fillRect(x,y-h,w,h);
 // mansard roof + dormers + chimneys
 const rg=ctx.createLinearGradient(0,y-h-80,0,y-h);rg.addColorStop(0,'#5d6b7a');rg.addColorStop(1,'#7f8c99');ctx.fillStyle=rg;ctx.beginPath();ctx.moveTo(x-6,y-h);ctx.lineTo(x+22,y-h-80);ctx.lineTo(x+w-22,y-h-80);ctx.lineTo(x+w+6,y-h);ctx.fill();
 for(let c=0;c<Math.floor(w/90);c++){const dx=x+40+c*90;ctx.fillStyle='#e9dcc0';ctx.fillRect(dx,y-h-62,36,44);ctx.fillStyle=night&&rnd(c+x)>.5?'#ffcf6a':'#3a4656';ctx.fillRect(dx+6,y-h-56,24,34)}
 [[.2],[.75]].forEach(([k])=>{ctx.fillStyle='#b8a48a';ctx.fillRect(x+w*k,y-h-118,30,40);ctx.fillStyle='#c4683a';for(let i=0;i<3;i++)ctx.fillRect(x+w*k+3+i*9,y-h-130,6,14)});
 // floors
 const floors=Math.floor((h-150)/100);for(let r=0;r<floors;r++){const fy=y-h+40+r*100;ctx.fillStyle='rgba(255,255,255,.45)';ctx.fillRect(x,fy-14,w,5);ctx.fillStyle='rgba(0,0,0,.12)';ctx.fillRect(x,fy-9,w,4);
  for(let c=0;c<Math.floor(w/80);c++){const wx=x+22+c*80,wy=fy;ctx.fillStyle='#fbf6ea';ctx.fillRect(wx-5,wy-5,48,72);const gl=ctx.createLinearGradient(0,wy,0,wy+62);if(night&&rnd(r*17+c*5+x)>.35){gl.addColorStop(0,'#ffe29a');gl.addColorStop(1,'#ff9f3a')}else{gl.addColorStop(0,'#c6dcef');gl.addColorStop(1,'#5f7d99')}ctx.fillStyle=gl;ctx.fillRect(wx,wy,38,62);ctx.fillStyle='#fbf6ea';ctx.fillRect(wx+17,wy,4,62);ctx.fillRect(wx,wy+28,38,4);
   if(r===0||r===floors-1){ctx.strokeStyle='#1a1a1a';ctx.lineWidth=2;ctx.strokeRect(wx-8,wy+48,54,16);for(let k=0;k<6;k++){ctx.beginPath();ctx.moveTo(wx-6+k*10,wy+50);ctx.lineTo(wx-6+k*10,wy+64);ctx.stroke()}}}}
 // ground floor shop
 const sy=y-130;ctx.fillStyle=o.shop||'#2a3a4a';ctx.fillRect(x+10,sy,w-20,130);const sg=ctx.createLinearGradient(0,sy+20,0,y);sg.addColorStop(0,night?'#ffd27a':'#9fb7cc');sg.addColorStop(1,night?'#c47a2a':'#4a6078');ctx.fillStyle=sg;ctx.fillRect(x+24,sy+36,w-48,90);
 if(o.awning){const ay=sy-6;for(let i=0;i<10;i++){ctx.fillStyle=i%2?'#fff':(o.awnc||'#c4142c');ctx.beginPath();ctx.moveTo(x+i*w/10,ay);ctx.lineTo(x+(i+1)*w/10,ay);ctx.lineTo(x+(i+1)*w/10+8,ay+54);ctx.lineTo(x+i*w/10+8,ay+54);ctx.fill()}ctx.fillStyle='rgba(0,0,0,.18)';ctx.fillRect(x,ay+54,w+8,8);rr(x+w/2-130,sy-60,260,40,8,'#1a2a3a','#d4b060',3);txt(o.awning,x+w/2,sy-39,26,'#f4dfa0',{stroke:false})}
 if(o.shade){ctx.fillStyle='rgba(20,20,60,.18)';ctx.fillRect(x+w*.7,y-h,w*.3,h)}}
function lampPost(x,y,s,night){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#14161a';ctx.fillRect(-7,-330,14,330);ctx.fillRect(-20,-20,40,20);ctx.fillRect(-14,-120,28,12);ctx.beginPath();ctx.moveTo(-26,-330);ctx.lineTo(26,-330);ctx.lineTo(18,-380);ctx.lineTo(-18,-380);ctx.closePath();ctx.fill();ctx.fillStyle=night?'#ffe9a0':'#e6eef4';ctx.fillRect(-15,-372,30,38);ctx.fillStyle='#14161a';ctx.beginPath();ctx.moveTo(-22,-380);ctx.lineTo(0,-400);ctx.lineTo(22,-380);ctx.fill();if(night){ctx.globalCompositeOperation='lighter';spotX(0,-352,140,'#ffcf6a')}ctx.restore()}
function planeTree(x,y,s,tod){ctx.save();ctx.translate(x,y);ctx.scale(s,s);const tg=ctx.createLinearGradient(-20,0,20,0);tg.addColorStop(0,'#8a7a5a');tg.addColorStop(1,'#5a4a32');ctx.fillStyle=tg;ctx.fillRect(-16,-260,32,260);for(let i=0;i<6;i++){ctx.fillStyle='rgba(220,210,170,.5)';ctx.beginPath();ctx.ellipse(-6+12*rnd(i),-40-i*40,8,12,0,0,7);ctx.fill()}
 [[0,-330,120],[-90,-290,90],[90,-290,95],[-40,-400,90],[50,-390,90]].forEach(([a,b,r],i)=>{const g=ctx.createRadialGradient(a-r*.3,b-r*.3,r*.1,a,b,r);const c=tod==='night'?['#2a4a3a','#142a20']:['#7fc35a','#2f7a3a'];g.addColorStop(0,c[0]);g.addColorStop(1,c[1]);ctx.fillStyle=g;ctx.beginPath();ctx.arc(a,b,r,0,7);ctx.fill()});ctx.restore()}
function bistro(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#1a1a1a';ctx.fillRect(-4,-90,8,90);ctx.fillRect(-30,-4,60,6);ctx.fillStyle='#c9ced6';ctx.beginPath();ctx.ellipse(0,-92,58,14,0,0,7);ctx.fill();ctx.strokeStyle='#555';ctx.lineWidth=2;ctx.stroke();[-1,1].forEach(d=>{ctx.strokeStyle='#8b5a2b';ctx.lineWidth=6;ctx.beginPath();ctx.moveTo(d*80,0);ctx.lineTo(d*80,-60);ctx.lineTo(d*110,-120);ctx.stroke();ctx.beginPath();ctx.moveTo(d*80,-60);ctx.lineTo(d*120,-60);ctx.lineTo(d*120,0);ctx.stroke();ctx.strokeStyle='#c49a5a';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(d*82,-62);ctx.lineTo(d*118,-62);ctx.stroke()});ctx.restore()}
function cobbles(y0){const g=ctx.createLinearGradient(0,y0,0,1080);g.addColorStop(0,'#8e8a86');g.addColorStop(1,'#5e5a56');ctx.fillStyle=g;ctx.fillRect(0,y0,1920,1080-y0);ctx.fillStyle='#b8b2aa';ctx.fillRect(0,y0,1920,12);
 for(let r=0;r<12;r++){const yy=y0+16+r*(10+r*2.4),hh=8+r*2.4,ww=26+r*6;for(let i=-1;i<1920/ww+1;i++){const xx=i*ww+(r%2)*ww/2;const sh=.7+.3*rnd(i*7+r*13);ctx.fillStyle=`rgba(${Math.round(150*sh)},${Math.round(146*sh)},${Math.round(140*sh)},1)`;ctx.beginPath();ctx.roundRect(xx+2,yy,ww-4,hh-2,hh*.4);ctx.fill()}}}
paris=function(t,o={}){const tod=o.tod||'day';skyHQ(tod,t);
 // far skyline haze
 ctx.fillStyle=tod==='day'?'rgba(150,180,210,.55)':'rgba(40,40,80,.7)';for(let i=0;i<30;i++){const h=60+70*rnd(i*3);ctx.fillRect(i*70,700-h,62,h)}
 eiffelHQ(o.tx??1500,760,o.ts??.78,tod,t);ctx.fillStyle=tod==='day'?'rgba(230,240,255,.25)':'rgba(10,10,40,.2)';ctx.fillRect(0,560,1920,200);
 const B=[[0,330,360],[350,300,400],[690,340,350],[1060,300,330]];B.forEach(([x,w,h],i)=>{if(o.skip&&o.skip.includes(i))return;haussHQ(x,760,w,h,t,{night:tod==='night',awning:o.awn&&i===o.awn?'CAFÉ DE PARIS':null,col:['#f3e7cf','#ecdcbf','#f6ecd8','#e9d8bb'][i],shade:1})});
 cobbles(760);[[160,'l'],[1000,'l']].forEach(([x])=>lampPost(x,780,.9,tod==='night'));if(!o.notree)planeTree(1820,790,.95,tod);
 if(tod==='day'){ctx.save();ctx.globalCompositeOperation='lighter';for(let i=0;i<5;i++){const g=ctx.createLinearGradient(1700,0,1700-600-i*200,1080);g.addColorStop(0,'rgba(255,240,200,.08)');g.addColorStop(1,'rgba(255,240,200,0)');ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(1700,150);ctx.lineTo(1300-i*260,1080);ctx.lineTo(1420-i*260,1080);ctx.fill()}ctx.restore()}};
hauss=function(x,y,w,h,t,o={}){haussHQ(x,y,w,h,t,{night:o.night,awning:o.awning,col:o.col})};
eiffel=function(x,y,s,col,lit){eiffelHQ(x,y,s,lit?'night':(col==='#7a6a58'?'day':'sunset'),T_NOW)};
let T_NOW=0;
shopInterior=function(t,sign,col){const g=ctx.createLinearGradient(0,0,0,820);g.addColorStop(0,'#5a3a22');g.addColorStop(1,'#8b5e3a');ctx.fillStyle=g;ctx.fillRect(0,0,1920,820);
 for(let x=0;x<1920;x+=160){ctx.fillStyle='rgba(0,0,0,.12)';ctx.fillRect(x,0,6,820);ctx.fillStyle='rgba(255,220,170,.06)';ctx.fillRect(x+6,0,4,820)}
 ctx.fillStyle='#3a2414';ctx.fillRect(0,440,1920,24);[[120,230],[1520,230]].forEach(([x,y])=>{rr(x,y,300,16,4,'#3a2414');rr(x,y+150,300,16,4,'#3a2414');for(let i=0;i<3;i++)baguette(x+60+i*90,y-30,.42,-1.2);for(let i=0;i<4;i++)emo('🥐',x+40+i*72,y+130,52)});
 rr(560,60,800,120,18,col,'#d4b060',6);txt(sign,960,121,66,'#f8e6b0',{sw:6,sc:'#2a1a0a'});
 [[560,0],[960,0],[1360,0]].forEach(([x])=>{ctx.strokeStyle='#222';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x,200);ctx.stroke();ctx.fillStyle='#1a1a1a';ctx.beginPath();ctx.moveTo(x-46,250);ctx.lineTo(x+46,250);ctx.lineTo(x+20,200);ctx.lineTo(x-20,200);ctx.fill();ctx.save();ctx.globalCompositeOperation='lighter';spotX(x,270,320,'#ffcf6a');ctx.restore()});
 const fg=ctx.createLinearGradient(0,820,0,1080);fg.addColorStop(0,'#c9b48e');fg.addColorStop(1,'#8a7656');ctx.fillStyle=fg;ctx.fillRect(0,820,1920,260);for(let r=0;r<6;r++)for(let i=0;i<24;i++)if((i+r)%2){ctx.fillStyle='rgba(0,0,0,.12)';ctx.fillRect(i*80+(r%2)*40,820+r*44,80,44)}};
counter=function(){const g=ctx.createLinearGradient(0,640,0,860);g.addColorStop(0,'#7a4a26');g.addColorStop(1,'#4a2a14');ctx.fillStyle=g;ctx.fillRect(320,680,1280,180);rr(300,640,1320,42,10,'#b8865a','#5a3a1a',3);for(let i=0;i<6;i++){ctx.strokeStyle='rgba(255,220,160,.15)';ctx.lineWidth=2;ctx.strokeRect(340+i*210,700,190,140)}
 ctx.save();const gg=ctx.createLinearGradient(0,520,0,640);gg.addColorStop(0,'rgba(220,240,255,.15)');gg.addColorStop(1,'rgba(220,240,255,.4)');ctx.fillStyle=gg;ctx.fillRect(320,520,1280,120);ctx.strokeStyle='rgba(255,255,255,.7)';ctx.lineWidth=3;ctx.strokeRect(320,520,1280,120);ctx.fillStyle='rgba(255,255,255,.35)';ctx.beginPath();ctx.moveTo(360,520);ctx.lineTo(460,520);ctx.lineTo(400,640);ctx.lineTo(300,640);ctx.fill();ctx.restore()};
// ---------- overlays ----------
function t3d(s,x,y,size,top,bot,o={}){ctx.save();ctx.font=`${size}px B`;ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineJoin='round';const d=Math.max(6,size*.08);ctx.shadowColor='rgba(0,0,0,.6)';ctx.shadowBlur=size*.3;ctx.shadowOffsetY=size*.12;ctx.strokeStyle='#0a0a14';ctx.lineWidth=size*.22;ctx.strokeText(s,x,y+d);ctx.shadowColor='transparent';
 for(let i=d;i>0;i-=2){ctx.fillStyle=o.side||'#7a3d00';ctx.fillText(s,x,y+i)}ctx.strokeStyle='#0a0a14';ctx.lineWidth=size*.12;ctx.strokeText(s,x,y);const g=ctx.createLinearGradient(0,y-size*.45,0,y+size*.45);g.addColorStop(0,top);g.addColorStop(.5,top);g.addColorStop(.52,bot);g.addColorStop(1,bot);ctx.fillStyle=g;ctx.fillText(s,x,y);
 ctx.globalCompositeOperation='lighter';const g2=ctx.createLinearGradient(0,y-size*.45,0,y);g2.addColorStop(0,'rgba(255,255,255,.5)');g2.addColorStop(1,'rgba(255,255,255,0)');ctx.fillStyle=g2;ctx.fillText(s,x,y);ctx.restore()}
const TOPIC2=['','SAY BONJOUR','LA BISE','THE BAGUETTE','RESPECT THE CHEESE','THE 2-HOUR LUNCH','THE STRIKE','SNAILS vs BALUT','NAPOLEON','THE EIFFEL TOWER','THE STATUE','THE TOURISTS'];
const RICON=['','👋','😘','🥖','🧀','🍽️','🪧','🐌','👑','🗼','🗽','📸'];
ruleSlam=function(t){for(const[s,n]of RULES){const d=t-s;if(d<-.4||d>2.0)continue;
  // tricolor wipe in/out
  const wi=P(t,s-.4,.4),wo=P(t,s+1.6,.4);ctx.save();ctx.translate(960,540);ctx.rotate(-.3);['#0055A4','#ffffff','#EF4135'].forEach((c,i)=>{const off=lerp(-2600,-1300,eIO(wi))+lerp(0,2600,eIO(wo));ctx.fillStyle=c;ctx.fillRect(off+i*620-1200,-1400,640,2800)});ctx.restore();
  if(d<0||d>1.7)continue;const k=eB(P(t,s,.3)),a=1-P(t,s+1.4,.3);ctx.save();ctx.globalAlpha=a;ctx.fillStyle='rgba(5,10,40,.55)';ctx.fillRect(0,0,1920,1080);ctx.restore();ctx.save();ctx.globalAlpha=a;
  ctx.translate(960,440);ctx.scale(k,k);t3d(`RULE #${n}`,0,0,180,'#fff8d0','#ffb300',{side:'#6b3a00'});ctx.restore();ctx.save();ctx.globalAlpha=a;const k2=eB(P(t,s+.15,.3));ctx.translate(960,600);ctx.scale(k2,k2);const tw_=tw(TOPIC2[n],76)+120;rr(-tw_/2,-56,tw_,112,56,'#0055A4','#fff',6);txt(TOPIC2[n],0,4,76,'#fff',{stroke:false});ctx.restore();
  ctx.save();ctx.globalAlpha=a;emo(RICON[n],960+Math.sin(t*3)*10,250,150*eB(P(t,s+.25,.35)),Math.sin(t*2)*.15);ctx.restore()}};
const DAYS2={r1:1,rb:1,r2:1,r3:2,r4:3,r5:4,r6:4,rn:5,r7:5,r8:6,r9:6,end:7};
hud=function(t){const sh=shotAt(t),r=ROOT[sh];const d=DAYS2[r];if(!d||sh==='end_ph'||sh==='end_ita')return;const n=ruleAt(t);ctx.save();ctx.shadowColor='rgba(0,0,0,.4)';ctx.shadowBlur=16;rr(26,22,500,104,26,'rgba(10,20,60,.78)','rgba(255,255,255,.8)',3);ctx.restore();
 ctx.save();ctx.beginPath();ctx.arc(80,74,32,0,7);ctx.clip();const im=IMG['flag_fra'];if(im)ctx.drawImage(im,40,42,96,64);ctx.restore();ctx.strokeStyle='#fff';ctx.lineWidth=3;ctx.beginPath();ctx.arc(80,74,32,0,7);ctx.stroke();
 txt(`DAY ${d} / 7`,135,52,30,'#fff',{align:'left',stroke:false});for(let i=0;i<11;i++){const on=i<n;ctx.fillStyle=on?['#0055A4','#ffffff','#EF4135'][i%3]:'rgba(255,255,255,.2)';ctx.beginPath();ctx.arc(146+i*34,94,on?12:9,0,7);ctx.fill();if(on){ctx.strokeStyle='#ffd54a';ctx.lineWidth=2;ctx.stroke()}}txt(`${n}/11`,520-40,94,24,'#ffd54a',{font:'X',stroke:false})};
quizFx=function(t){for(const Q_ of QUIZ){const a0=Q_.a0,a1=Q_.a1+1.7;if(t<a0||t>a1)continue;const q=P(t,a0,.2)*(1-P(t,a1-.3,.3));ctx.save();ctx.globalAlpha=q;const bg=ctx.createRadialGradient(960,500,100,960,500,1100);bg.addColorStop(0,'rgba(30,20,90,.85)');bg.addColorStop(1,'rgba(5,5,25,.95)');ctx.fillStyle=bg;ctx.fillRect(0,0,1920,1080);
  ctx.globalCompositeOperation='lighter';for(let i=0;i<16;i++){const a=i/16*Math.PI*2+t*.3;ctx.fillStyle='rgba(120,140,255,.05)';ctx.beginPath();ctx.moveTo(960,520);ctx.arc(960,520,1400,a,a+.1);ctx.fill()}ctx.globalCompositeOperation='source-over';
  ctx.translate(960,220);const k=eB(P(t,a0,.3));ctx.scale(k,k);t3d('🤔 QUIZ TIME!',0,-60,60,'#ffffff','#cfe3ff',{side:'#2a3a6b'});t3d(Q_.q.q,0,50,84,'#fff8d0','#ffb300');ctx.restore();
  const n=Q_.q.opts.length,rev=t>=Q_.a1;Q_.q.opts.forEach((o,i)=>{const x=960+(i-(n-1)/2)*480,y=560;const ok=i===Q_.q.ans;const kk=eB(P(t,a0+.25+i*.12,.25));ctx.save();ctx.globalAlpha=q*(rev&&!ok?.45:1);ctx.translate(x,y);const pul=rev&&ok?1.1+.04*Math.sin(t*12):1;ctx.scale(kk*pul,kk*pul);
   const g=ctx.createLinearGradient(0,-90,0,90);if(rev&&ok){g.addColorStop(0,'#5cf08a');g.addColorStop(1,'#11883a')}else{g.addColorStop(0,['#4f8bff','#ff5a7a','#ffb13a'][i]);g.addColorStop(1,['#1d3aa8','#a8143c','#b86a00'][i])}ctx.shadowColor=rev&&ok?'#5cf08a':'rgba(0,0,0,.5)';ctx.shadowBlur=rev&&ok?50:20;ctx.fillStyle=g;ctx.beginPath();ctx.roundRect(-210,-90,420,180,40);ctx.fill();ctx.shadowColor='transparent';ctx.strokeStyle='#fff';ctx.lineWidth=6;ctx.stroke();
   ctx.fillStyle='rgba(255,255,255,.25)';ctx.beginPath();ctx.roundRect(-196,-80,392,70,30);ctx.fill();txt(`${'ABC'[i]}`,-150,0,54,'rgba(255,255,255,.8)',{stroke:false});txt(o,20,4,76,'#fff',{sw:8});if(rev&&ok)emo('✅',190,-90,80);ctx.restore()});
  ctx.save();ctx.globalAlpha=q;if(!rev){const dur=Q_.a1-a0,el=t-a0,fr=cl(el/dur);ctx.lineWidth=16;ctx.strokeStyle='rgba(255,255,255,.2)';ctx.beginPath();ctx.arc(960,850,70,0,7);ctx.stroke();ctx.strokeStyle=fr>.66?'#ff4f4f':'#ffd54a';ctx.lineCap='round';ctx.beginPath();ctx.arc(960,850,70,-Math.PI/2,-Math.PI/2+Math.PI*2*(1-fr));ctx.stroke();txt(String(Math.max(1,3-Math.floor(fr*3))),960,854,80,'#fff',{sw:8});txt('Comment your answer! 👇',960,970,42,'#fff',{sw:6})}
  else t3d('CORRECT ANSWER!',960,850,70,'#d8ffe0','#22c55e',{side:'#0a4a1a'});ctx.restore()}};
// card helper (glass)
function glassCard(x,y,w,h,k,fn){if(k<=0)return;ctx.save();ctx.translate(x,y);ctx.scale(k,k);ctx.shadowColor='rgba(0,0,0,.45)';ctx.shadowBlur=40;ctx.shadowOffsetY=10;const g=ctx.createLinearGradient(0,-h/2,0,h/2);g.addColorStop(0,'rgba(20,40,110,.92)');g.addColorStop(1,'rgba(8,14,50,.94)');ctx.fillStyle=g;ctx.beginPath();ctx.roundRect(-w/2,-h/2,w,h,30);ctx.fill();ctx.shadowColor='transparent';
 ctx.strokeStyle='rgba(255,255,255,.75)';ctx.lineWidth=3;ctx.stroke();ctx.fillStyle='rgba(255,255,255,.08)';ctx.beginPath();ctx.roundRect(-w/2+8,-h/2+8,w-16,h*.4,24);ctx.fill();['#0055A4','#ffffff','#EF4135'].forEach((c,i)=>{ctx.fillStyle=c;ctx.fillRect(-w/2+30+i*40,-h/2,40,8)});fn();ctx.restore()}
// atmosphere
function grain(t){ctx.save();ctx.globalAlpha=.06;for(let i=0;i<260;i++){ctx.fillStyle=rnd(i+Math.floor(t*24)*.37)>.5?'#fff':'#000';ctx.fillRect(1920*rnd(i*3.7+Math.floor(t*24)),1080*rnd(i*7.3+Math.floor(t*24)),2,2)}ctx.restore()}
function vign(){const g=ctx.createRadialGradient(960,540,420,960,540,1150);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,20,.42)');ctx.fillStyle=g;ctx.fillRect(0,0,1920,1080)}
// ---------- new scenes: La Bise, Napoleon ----------
function sBise(t,sh){const ls=SH[sh];paris(t,{tod:'day',tx:1580,awn:1});const ks=gagT(sh,'kiss');const near=t>ks+.5&&t<ks+3?eIO(P(t,ks+.5,.5)):t>ks?1-eIO(P(t,ks+3,.5)):0;
 Pp(t,420,800,105);U(t,760,790,120,{look:'r'});F(t,lerp(1300,920,near),780,120,{look:'l'});
 if(near>.8){for(let i=0;i<5;i++){const ph=(t*.8+i/5)%1;ctx.save();ctx.globalAlpha=1-ph;emo('💋',880+Math.sin(i*2+t*3)*80,640-ph*200,46+ph*20);ctx.restore()}}
 const cn=gagL(sh,'count');if(cn){[['one',1],['two',2],['three',3],['four',4]].forEach(([w,n],i)=>{const tt=wt(cn,w);if(t>tt&&t<cn.end+2){const k=eB(P(t,tt,.25));ctx.save();ctx.translate(780+i*130,200);ctx.scale(k,k);ctx.beginPath();ctx.arc(0,0,52,0,7);ctx.fillStyle=n===4?'#EF4135':'#0055A4';ctx.fill();ctx.strokeStyle='#fff';ctx.lineWidth=5;ctx.stroke();txt('😘',0,-2,40,'#fff',{stroke:false});txt(String(n),34,34,30,'#ffd54a',{sw:5});ctx.restore()}})}
 const mn=gagT(sh,'mano');if(t>mn+1.5&&t<mn+6){glassCard(1480,300,560,230,eB(P(t,mn+1.5,.35)),()=>{txt('🇵🇭 MANO PO',0,-50,54,'#ffd54a',{stroke:false});txt('Hand to forehead = respect',0,20,32,'#fff',{font:'X',stroke:false});txt('🙇 🤲',0,78,50,'#fff',{stroke:false})})}
 bub(ls,t,{phl:[420,670,700],usa:[760,650,700],fra:[lerp(1300,920,near),640,700]})}
function napoleonStatue(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);const g=ctx.createLinearGradient(-120,0,120,0);g.addColorStop(0,'#5a6a72');g.addColorStop(.5,'#9aa8b0');g.addColorStop(1,'#4a5860');ctx.fillStyle=g;ctx.fillRect(-140,-140,280,140);ctx.fillRect(-170,-160,340,28);ctx.fillRect(-170,-12,340,20);txt('NAPOLÉON',0,-70,36,'#e8e0c8',{stroke:false});
 ctx.fillStyle='#4a5a62';ctx.beginPath();ctx.arc(0,-260,100,0,7);ctx.fill();ctx.fillStyle='#2a3238';ctx.beginPath();ctx.moveTo(-150,-330);ctx.quadraticCurveTo(0,-460,150,-330);ctx.quadraticCurveTo(0,-370,-150,-330);ctx.fill();ctx.restore()}
function sNapo(t,sh){const ls=SH[sh];skyHQ('day',t);haussHQ(0,760,700,420,t,{col:'#efe2c6'});haussHQ(1240,760,680,420,t,{col:'#ece0c4'});ctx.fillStyle='#e8dcbf';ctx.fillRect(700,330,540,430);ctx.fillStyle='#d6c7a6';for(let i=0;i<6;i++)ctx.fillRect(730+i*88,400,40,360);ctx.fillStyle='#c9a64a';ctx.beginPath();ctx.arc(970,300,150,Math.PI,0);ctx.fill();ctx.save();ctx.globalCompositeOperation='lighter';spotX(970,240,200,'#ffe28a');ctx.restore();
 cobbles(760);napoleonStatue(1450,800,.9);U(t,520,800,115);Pp(t,840,820,100);F(t,1150,800,115,{look:'l'});
 const ht=gagL(sh,'height');if(ht&&t>wt(ht,'five')){const k=eB(P(t,wt(ht,'five'),.35));glassCard(960,330,760,300,k,()=>{txt('📏 NAPOLEON: ~1.70 m (5\'7")',0,-80,46,'#ffd54a',{stroke:false});txt('Average height for his time ✅',0,-10,38,'#fff',{font:'X',stroke:false});const tb=wt(ht,'British');if(t>tb)txt('Myth: British cartoons 🇬🇧 + French inches 📐',0,60,32,'#cfe3ff',{font:'X',stroke:false})})}
 bub(ls,t,{usa:[520,660,700],phl:[840,680,700],fra:[1150,660,700]})}
// ---------- dispatcher + render ----------
const _frScene0=frScene;frScene=function(t,sh,r){if(r==='rb')return sBise(t,sh);if(r==='rn')return sNapo(t,sh);return _frScene0(t,sh,r)};
{const ks=gagT('rb_bise','kiss');E('pop',ks+.6);E('pop',ks+.9);E('pop',ks+1.2);const mn=gagT('rb_bise','mano');E('ding',mn+1.5,.6);window.EVENTS=EVS}
render=function(t){T_NOW=t;ctx.save();const sh=shotAt(t),r=ROOT[sh];ctx.clearRect(0,0,W,H);const l=curLine(t);let shx=0,shy=0;if(l&&l.spk!=='n'&&/[A-Z]{4,}.*[!?]$/.test(l.text)&&t<l.start+.35){shx=Math.sin(t*95)*7;shy=Math.cos(t*80)*5}
 const cam=camAt(t,sh);const pu=punchAt(t);let z=cam.z,cx=cam.x,cy=cam.y;if(pu){const pk=Math.exp(-pu.k*3)*eB(P(pu.k,0,.18));z*=1+.14*pk;if(pu.k<.3){shx+=Math.sin(t*120)*10;shy+=Math.cos(t*97)*8}}
 const hw=960/z,hh=540/z;cx=cl(cx,hw,1920-hw);cy=cl(cy,hh,1080-hh);ctx.translate(960+shx,540+shy);ctx.scale(z,z);ctx.translate(-cx,-cy);frScene(t,sh,r);ctx.restore();
 vign();hud(t);if(pu)punchFx(t,pu);quizFx(t);ruleSlam(t);if(r==='cold')rewindFx(t);window.CAPY=H*.9;captions(t);grain(t);
 // transition: tricolor wipe between non-rule sections
 const i=SHORD.indexOf(sh),s0=SHS[sh].s;if(i>0&&ROOT[sh]!==ROOT[SHORD[i-1]]&&!SH[sh].some(z=>z.rnd)&&t-s0<.45){const q=P(t,s0,.45);ctx.save();ctx.translate(960,540);ctx.rotate(-.3);['#0055A4','#ffffff','#EF4135'].forEach((c,k)=>{ctx.fillStyle=c;ctx.fillRect(lerp(-1300,2600,eIO(q))+k*400-1200,-1400,420,2800)});ctx.restore()}
 const fi=1-P(t,0,.5),fo=P(t,TL.end-2.2,2);if(fi>0||fo>0){ctx.fillStyle=`rgba(0,0,0,${Math.max(fi,fo)})`;ctx.fillRect(0,0,W,H)}};
window.render=render;

// ---------- 9:16 hooks (used by bday_v.js) ----------
window.VSCENE=(t,sh,r)=>{T_NOW=t;frScene(t,sh,r)};
window.VHEAD=['USA & PHILIPPINES','VISIT FRANCE 🇫🇷'];
window.VLABELF=(t,sh,r)=>{const d=DAYS2[r];if(!d||sh==='end_ph'||sh==='end_ita')return r==='end'?'🇵🇭 FRANCE VISITS MANILA':'';const n=ruleAt(t);return n?`RULE #${n}: ${TOPIC2[n]} · DAY ${d}/7`:`DAY ${d}/7`};
window.VOVERLAY=(t)=>{quizFx(t);ruleSlam(t)};
