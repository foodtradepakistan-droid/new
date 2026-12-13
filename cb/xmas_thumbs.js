function bgFit(fn){const s=Math.max(W/1920,H/1080);ctx.save();ctx.translate((W-1920*s)/2,(H-1080*s)/2);ctx.scale(s,s);fn();ctx.restore()}
function streetBG(t){skyG('#081040','#3a2a6e',760);starsN(90);houses(t,800);ground(800,'#2e2a40','#15131f');xLights(20,t,50);bokeh(30,5,[0,0,1920,700],.5)}
function beachBG(t){skyG('#2f9ae8','#bfe8ff',600);ctx.save();ctx.globalCompositeOperation='lighter';spotX(1600,170,380,'#fff3b0');ctx.restore();ctx.fillStyle='#fff3b0';ctx.beginPath();ctx.arc(1600,170,90,0,7);ctx.fill();ctx.fillStyle='#19b0c8';ctx.fillRect(0,560,1920,150);ground(700,'#f6dca0','#e0b060')}
function xA(){bgFit(()=>streetBG(3));const v=V;const R=v?W*.36:H*.36;const px=v?W*.62:W*.73,py=v?H*.6:H*.56;
 bigBall('phl',px,py,R,{happy:true,blush:true,look:-.3,glow:'rgba(255,220,120,.9)'});santaHat(px,py,R,-.15);
 const ux=v?W*.3:W*.36,uy=v?H*.82:H*.8,ur=R*.6;bigBall('usa',ux,uy,ur,{sad:true,tears:true,look:.4,glow:'rgba(120,180,255,.8)'});santaHat(ux,uy,ur,.3);emo('😵',ux+ur*.9,uy-ur*.9,ur*.5);
 if(v)bigText([['128 DAYS',150,['#fff6b0','#ffc400']],['OF CHRISTMAS?!',100,'#fff','😱']],W*.05,H*.08,{align:'left'});else bigText([['128 DAYS',170,['#fff6b0','#ffc400']],['OF CHRISTMAS',120,'#fff','😱']],W*.03,H*.13,{align:'left'});vignette(.3)}
function xB(){bgFit(()=>{beachBG(3);parol(1250,330,1.2,3,'#ffd54a');xtree(1720,780,.9,3)});const v=V;const R=v?W*.34:H*.36;const ux=v?W*.5:W*.3,uy=v?H*.66:H*.6;
 bigBall('usa',ux,uy,R,{angry:true,look:.3});emo('🕶️',ux,uy-R*1.05,R*.5,-.15);
 const px=v?W*.8:W*.72,py=v?H*.86:H*.78,pr=R*.55;bigBall('phl',px,py,pr,{happy:true,blush:true,look:-.6});santaHat(px,py,pr,-.2);
 rr(v?W*.62:W*.84,v?H*.3:H*.08,v?W*.34:W*.14,v?H*.06:H*.12,20,'#fff','#e8102e',6);txt('34°C ☀️',v?W*.79:W*.91,v?H*.33:H*.14,v?60:54,'#e8102e',{stroke:false});
 if(v)bigText([['CHRISTMAS',140,'#fff'],['IN SEPTEMBER?!',100,['#ff8a8a','#ff2b2b'],'🎄']],W*.05,H*.08,{align:'left'});else bigText([['CHRISTMAS IN',130,'#fff'],['SEPTEMBER?!',150,['#ff8a8a','#ff2b2b'],'🎄']],W*.03,H*.12,{align:'left'});vignette(.25)}
function xC(){bgFit(()=>{skyG('#1a0f3d','#3a1a5e');xLights(20,3,60);xtree(1650,900,1.4,3);ground(880,'#5a3a20','#2a1a0a');for(let i=0;i<30;i++){ball('kid',80+(i%15)*110,960-Math.floor(i/15)*70,40,{mood:'happy',shadow:false},0)}});
 const v=V;const R=v?W*.36:H*.37;const ux=v?W*.5:W*.66,uy=v?H*.6:H*.53;bigBall('usa',ux,uy,R,{sad:true,tears:true,look:-.2});santaHat(ux,uy,R,.2);
 // energy bar
 const bx=v?W*.1:W*.04,by=v?H*.82:H*.82,bw=v?W*.8:W*.38;rr(bx,by,bw,v?110:100,26,'rgba(10,10,30,.9)','#fff',6);txt('CHRISTMAS ENERGY',bx+bw/2,by+(v?32:28),v?34:32,'#fff',{font:'X',stroke:false});rr(bx+20,by+(v?56:52),bw-40,36,14,'#333');rr(bx+20,by+(v?56:52),36,36,14,'#ff2b2b');txt('0%',bx+bw-60,by+(v?74:70),34,'#ff4f4f',{sw:6});
 if(v)bigText([['USA VS',130,'#fff'],['FILIPINO',130,['#fff6b0','#ffc400']],['CHRISTMAS',130,['#fff6b0','#ffc400'],'😭']],W*.05,H*.06,{align:'left'});else bigText([['USA VS',130,'#fff'],['FILIPINO',140,['#fff6b0','#ffc400']],['CHRISTMAS',140,['#fff6b0','#ffc400'],'😭']],W*.03,H*.12,{align:'left'});vignette(.3)}
