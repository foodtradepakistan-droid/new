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
