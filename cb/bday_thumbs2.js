// ===== v3: painted backyard style =====
function catenary(x0,y0,x1,y1,sag,k){const x=lerp(x0,x1,k);return[x,lerp(y0,y1,k)+sag*4*k*(1-k)]}
function bulbs(x0,y0,x1,y1,sag,n,s=1){ctx.strokeStyle='rgba(20,15,10,.8)';ctx.lineWidth=3*s;ctx.beginPath();for(let i=0;i<=40;i++){const[x,y]=catenary(x0,y0,x1,y1,sag,i/40);i?ctx.lineTo(x,y):ctx.moveTo(x,y)}ctx.stroke();
 for(let i=1;i<n;i++){const[x,y]=catenary(x0,y0,x1,y1,sag,i/n);ctx.save();ctx.globalCompositeOperation='lighter';spot(x,y+8*s,60*s,'255,190,90',.55);ctx.restore();ctx.fillStyle='#fff3c4';ctx.beginPath();ctx.ellipse(x,y+10*s,7*s,10*s,0,0,7);ctx.fill()}}
function bokeh(n,seed,area,a=.35){ctx.save();ctx.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const[x0,y0,x1,y1]=area;const x=x0+(x1-x0)*rnd(seed+i*3.3),y=y0+(y1-y0)*rnd(seed+i*7.7),r=10+40*rnd(seed+i*1.9);spot(x,y,r,['255,200,110','255,150,90','255,230,170'][i%3],a*rnd(i+seed))}ctx.restore()}
function chair(x,y,s,face=1){ctx.save();ctx.translate(x,y);ctx.scale(s*face,s);ctx.fillStyle='#7a4a26';ctx.strokeStyle='#2a160a';ctx.lineWidth=4;ctx.beginPath();ctx.rect(-40,-150,12,150);ctx.rect(28,-150,12,150);ctx.fill();ctx.stroke();for(let k=0;k<3;k++){ctx.beginPath();ctx.rect(-40,-150+k*28,80,12);ctx.fill();ctx.stroke()}
 ctx.fillStyle='#8b5a30';ctx.beginPath();ctx.moveTo(-46,0);ctx.lineTo(46,0);ctx.lineTo(56,18);ctx.lineTo(-36,18);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#5a361a';ctx.fillRect(-40,18,10,80);ctx.fillRect(40,18,10,80);ctx.restore()}
function plate(x,y,s){ctx.fillStyle='#f4f1ea';ctx.beginPath();ctx.ellipse(x,y,46*s,16*s,0,0,7);ctx.fill();ctx.strokeStyle='rgba(0,0,0,.2)';ctx.lineWidth=2;ctx.stroke();ctx.fillStyle='#e2ddd2';ctx.beginPath();ctx.ellipse(x,y,28*s,9*s,0,0,7);ctx.fill()}
function yard(o){const{W:Ww,H:Hh}={W,H};
 let g=ctx.createLinearGradient(0,0,0,H*.62);g.addColorStop(0,'#0c1640');g.addColorStop(.55,'#3a2a6e');g.addColorStop(1,'#ff9a6b');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
 for(let i=0;i<60;i++){ctx.fillStyle=`rgba(255,255,255,${.3+.5*rnd(i)})`;ctx.beginPath();ctx.arc(W*rnd(i*3.1),H*.3*rnd(i*5.3),1.8,0,7);ctx.fill()}
 ctx.fillStyle='#1a1430';for(let i=0;i<14;i++){const x=i*W/13,r=W*.06+W*.04*rnd(i*2);ctx.beginPath();ctx.arc(x,H*.36,r,0,7);ctx.fill()}
 // fence
 const fy0=H*(o.fy||.3),fy1=H*.64;for(let x=-10;x<W;x+=W*.034){const h=(fy1-fy0)*(.96+.04*rnd(x));g=ctx.createLinearGradient(0,fy1-h,0,fy1);g.addColorStop(0,'#8a5630');g.addColorStop(1,'#4a2a14');ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(x,fy1);ctx.lineTo(x,fy1-h+14);ctx.lineTo(x+W*.016,fy1-h);ctx.lineTo(x+W*.032,fy1-h+14);ctx.lineTo(x+W*.032,fy1);ctx.fill();ctx.strokeStyle='rgba(30,15,5,.7)';ctx.lineWidth=3;ctx.stroke()}
 ctx.fillStyle='#5a361a';ctx.fillRect(0,fy0+(fy1-fy0)*.22,W,H*.014);ctx.fillRect(0,fy0+(fy1-fy0)*.75,W,H*.014);
 // warm wash on fence
 ctx.save();ctx.globalCompositeOperation='lighter';spot(W*.55,H*.4,W*.5,'255,150,70',.25);ctx.restore();
 // ground
 g=ctx.createLinearGradient(0,fy1,0,H);g.addColorStop(0,'#3d5a2a');g.addColorStop(1,'#1c2a14');ctx.fillStyle=g;ctx.fillRect(0,fy1,W,H-fy1);ctx.save();ctx.globalCompositeOperation='lighter';spot(W*.5,H*.8,W*.6,'255,160,80',.22);ctx.restore();
 if(o.gate)gate(...o.gate,o);
 // lights
 const s=W/1920;bulbs(-20,H*.05,W*.55,H*.03,H*.18,14,s);bulbs(W*.4,H*.02,W+20,H*.1,H*.16,14,s);bulbs(-20,H*.2,W+20,H*.16,H*.12,22,s);
 bokeh(26,3,[0,0,W,H*.5],.45)}
function gate(gx,gy,gw,gh,o){// opening in fence with warm light + silhouette
 ctx.fillStyle='#2a160a';ctx.fillRect(gx-14,gy-14,gw+28,gh+14);let g=ctx.createRadialGradient(gx+gw/2,gy+gh*.6,10,gx+gw/2,gy+gh*.6,gh);g.addColorStop(0,'#fff4c8');g.addColorStop(.5,'#ffb04a');g.addColorStop(1,'#a8501a');ctx.fillStyle=g;ctx.fillRect(gx,gy,gw,gh);
 ctx.save();ctx.globalCompositeOperation='lighter';spot(gx+gw/2,gy+gh*.65,gh*1.1,'255,190,90',.7);ctx.restore();
 // open door
 ctx.fillStyle='#7a4a26';ctx.strokeStyle='#2a160a';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(gx+gw,gy);ctx.lineTo(gx+gw+gw*.55,gy+gh*.08);ctx.lineTo(gx+gw+gw*.55,gy+gh*.98);ctx.lineTo(gx+gw,gy+gh);ctx.closePath();ctx.fill();ctx.stroke();for(let k=1;k<4;k++){ctx.beginPath();ctx.moveTo(gx+gw+gw*.55*k/4,gy+gh*.02*k);ctx.lineTo(gx+gw+gw*.55*k/4,gy+gh*(1-.005*k));ctx.stroke()}
 // light spill on ground
 g=ctx.createLinearGradient(0,gy+gh,0,gy+gh+H*.3);g.addColorStop(0,'rgba(255,190,90,.55)');g.addColorStop(1,'rgba(255,190,90,0)');ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(gx,gy+gh);ctx.lineTo(gx+gw,gy+gh);ctx.lineTo(gx+gw*1.8,H);ctx.lineTo(gx-gw*.6,H);ctx.fill();
 const r=gw*.32,sx=gx+gw/2,sy=gy+gh-r*1.02;ctx.save();ctx.shadowColor='#ffcf6a';ctx.shadowBlur=r*.5;ctx.fillStyle='#0a0705';ctx.beginPath();ctx.arc(sx,sy,r,0,7);ctx.fill();ctx.restore();
 if(o.gift!==false){const bw=r*.7;rr(sx+r*.9,gy+gh-bw,bw,bw,6,'#e8102e','#000',3);ctx.fillStyle='#ffd54a';ctx.fillRect(sx+r*.9+bw*.42,gy+gh-bw,bw*.16,bw);ctx.fillRect(sx+r*.9,gy+gh-bw*.58,bw,bw*.16)}
 txt('?',sx,sy-r*1.75,r*1.5,'#ffd54a',{sw:r*.16,glow:'#ffd54a'})}
function longTable(o){// perspective
 const vx=W*(o.vx??.52),vy=H*.6;const fl=W*(o.fl??.18),fr=W*(o.fr??.9),fy=H*1.05,bl=lerp(fl,vx,.72),br=lerp(fr,vx,.72),by=lerp(fy,vy,.72);
 const P_=(u,v)=>[lerp(lerp(fl,bl,v),lerp(fr,br,v),u),lerp(fy,by,v)];
 // chairs left/right
 for(let i=5;i>=0;i--){const v=i/6+.06,s=lerp(1.15,.42,v)*W/1920;const[lx,ly]=P_(-.04,v),[rx,ry]=P_(1.04,v);chair(lx-40*s,ly+10*s,s,1);chair(rx+40*s,ry+10*s,s,-1)}
 ctx.fillStyle='#f6eedc';ctx.beginPath();ctx.moveTo(fl,fy);ctx.lineTo(bl,by);ctx.lineTo(br,by);ctx.lineTo(fr,fy);ctx.closePath();ctx.fill();
 let g=ctx.createLinearGradient(0,by,0,fy);g.addColorStop(0,'rgba(120,60,30,.35)');g.addColorStop(1,'rgba(255,220,170,0)');ctx.fillStyle=g;ctx.fill();
 ctx.fillStyle='#d9cdb4';ctx.beginPath();ctx.moveTo(bl,by);ctx.lineTo(br,by);ctx.lineTo(br,by+H*.03);ctx.lineTo(bl,by+H*.03);ctx.fill();
 for(let i=0;i<6;i++){const v=i/6+.08,s=lerp(1.2,.45,v)*W/1920;plate(...P_(.18,v),s);plate(...P_(.82,v),s);const[cx,cy]=P_(.5,v);if(i%2){ctx.fillStyle='rgba(255,220,150,.9)';ctx.fillRect(cx-4*s,cy-40*s,8*s,30*s);ctx.save();ctx.globalCompositeOperation='lighter';spot(cx,cy-46*s,40*s,'255,190,90',.8);ctx.restore()}}
 return P_}
function cake128(x,y,s,lit=1){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#fff';ctx.beginPath();ctx.ellipse(0,0,140,34,0,0,7);ctx.fill();
 [[0,-10,115,90,'#ff9ab8'],[0,-100,80,70,'#fff0f5']].forEach(([cx,cy,w,h,c])=>{ctx.fillStyle=c;ctx.beginPath();ctx.ellipse(cx,cy,w,w*.28,0,0,Math.PI);ctx.lineTo(cx-w,cy-h);ctx.ellipse(cx,cy-h,w,w*.28,0,Math.PI,0,true);ctx.closePath();ctx.fill();ctx.strokeStyle='#8a3a4a';ctx.lineWidth=4;ctx.stroke();ctx.fillStyle='#fff8fb';ctx.beginPath();ctx.ellipse(cx,cy-h,w,w*.28,0,0,7);ctx.fill();ctx.stroke()});
 txt('128',0,-215,92,'#ffd54a',{sw:12});for(let i=0;i<5;i++){const cx=-50+i*25;ctx.fillStyle=['#4fc3ff','#ffd54a','#ff4f7b','#7cff6b','#b07cff'][i];ctx.fillRect(cx-5,-200,10,30);if(lit){ctx.save();ctx.globalCompositeOperation='lighter';spot(cx,-212,30,'255,200,80',.9);ctx.restore();ctx.fillStyle='#fff3b0';ctx.beginPath();ctx.ellipse(cx,-210,5,10,0,0,7);ctx.fill()}}ctx.restore()}
function balloonsC(x,y,s){const cols=['#e8102e','#ffd54a','#2b6cff','#ff6bb5','#ffffff','#7cff6b'];[[0,0],[-70,40],[70,30],[-30,-60],[40,-70],[0,90]].forEach(([dx,dy],i)=>{const bx=x+dx*s,by=y+dy*s,r=52*s;ctx.strokeStyle='rgba(255,255,255,.5)';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(bx,by+r);ctx.quadraticCurveTo(bx+10,by+r*3,x,y+300*s);ctx.stroke();const g=ctx.createRadialGradient(bx-r*.35,by-r*.4,r*.1,bx,by,r);g.addColorStop(0,'#fff');g.addColorStop(.25,cols[i]);g.addColorStop(1,hexA(cols[i],.85));ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(bx,by,r*.88,r,0,0,7);ctx.fill()})}
// --- big glossy-eyed countryball ---
function bigBall(code,cx,cy,R,e={}){const im=IMG['flag_'+code];ctx.save();ctx.shadowColor=e.glow||'rgba(255,200,120,.8)';ctx.shadowBlur=R*.25;ctx.fillStyle='#000';ctx.beginPath();ctx.arc(cx,cy,R*1.03,0,7);ctx.fill();ctx.restore();
 ctx.save();ctx.beginPath();ctx.arc(cx,cy,R,0,7);ctx.clip();if(im){const h=R*2,w=h*1.5;ctx.drawImage(im,cx-R*1.15,cy-R,w,h)}
 let g=ctx.createRadialGradient(cx-R*.35,cy-R*.45,R*.05,cx,cy,R*1.05);g.addColorStop(0,'rgba(255,255,255,.45)');g.addColorStop(.35,'rgba(255,255,255,.05)');g.addColorStop(.8,'rgba(0,0,30,.15)');g.addColorStop(1,'rgba(0,0,30,.55)');ctx.fillStyle=g;ctx.fillRect(cx-R,cy-R,R*2,R*2);
 g=ctx.createRadialGradient(cx+R*.8,cy+R*.2,0,cx+R*.8,cy+R*.2,R*.8);g.addColorStop(0,'rgba(255,180,90,.35)');g.addColorStop(1,'rgba(255,180,90,0)');ctx.fillStyle=g;ctx.fillRect(cx-R,cy-R,R*2,R*2);ctx.restore();
 ctx.lineWidth=R*.035;ctx.strokeStyle='#0b0b10';ctx.beginPath();ctx.arc(cx,cy,R,0,7);ctx.stroke();
 const ey=cy-R*.04,ex=R*.31,rx=R*.2,ry=R*.25,lk=e.look||0;
 if(e.blush){ctx.fillStyle='rgba(255,90,130,.45)';[-1,1].forEach(d=>{ctx.beginPath();ctx.ellipse(cx+d*R*.56,cy+R*.26,R*.13,R*.07,0,0,7);ctx.fill()})}
 [-1,1].forEach(d=>{const x=cx+d*ex;ctx.save();ctx.beginPath();ctx.ellipse(x,ey,rx,ry,0,0,7);ctx.fillStyle='#fff';ctx.fill();ctx.clip();
  const ix=x+lk*rx*.35,iy=ey+ry*(e.happy?.0:.12),ir=rx*.82;g=ctx.createLinearGradient(0,iy-ir,0,iy+ir);g.addColorStop(0,'#0a0a14');g.addColorStop(.6,'#1d2c5a');g.addColorStop(1,'#5aa8ff');ctx.fillStyle=g;ctx.beginPath();ctx.arc(ix,iy,ir,0,7);ctx.fill();ctx.fillStyle='#000';ctx.beginPath();ctx.arc(ix,iy,ir*.45,0,7);ctx.fill();
  if(e.tears){ctx.fillStyle='rgba(120,200,255,.55)';ctx.beginPath();ctx.ellipse(x,ey+ry*.95,rx*1.2,ry*.38,0,0,7);ctx.fill()}
  ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(ix-ir*.38,iy-ir*.38,ir*.36,0,7);ctx.fill();ctx.beginPath();ctx.arc(ix+ir*.4,iy+ir*.35,ir*.16,0,7);ctx.fill();ctx.beginPath();ctx.arc(ix+ir*.05,iy-ir*.62,ir*.09,0,7);ctx.fill();
  if(e.sad){ctx.fillStyle='#0b0b10';ctx.beginPath();ctx.moveTo(x-rx*1.3,ey-ry*1.2);ctx.lineTo(x+rx*1.3,ey-ry*1.2);ctx.lineTo(x+rx*1.3,ey-ry*(d<0?.55:.95));ctx.lineTo(x-rx*1.3,ey-ry*(d<0?.95:.55));ctx.fill()}
  if(e.happy){ctx.fillStyle='#0b0b10';ctx.fillRect(x-rx*1.3,ey+ry*.55,rx*2.6,ry)}
  if(e.angry){ctx.fillStyle='#0b0b10';ctx.beginPath();ctx.moveTo(x-rx*1.3,ey-ry*1.2);ctx.lineTo(x+rx*1.3,ey-ry*1.2);ctx.lineTo(x+rx*1.3,ey-ry*(d<0?.2:.8));ctx.lineTo(x-rx*1.3,ey-ry*(d<0?.8:.2));ctx.fill()}
  ctx.restore();ctx.lineWidth=R*.03;ctx.strokeStyle='#0b0b10';ctx.beginPath();ctx.ellipse(x,ey,rx,ry,0,0,7);ctx.stroke();
  // brows
  ctx.lineCap='round';ctx.lineWidth=R*.05;ctx.beginPath();if(e.sad){ctx.moveTo(x-d*rx*-.9,ey-ry*1.25);ctx.quadraticCurveTo(x,ey-ry*1.45,x+d*rx*1.0,ey-ry*1.0)}else if(e.angry){ctx.moveTo(x-d*rx*-1,ey-ry*1.05);ctx.lineTo(x+d*rx*1.0,ey-ry*1.45)}else{ctx.moveTo(x-rx*.8,ey-ry*1.3);ctx.quadraticCurveTo(x,ey-ry*1.55,x+rx*.8,ey-ry*1.3)}ctx.stroke()});
 // mouth
 ctx.lineWidth=R*.035;ctx.strokeStyle='#0b0b10';ctx.lineCap='round';ctx.beginPath();if(e.happy){ctx.fillStyle='#3a0d12';ctx.moveTo(cx-R*.18,cy+R*.3);ctx.quadraticCurveTo(cx,cy+R*.62,cx+R*.18,cy+R*.3);ctx.closePath();ctx.fill();ctx.stroke()}else if(e.shock){ctx.fillStyle='#3a0d12';ctx.ellipse(cx,cy+R*.45,R*.12,R*.16,0,0,7);ctx.fill();ctx.stroke()}else if(e.angry){ctx.moveTo(cx-R*.14,cy+R*.42);ctx.quadraticCurveTo(cx,cy+R*.32,cx+R*.14,cy+R*.42);ctx.stroke()}else{ctx.moveTo(cx-R*.13,cy+R*.42);ctx.bezierCurveTo(cx-R*.06,cy+R*.33,cx+R*.02,cy+R*.4,cx+R*.13,cy+R*.36);ctx.stroke()}
 if(e.tears)[-1,1].forEach(d=>{const x0=cx+d*ex+d*rx*.25,y0=ey+ry*.9,w=R*.05,L=R*(.5+.15*(d+1));g=ctx.createLinearGradient(0,y0,0,y0+L);g.addColorStop(0,'rgba(150,220,255,.95)');g.addColorStop(1,'rgba(70,170,255,.9)');ctx.fillStyle=g;ctx.strokeStyle='rgba(10,40,90,.8)';ctx.lineWidth=R*.012;ctx.beginPath();ctx.moveTo(x0-w,y0);ctx.quadraticCurveTo(x0-w*1.3,y0+L*.6,x0-w*.8,y0+L);ctx.arc(x0,y0+L,w*.85,Math.PI,0,true);ctx.quadraticCurveTo(x0+w*1.3,y0+L*.6,x0+w,y0);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#fff';ctx.globalAlpha=.7;ctx.beginPath();ctx.ellipse(x0-w*.3,y0+L*.4,w*.2,L*.15,0,0,7);ctx.fill();ctx.globalAlpha=1})
 if(e.hat)partyHat(cx+R*.25,cy-R*.02,R,'#2bb3a0',.35)}
function bigText(lines,x,y,o={}){let yy=y;lines.forEach(([s,size,col,emoji])=>{sT(s,x+(o.align==='left'?tw(s,size)/2:0),yy,size,col);if(emoji)emo(emoji,x+(o.align==='left'?tw(s,size):tw(s,size)/2)+size*.7,yy,size*.95);yy+=size*1.02})}
function v3A(){const v=V;yard({gate:v?[W*.07,H*.42,W*.36,H*.22]:[W*.06,H*.3,W*.17,H*.34]});const P_=longTable({vx:v?.6:.5,fl:v?.0:.22,fr:v?1.05:.86});
 balloonsC(v?W*.86:W*.6,v?H*.43:H*.3,v?.8:.9);
 const R=v?W*.36:H*.36,cx=v?W*.56:W*.77,cy=v?H*.72:H*.58;cake128(v?W*.2:W*.5,v?H*.9:H*.93,v?.85:1.05);bigBall('phl',cx,cy,R,{sad:true,tears:true,blush:true,hat:true,look:-.4});
 if(v)bigText([['ONLY ONE',150,'#fff'],['CAME',190,['#fff6b0','#ffc400'],'🥺']],W*.06,H*.08,{align:'left'});else bigText([['ONLY ONE',170,'#fff'],['CAME',200,['#fff6b0','#ffc400'],'🥺']],W*.035,H*.12,{align:'left'});vignette(.35)}
function v3B(){const v=V;yard({fy:.28});longTable({vx:v?.5:.42,fl:v?0:.08,fr:v?1:.7});balloonsC(v?W*.16:W*.1,v?H*.4:H*.3,.8);
 const R=v?W*.34:H*.34,cx=v?W*.5:W*.77,cy=v?H*.7:H*.6;bigBall('phl',cx,cy,R,{angry:true,hat:true,look:-.3});
 // flying declined notifications
 const ex=[['fra','On strike 🪧'],['aus','Spider stole my car 🕷️'],['esp','Siesta 😴'],['rus','Too hot 🥵'],['pol','Cannot into space 🚀']];
 ex.forEach(([c,s],i)=>{const x=v?W*.5:W*.36,y=v?H*(.3+i*.075):H*(.42+i*.12);const sz=v?34:46,w=tw(s,sz,'X')+150;ctx.save();ctx.translate(x+(i%2?40:-40),y);ctx.rotate((i%2?1:-1)*.04);ctx.shadowColor='rgba(0,0,0,.5)';ctx.shadowBlur=20;rr(-w/2,-sz*.95,w,sz*1.9,22,'#fff');ctx.shadowBlur=0;ctx.save();ctx.beginPath();ctx.arc(-w/2+50,0,sz*.75,0,7);ctx.clip();const im=IMG['flag_'+c];if(im)ctx.drawImage(im,-w/2+50-sz*1.1,-sz*.75,sz*2.2,sz*1.5);ctx.restore();txt(s,-w/2+100,2,sz,'#111',{align:'left',font:'X',stroke:false});ctx.restore();stampT('DECLINED',x+w/2-60+(i%2?40:-40),y-sz*.6,sz*.55,.15)});
 if(v)bigText([['EVERYONE',130,'#fff'],['SAID NO',150,['#ff8a8a','#ff2b2b'],'😭']],W*.06,H*.07,{align:'left'});else bigText([['EVERYONE',150,'#fff'],['SAID NO',170,['#ff8a8a','#ff2b2b'],'😭']],W*.035,H*.12,{align:'left'});vignette(.35)}
function v3C(){const v=V;yard({gate:v?[W*.4,H*.36,W*.5,H*.27]:[W*.55,H*.24,W*.26,H*.42],fy:.24});
 balloonsC(v?W*.15:W*.92,v?H*.42:H*.32,.8);
 const R=v?W*.34:H*.34,cx=v?W*.36:W*.27,cy=v?H*.76:H*.64;bigBall('phl',cx,cy,R,{happy:true,tears:true,blush:true,hat:true,look:.6,glow:'rgba(255,220,140,.9)'});
 if(v){arrow(W*.55,H*.66,W*.62,H*.56,26,'#ff2b2b');bigText([['WHO',170,['#fff6b0','#ffc400']],['CAME?!',170,'#fff','👀']],W*.06,H*.07,{align:'left'})}
 else{arrow(W*.45,H*.52,W*.6,H*.6,30,'#ff2b2b');bigText([['ONLY ONE',130,'#fff'],['SHOWED UP',130,['#fff6b0','#ffc400'],'👀']],W*.035,H*.1,{align:'left'})}vignette(.3)}
const _r2=render;render=function(t){const k=Q.get('s');const f={A3:v3A,B3:v3B,C3:v3C}[k];if(f){ctx.save();f();ctx.restore();return}_r2(t)};window.render=render;