const _rx=render;render=function(t){const k=Q.get('s');const f={XA:xA,XB:xB,XC:xC}[k];if(f){ctx.save();ctx.clearRect(0,0,W,H);f();ctx.restore();return}_rx(t)};window.render=render;
// ===== v2: 3D glossy + glare =====
function gloss(cx,cy,R,rim='#ffd27a'){ctx.save();ctx.beginPath();ctx.arc(cx,cy,R,0,7);ctx.clip();
 let g=ctx.createRadialGradient(cx-R*.42,cy-R*.55,0,cx-R*.42,cy-R*.55,R*.5);g.addColorStop(0,'rgba(255,255,255,.85)');g.addColorStop(.35,'rgba(255,255,255,.35)');g.addColorStop(1,'rgba(255,255,255,0)');ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(cx-R*.38,cy-R*.52,R*.42,R*.26,-.5,0,7);ctx.fill();
 ctx.globalCompositeOperation='lighter';g=ctx.createRadialGradient(cx,cy,R*.78,cx,cy,R*1.02);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,hexA(rim,.75));ctx.fillStyle=g;ctx.beginPath();ctx.arc(cx+R*.12,cy+R*.05,R,0,7);ctx.fill();
 g=ctx.createLinearGradient(0,cy+R*.5,0,cy+R);g.addColorStop(0,'rgba(120,180,255,0)');g.addColorStop(1,'rgba(120,180,255,.35)');ctx.fillStyle=g;ctx.fillRect(cx-R,cy,R*2,R);ctx.restore();
 ctx.save();ctx.globalCompositeOperation='lighter';sparkle(cx-R*.55,cy-R*.62,R*.16);ctx.restore()}
function sparkle(x,y,r,col='#fff'){ctx.save();ctx.translate(x,y);ctx.fillStyle=col;ctx.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4,q=i%2?r*.18:r;ctx.lineTo(Math.cos(a)*q,Math.sin(a)*q)}ctx.fill();spotX(0,0,r*1.5,col);ctx.restore()}
function flare(x,y,s=1,col='#fff3c4'){ctx.save();ctx.globalCompositeOperation='lighter';spotX(x,y,260*s,col);spotX(x,y,90*s,'#ffffff');
 let g=ctx.createLinearGradient(x-900*s,0,x+900*s,0);g.addColorStop(0,'rgba(255,220,150,0)');g.addColorStop(.5,'rgba(255,240,200,.8)');g.addColorStop(1,'rgba(255,220,150,0)');ctx.fillStyle=g;ctx.fillRect(x-900*s,y-5*s,1800*s,10*s);
 const dx=W/2-x,dy=H/2-y;[[.4,40,'#7fd3ff'],[.7,24,'#ff9ad0'],[1.2,60,'#9affc8'],[1.5,30,'#ffd27a']].forEach(([k,r,c])=>{ctx.fillStyle=hexA(c,.22);ctx.beginPath();for(let i=0;i<6;i++){const a=i*Math.PI/3;ctx.lineTo(x+dx*k+Math.cos(a)*r*s,y+dy*k+Math.sin(a)*r*s)}ctx.fill()});ctx.restore()}
function godRays(x,y,n,col,a=.18){ctx.save();ctx.globalCompositeOperation='lighter';ctx.translate(x,y);for(let i=0;i<n;i++){const ang=i*Math.PI*2/n;const g=ctx.createLinearGradient(0,0,Math.cos(ang)*1400,Math.sin(ang)*1400);g.addColorStop(0,hexA(col,a));g.addColorStop(1,hexA(col,0));ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(0,0);ctx.arc(0,0,1600,ang-.06,ang+.06);ctx.fill()}ctx.restore()}
function t3d(s,x,y,size,top,bot,o={}){ctx.save();ctx.font=`${size}px B`;ctx.textAlign=o.align||'left';ctx.textBaseline='middle';const w=ctx.measureText(s).width;if(o.maxw&&w>o.maxw){const k=o.maxw/w;ctx.translate(x,y);ctx.scale(k,k);x=0;y=0}
 ctx.lineJoin='round';const d=Math.max(6,size*.08);ctx.shadowColor='rgba(0,0,0,.6)';ctx.shadowBlur=size*.3;ctx.shadowOffsetY=size*.12;ctx.strokeStyle='#120a05';ctx.lineWidth=size*.22;ctx.strokeText(s,x,y+d);ctx.shadowColor='transparent';
 for(let i=d;i>0;i-=2){ctx.fillStyle=o.side||'#7a3d00';ctx.fillText(s,x,y+i)}ctx.strokeStyle='#120a05';ctx.lineWidth=size*.12;ctx.strokeText(s,x,y);
 const g=ctx.createLinearGradient(0,y-size*.45,0,y+size*.45);g.addColorStop(0,top);g.addColorStop(.5,top);g.addColorStop(.52,bot);g.addColorStop(1,bot);ctx.fillStyle=g;ctx.fillText(s,x,y);
 ctx.save();ctx.globalCompositeOperation='lighter';const g2=ctx.createLinearGradient(0,y-size*.45,0,y);g2.addColorStop(0,'rgba(255,255,255,.55)');g2.addColorStop(1,'rgba(255,255,255,0)');ctx.fillStyle=g2;ctx.fillText(s,x,y);ctx.restore();
 if(o.emoji){const ew=o.align==='center'?w/2:w;emo(o.emoji,x+ew+size*.6,y,size*.9)}ctx.restore()}
const GOLD3=['#fff7c2','#ffb300'],WHITE3=['#ffffff','#cfe3ff'],RED3=['#ffb0b0','#ff2030'];
function gifts(x,y,s){[[-120,0,'#e8102e',90],[-20,10,'#2b6cff',110],[100,0,'#22c55e',80],[40,-80,'#ffd54a',70]].forEach(([dx,dy,c,w])=>{const X=x+dx*s,Y=y+dy*s,ww=w*s;const g=ctx.createLinearGradient(X-ww/2,0,X+ww/2,0);g.addColorStop(0,c);g.addColorStop(1,hexA(c,.7));rr(X-ww/2,Y-ww,ww,ww,8*s,null);ctx.fillStyle=g;ctx.fill();ctx.strokeStyle='#000';ctx.lineWidth=3;ctx.stroke();ctx.fillStyle='#fff3b0';ctx.fillRect(X-ww*.08,Y-ww,ww*.16,ww);ctx.fillRect(X-ww/2,Y-ww*.58,ww,ww*.16);ctx.beginPath();ctx.ellipse(X-ww*.15,Y-ww-ww*.1,ww*.18,ww*.1,-.5,0,7);ctx.ellipse(X+ww*.15,Y-ww-ww*.1,ww*.18,ww*.1,.5,0,7);ctx.fill()})}
function c3A(){bgFit(()=>{streetBG(3);parol(1520,300,2.2,3,'#ffd54a');parol(420,260,1.2,3,'#ff4f7b',1);godRays(1520,300,18,'#ffd27a',.12);gifts(1450,1000,1.3)});
 const v=V;flare(v?W*.82:W*.79,v?H*.15:H*.28,v?1.1:1);
 const R=v?W*.37:H*.37,px=v?W*.6:W*.72,py=v?H*.6:H*.6;bigBall('phl',px,py,R,{happy:true,blush:true,look:-.4,glow:'rgba(255,220,120,1)'});gloss(px,py,R);santaHat(px,py,R,-.12);
 const ur=R*.58,ux=v?W*.27:W*.38,uy=v?H*.84:H*.82;bigBall('usa',ux,uy,ur,{sad:true,tears:true,look:.5,glow:'rgba(140,190,255,1)'});gloss(ux,uy,ur,'#9ad0ff');santaHat(ux,uy,ur,.35);emo('😵‍💫',ux+ur*.95,uy-ur*.95,ur*.55);
 for(let i=0;i<14;i++){ctx.save();ctx.globalCompositeOperation='lighter';sparkle(W*rnd(i*3.3),H*rnd(i*5.1)*.7,10+18*rnd(i),'#fff3c4');ctx.restore()}
 if(v){t3d('128 DAYS',W*.05,H*.07,150,...GOLD3);t3d('OF CHRISTMAS?!',W*.05,H*.155,92,...WHITE3,{side:'#2a3a6b',emoji:'😱',maxw:W*.82})}
 else{t3d('128 DAYS',W*.03,H*.15,190,...GOLD3);t3d('OF CHRISTMAS?!',W*.03,H*.33,118,...WHITE3,{side:'#2a3a6b',emoji:'😱'})}vignette(.28)}
function c3B(){bgFit(()=>{beachBG(3);godRays(1600,170,22,'#fff3b0',.15);ctx.strokeStyle='#7a4a1f';ctx.lineWidth=26;ctx.beginPath();ctx.moveTo(1280,820);ctx.quadraticCurveTo(1300,500,1220,230);ctx.stroke();ctx.fillStyle='#2e9a4a';for(let i=0;i<6;i++){ctx.save();ctx.translate(1220,230);ctx.rotate(i*1.05);ctx.beginPath();ctx.ellipse(130,0,150,30,.3,0,7);ctx.fill();ctx.restore()}xLights(0,3,40);parol(1230,330,.9,3,'#ff4f7b');gifts(1500,980,1.1)});
 const v=V;flare(v?W*.85:W*.83,v?H*.09:H*.16,1.2,'#fff7d0');
 const R=v?W*.36:H*.38,ux=v?W*.45:W*.33,uy=v?H*.64:H*.62;bigBall('usa',ux,uy,R,{shock:true,look:.4,glow:'rgba(255,220,150,1)'});gloss(ux,uy,R,'#ffe08a');emo('🕶️',ux-R*.05,uy-R*1.0,R*.55,-.12);emo('💦',ux+R*.95,uy-R*.6,R*.35);
 const pr=R*.55,px=v?W*.8:W*.76,py=v?H*.86:H*.8;bigBall('phl',px,py,pr,{happy:true,blush:true,look:-.6});gloss(px,py,pr);santaHat(px,py,pr,-.2);
 const tx=v?W*.66:W*.86,ty=v?H*.36:H*.1;ctx.save();ctx.shadowColor='rgba(0,0,0,.4)';ctx.shadowBlur=20;rr(tx-140,ty-55,280,110,26,'#fff','#e8102e',7);ctx.restore();txt('34°C ☀️',tx,ty+2,58,'#e8102e',{stroke:false});
 if(v){t3d('CHRISTMAS',W*.05,H*.07,140,...WHITE3,{side:'#2a3a6b'});t3d('IN SEPTEMBER?!',W*.05,H*.15,92,...RED3,{side:'#5a0008',emoji:'🎄',maxw:W*.8})}
 else{t3d('CHRISTMAS IN',W*.03,H*.13,140,...WHITE3,{side:'#2a3a6b'});t3d('SEPTEMBER?!',W*.03,H*.3,165,...RED3,{side:'#5a0008',emoji:'🎄'})}vignette(.22)}
function c3C(){bgFit(()=>{skyG('#1a0f3d','#4a1a5e');bokeh(40,9,[0,0,1920,800],.55);xLights(20,3,60);xtree(1700,900,1.5,3);ground(880,'#5a3a20','#2a1a0a');for(let i=0;i<24;i++)ball('kid',60+(i%12)*120,990-Math.floor(i/12)*80,42,{mood:'happy',shadow:false},0)});
 const v=V;flare(v?W*.85:W*.88,v?H*.4:H*.25,.9,'#ffd27a');
 const R=v?W*.36:H*.37,ux=v?W*.52:W*.64,uy=v?H*.6:H*.53;bigBall('usa',ux,uy,R,{sad:true,tears:true,look:-.25,glow:'rgba(140,190,255,1)'});gloss(ux,uy,R,'#9ad0ff');santaHat(ux,uy,R,.2);
 const tr=R*.42,tx=v?W*.18:W*.36,ty=v?H*.77:H*.74;bigBall('tit',tx,ty,tr,{angry:true,look:.6});gloss(tx,ty,tr);curlers(tx,ty,tr);
 const bx=v?W*.08:W*.03,by=v?H*.88:H*.86,bw=v?W*.84:W*.34,bh=v?110:100;ctx.save();ctx.shadowColor='rgba(255,40,40,.7)';ctx.shadowBlur=30;rr(bx,by,bw,bh,26,'rgba(10,10,30,.92)','#fff',6);ctx.restore();txt('CHRISTMAS ENERGY',bx+bw/2,by+30,32,'#fff',{font:'X',stroke:false});rr(bx+20,by+54,bw-40,34,14,'#333');rr(bx+20,by+54,40,34,14,'#ff2b2b');txt('0%',bx+bw-64,by+72,34,'#ff4f4f',{sw:6});
 if(v){t3d('USA VS',W*.05,H*.06,120,...WHITE3,{side:'#2a3a6b'});t3d('FILIPINO',W*.05,H*.135,130,...GOLD3);t3d('CHRISTMAS',W*.05,H*.21,130,...GOLD3,{emoji:'😭',maxw:W*.78})}
 else{t3d('USA VS',W*.03,H*.12,120,...WHITE3,{side:'#2a3a6b'});t3d('FILIPINO',W*.03,H*.27,140,...GOLD3);t3d('CHRISTMAS',W*.03,H*.42,140,...GOLD3,{emoji:'😭'})}vignette(.28)}
const _ry=render;render=function(t){const k=Q.get('s');const f={YA:c3A,YB:c3B,YC:c3C}[k];if(f){ctx.save();ctx.clearRect(0,0,W,H);f();ctx.restore();return}_ry(t)};window.render=render;
