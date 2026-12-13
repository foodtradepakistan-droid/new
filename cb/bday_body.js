// ====================== PHILIPPINES BIRTHDAY PARTY ENGINE ======================
const SH={},SHORD=[];LINES.forEach(l=>{if(!SH[l.shot]){SH[l.shot]=[];SHORD.push(l.shot)}SH[l.shot].push(l)});
const SHS={};SHORD.forEach((s,i)=>{const f=SH[s][0];SHS[s]={s:i===0?0:f.start-Math.min(f.pre||.3,1.1)}});SHORD.forEach((s,i)=>SHS[s].e=i<SHORD.length-1?SHS[SHORD[i+1]].s:TL.end);
function shotAt(t){let k=SHORD[0];for(const s of SHORD)if(t>=SHS[s].s)k=s;return k}
const CALLS=SHORD.filter(s=>/^c[a-z]{3}_call$/.test(s));
const callCode=s=>s.slice(1,4);
const ROOT={};SHORD.forEach(s=>{ROOT[s]=s.split('_')[0]});
function ln(shot,i){return SH[shot][i]}
function moodOf(code,t,def='normal',shot){let m=def;for(const l of (shot?SH[shot]:LINES)){if(l.start-.1>t)break;if(l.spk===code&&l.mood)m=l.mood}return m}
const emoF=s=>`${s}px "Noto Color Emoji"`;
function emo(e,x,y,s,rot=0,a=1){ctx.save();ctx.globalAlpha*=a;ctx.translate(x,y);ctx.rotate(rot);ctx.font=emoF(s);ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(e,0,0);ctx.restore()}
function popTxt(s,x,y,size,col,t0,t,o={}){if(t<t0)return;const life=o.life??99;if(t>t0+life)return;const k=eB(P(t,t0,.22));const a=1-P(t,t0+life-.25,.25);txt(s,x,y,size,col,{scale:k,rot:o.rot||0,alpha:a,sw:size*.2,glow:o.glow})}
function B_(code,x,y,R,t,o={}){ball(code,x,y,R,Object.assign({talk:talk(code,t),look:o.look||'c'},o),t)}
// ---------- party hat ----------
function partyHat(x,y,R,col='#ff4f7b',rot=-.15){ctx.save();ctx.translate(x,y-R*.82);ctx.rotate(rot);ctx.fillStyle=col;ctx.strokeStyle='#000';ctx.lineWidth=R*.04;ctx.beginPath();ctx.moveTo(-R*.32,0);ctx.lineTo(0,-R*.75);ctx.lineTo(R*.32,0);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#ffd54a';for(let i=1;i<4;i++){ctx.beginPath();ctx.arc(-R*.12+i*R*.06,-i*R*.17,R*.04,0,7);ctx.fill()}ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(0,-R*.78,R*.1,0,7);ctx.fill();ctx.stroke();ctx.restore()}
function unHelmet(x,y,R){ctx.save();ctx.translate(x,y);ctx.fillStyle='#4b92db';ctx.strokeStyle='#000';ctx.lineWidth=R*.05;ctx.beginPath();ctx.arc(0,-R*.55,R*.72,Math.PI*1.08,Math.PI*1.92);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillRect(-R*.85,-R*.62,R*1.7,R*.14);ctx.strokeRect(-R*.85,-R*.62,R*1.7,R*.14);txt('UN',0,-R*.88,R*.3,'#fff',{sw:R*.05});ctx.restore()}
function drops(x,y,R,t){ctx.save();ctx.fillStyle='rgba(120,200,255,.9)';for(let i=0;i<7;i++){const ph=(t*.9+rnd(i*3))%1;const dx=(rnd(i*7)-.5)*R*1.8,dy=-R*.6+ph*R*1.9;ctx.globalAlpha=1-ph;ctx.beginPath();ctx.ellipse(x+dx,y+dy,R*.05,R*.08,0,0,7);ctx.fill()}ctx.restore()}
// ---------- room ----------
const SKYC={day:['#6cc3ff','#d7f0ff'],eve:['#ff9a5c','#ffd28a'],dusk:['#4a3a8a','#ff8a65'],night:['#0b1033','#24306b'],morning:['#9ad9ff','#fff1c9']};
const WALL={day:['#fff0d2','#f5cf96'],eve:['#ffd9a8','#e79a62'],dusk:['#d9a07a','#8f5a5a'],night:['#3a2f55','#1b1530'],morning:['#fff6dc','#f8dba6']};
function clockFace(x,y,r,hh,mm,lab){ctx.save();ctx.translate(x,y);ctx.fillStyle='#fff';ctx.strokeStyle='#3a2a1a';ctx.lineWidth=r*.12;ctx.beginPath();ctx.arc(0,0,r,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#3a2a1a';for(let i=0;i<12;i++){const a=i*Math.PI/6;ctx.beginPath();ctx.arc(Math.sin(a)*r*.78,-Math.cos(a)*r*.78,r*.06,0,7);ctx.fill()}
 const ah=((hh%12)+mm/60)*Math.PI/6,am=mm*Math.PI/30;ctx.lineCap='round';ctx.lineWidth=r*.1;ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(Math.sin(ah)*r*.5,-Math.cos(ah)*r*.5);ctx.stroke();ctx.lineWidth=r*.07;ctx.strokeStyle='#c4142c';ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(Math.sin(am)*r*.75,-Math.cos(am)*r*.75);ctx.stroke();ctx.restore()}
function banderitas(y,t,sag=40,a=1){const cols=['#0038A8','#CE1126','#FCD116','#ffffff'];ctx.save();ctx.globalAlpha*=a;ctx.strokeStyle='#5a3a1a';ctx.lineWidth=3;ctx.beginPath();for(let x=0;x<=1920;x+=20){const yy=y+Math.sin(x/1920*Math.PI*2)*sag*.5+sag*.5;x?ctx.lineTo(x,yy):ctx.moveTo(x,yy)}ctx.stroke();
 for(let i=0;i<32;i++){const x=i*60+15,yy=y+Math.sin(x/1920*Math.PI*2)*sag*.5+sag*.5,sw=Math.sin(t*2+i)*4;ctx.fillStyle=cols[i%4];ctx.beginPath();ctx.moveTo(x,yy);ctx.lineTo(x+44,yy);ctx.lineTo(x+22+sw,yy+48);ctx.closePath();ctx.fill();ctx.strokeStyle='rgba(0,0,0,.25)';ctx.lineWidth=2;ctx.stroke()}ctx.restore()}
function balloon(x,y,r,col,t,sad=0,i=0){const sw=Math.sin(t*1.3+i)*8*(1-sad);const yy=y+sad*r*2.2,rr_=r*(1-sad*.35);ctx.save();ctx.strokeStyle='rgba(60,40,20,.6)';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(x+sw,yy+rr_*1.15);ctx.quadraticCurveTo(x+sw+10,yy+rr_*2.2,x,820);ctx.stroke();
 ctx.translate(x+sw,yy);ctx.rotate(sad*.5*(i%2?1:-1));ctx.fillStyle=col;ctx.beginPath();ctx.ellipse(0,0,rr_*.88*(1-sad*.2),rr_*(1-sad*.25),0,0,7);ctx.fill();ctx.strokeStyle='rgba(0,0,0,.35)';ctx.lineWidth=3;ctx.stroke();ctx.fillStyle='rgba(255,255,255,.45)';ctx.beginPath();ctx.ellipse(-rr_*.3,-rr_*.35,rr_*.18,rr_*.28,-.5,0,7);ctx.fill();ctx.restore()}
function lechonP(x,y,s=1,cold=0){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#c0c4cc';ctx.beginPath();ctx.ellipse(0,40,170,30,0,0,7);ctx.fill();ctx.strokeStyle='#6b6f78';ctx.lineWidth=4;ctx.stroke();
 const g=ctx.createLinearGradient(0,-50,0,40);g.addColorStop(0,cold?'#a5693a':'#d9822b');g.addColorStop(1,cold?'#6b3c1c':'#8b3f12');ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(0,0,140,52,0,0,7);ctx.fill();ctx.strokeStyle='#3a1a08';ctx.lineWidth=4;ctx.stroke();
 ctx.beginPath();ctx.ellipse(130,-6,44,36,0,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#e23b3b';ctx.beginPath();ctx.arc(172,-4,14,0,7);ctx.fill();ctx.fillStyle='#000';ctx.beginPath();ctx.arc(140,-18,5,0,7);ctx.fill();ctx.fillStyle='rgba(255,255,255,.35)';ctx.beginPath();ctx.ellipse(-30,-28,70,10,0,0,7);ctx.fill();
 if(!cold){ctx.strokeStyle='rgba(255,255,255,.6)';ctx.lineWidth=5;ctx.lineCap='round';for(let i=0;i<3;i++){ctx.beginPath();ctx.moveTo(-40+i*40,-60);ctx.quadraticCurveTo(-55+i*40,-90,-40+i*40,-120);ctx.stroke()}}ctx.restore()}
function cake(x,y,s,candle=1,lit=1,t=0){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#fff';ctx.beginPath();ctx.ellipse(0,60,130,22,0,0,7);ctx.fill();ctx.strokeStyle='#999';ctx.lineWidth=3;ctx.stroke();
 [[0,60,110,70,'#ffb3c7'],[0,-10,80,60,'#fff3f7']].forEach(([cx,cy,w,h,c])=>{ctx.fillStyle=c;ctx.fillRect(cx-w,cy-h,w*2,h);ctx.strokeStyle='#7a3a4a';ctx.lineWidth=4;ctx.strokeRect(cx-w,cy-h,w*2,h);ctx.fillStyle='#ff6b9a';for(let i=0;i<8;i++){ctx.beginPath();ctx.arc(cx-w+w*2*(i+.5)/8,cy-h+6,w/9,0,Math.PI);ctx.fill()}});
 for(let i=0;i<5;i++){const cx=-56+i*28,ch=60*candle+6;ctx.fillStyle=['#4fc3ff','#ffd54a','#ff4f7b','#7cff6b','#b07cff'][i];ctx.fillRect(cx-6,-70-ch,12,ch);if(lit>0&&candle>.04){const f=1+Math.sin(t*20+i)*.15;ctx.fillStyle=`rgba(255,200,60,${lit})`;ctx.beginPath();ctx.ellipse(cx,-82-ch,7*f,14*f,0,0,7);ctx.fill();ctx.fillStyle=`rgba(255,255,220,${lit})`;ctx.beginPath();ctx.ellipse(cx,-79-ch,3,7,0,0,7);ctx.fill()}
  else if(candle<=.04){ctx.fillStyle='rgba(200,200,200,.6)';ctx.beginPath();ctx.arc(cx,-75-ch-((t*20+i*9)%30),5,0,7);ctx.fill()}}
 ctx.restore()}
function pancit(x,y,s=1){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#fff';ctx.beginPath();ctx.ellipse(0,10,90,26,0,0,7);ctx.fill();ctx.strokeStyle='#888';ctx.lineWidth=3;ctx.stroke();ctx.fillStyle='#e8b85a';ctx.beginPath();ctx.ellipse(0,0,70,26,0,Math.PI,0);ctx.fill();ctx.strokeStyle='#c4902e';ctx.lineWidth=3;for(let i=0;i<9;i++){ctx.beginPath();ctx.arc(-50+i*12,0,20,Math.PI*1.1,Math.PI*1.9);ctx.stroke()}ctx.fillStyle='#3fae49';[[-30,-14],[10,-20],[30,-8]].forEach(([a,b])=>{ctx.beginPath();ctx.arc(a,b,6,0,7);ctx.fill()});ctx.fillStyle='#ff9a3c';ctx.beginPath();ctx.arc(-6,-10,7,0,7);ctx.fill();ctx.restore()}
function haloHalo(x,y,s=1,melt=0){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(220,240,255,.6)';ctx.strokeStyle='#557';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-34,-70);ctx.lineTo(34,-70);ctx.lineTo(26,30);ctx.lineTo(-26,30);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle='#8a4fd1';ctx.fillRect(-28,-5+melt*-20,56,35+melt*20);ctx.fillStyle='#ffd54a';ctx.fillRect(-29,-25,58,20);ctx.fillStyle='#fff';if(melt<.8){ctx.beginPath();ctx.arc(0,-70,40*(1-melt),Math.PI,0);ctx.fill()}ctx.fillStyle='#b07cff';ctx.beginPath();ctx.arc(0,-70-38*(1-melt),14*(1-melt*.5),0,7);ctx.fill();ctx.restore()}
function lumpia(x,y,s=1){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#fff';ctx.beginPath();ctx.ellipse(0,14,80,22,0,0,7);ctx.fill();ctx.strokeStyle='#888';ctx.lineWidth=3;ctx.stroke();for(let i=0;i<5;i++){ctx.save();ctx.translate(-44+i*22,0);ctx.rotate(-.5);ctx.fillStyle='#e0a448';ctx.fillRect(-9,-28,18,50);ctx.strokeStyle='#9a6420';ctx.strokeRect(-9,-28,18,50);ctx.restore()}ctx.restore()}
function videoke(x,y,s,t,o={}){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#222';ctx.fillRect(-20,-10,40,180);ctx.fillStyle='#111';ctx.strokeStyle='#000';ctx.lineWidth=5;ctx.beginPath();ctx.roundRect(-150,-240,300,210,14);ctx.fill();ctx.stroke();
 const g=ctx.createLinearGradient(0,-225,0,-45);g.addColorStop(0,o.off?'#111':'#2b5ce6');g.addColorStop(1,o.off?'#222':'#8a3ad8');ctx.fillStyle=g;ctx.fillRect(-135,-225,270,180);
 if(!o.off){if(o.score!=null){txt('SCORE',0,-185,34,'#fff',{sw:5});txt(String(o.score),0,-115,86,'#ffd54a',{sw:9,glow:'#ffd54a'})}else{txt(o.lyric||'♪ VIDEOKE ♪',0,-135,o.lyric?28:34,'#fff',{sw:5})}}
 ctx.fillStyle='#2a2a2a';[-1,1].forEach(d=>{ctx.fillRect(d*190-45,-150,90,320);ctx.fillStyle='#555';ctx.beginPath();ctx.arc(d*190,-60,32,0,7);ctx.fill();ctx.beginPath();ctx.arc(d*190,60,40+(o.off?0:pulse_(t)*4),0,7);ctx.fill();ctx.fillStyle='#2a2a2a'});ctx.restore()}
const pulse_=t=>Math.max(0,Math.sin(t*Math.PI*2*1.8));
function door(x,y,o={}){const w=190,h=430;ctx.save();ctx.fillStyle='#5a3a1e';ctx.fillRect(x-12,y-12,w+24,h+12);
 if(o.open>0){ctx.fillStyle=o.outside||'#0b1033';ctx.fillRect(x,y,w,h);if(o.outsideFn)o.outsideFn(x,y,w,h);const ow=w*(1-o.open*.85);ctx.fillStyle='#8b5a2b';ctx.fillRect(x,y,ow,h);ctx.strokeStyle='#4a2a10';ctx.lineWidth=4;ctx.strokeRect(x,y,ow,h)}
 else{ctx.fillStyle='#8b5a2b';ctx.fillRect(x,y,w,h);ctx.strokeStyle='#4a2a10';ctx.lineWidth=5;ctx.strokeRect(x+22,y+30,w-44,150);ctx.strokeRect(x+22,y+220,w-44,180);ctx.fillStyle=o.glass||'rgba(180,220,255,.35)';ctx.fillRect(x+30,y+38,w-60,134);
  if(o.sil){ctx.save();ctx.beginPath();ctx.rect(x+30,y+38,w-60,134);ctx.clip();ctx.fillStyle='rgba(0,0,0,.85)';ctx.beginPath();ctx.arc(x+w/2,y+150,62,0,7);ctx.fill();ctx.restore()}
  ctx.fillStyle='#ffd54a';ctx.beginPath();ctx.arc(x+w-34,y+h/2+20,12,0,7);ctx.fill()}
 if(o.light>0){const g=ctx.createLinearGradient(0,y+h-6,0,y+h+40);g.addColorStop(0,`rgba(255,230,150,${o.light})`);g.addColorStop(1,'rgba(255,230,150,0)');ctx.fillStyle=g;ctx.fillRect(x-30,y+h-6,w+60,46)}ctx.restore()}
const CHAIRS=['usa','chn','jpn','kor','ind','gbr','fra','deu','ita','esp','rus','can'];
function chairs(t,x0,y,n,xs,declined){for(let i=0;i<n;i++){const x=x0+i*xs;ctx.save();ctx.fillStyle='#a0522d';ctx.strokeStyle='#5a2a10';ctx.lineWidth=4;ctx.fillRect(x-40,y-120,80,14);ctx.fillRect(x-40,y-120,10,130);ctx.fillRect(x+30,y-120,10,130);ctx.fillRect(x-44,y,88,16);ctx.fillRect(x-40,y+16,10,70);ctx.fillRect(x+30,y+16,10,70);
  const c=CHAIRS[i%CHAIRS.length];rr(x-38,y-98,76,46,8,'#fff','#333',3);const im=IMG['flag_'+c];if(im)ctx.drawImage(im,x-30,y-92,60,34);
  if(declined&&declined.includes(c)){ctx.strokeStyle='#e8102e';ctx.lineWidth=9;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(x-30,y-100);ctx.lineTo(x+30,y-52);ctx.moveTo(x+30,y-100);ctx.lineTo(x-30,y-52);ctx.stroke()}ctx.restore()}}
function room(t,o={}){const tod=o.tod||'day';const wc=WALL[tod];let g=ctx.createLinearGradient(0,0,0,820);g.addColorStop(0,wc[0]);g.addColorStop(1,wc[1]);ctx.fillStyle=g;ctx.fillRect(0,0,1920,820);
 // wallpaper stripes
 ctx.fillStyle='rgba(255,255,255,.07)';for(let x=0;x<1920;x+=90)ctx.fillRect(x,0,40,820);
 // window
 const sk=SKYC[o.sky||tod];g=ctx.createLinearGradient(0,170,0,500);g.addColorStop(0,sk[0]);g.addColorStop(1,sk[1]);ctx.fillStyle='#6b4423';ctx.fillRect(100,160,440,350);ctx.fillStyle=g;ctx.fillRect(116,176,408,318);
 ctx.save();ctx.beginPath();ctx.rect(116,176,408,318);ctx.clip();
 if(tod==='night'||tod==='dusk'){for(let i=0;i<30;i++){ctx.fillStyle=`rgba(255,255,255,${.4+.5*rnd(i)})`;ctx.beginPath();ctx.arc(116+408*rnd(i*3.1),176+250*rnd(i*5.3),2,0,7);ctx.fill()}ctx.fillStyle='#f5f0d6';ctx.beginPath();ctx.arc(440,240,30,0,7);ctx.fill();ctx.fillStyle=sk[0];ctx.beginPath();ctx.arc(455,230,28,0,7);ctx.fill()}
 else{ctx.fillStyle='#fff3b0';ctx.beginPath();ctx.arc(430,250,40,0,7);ctx.fill()}
 ctx.fillStyle='#2a5a3a';ctx.beginPath();ctx.moveTo(116,494);for(let x=116;x<=524;x+=34)ctx.lineTo(x,450-30*rnd(x));ctx.lineTo(524,494);ctx.fill();
 if(o.fw)fireworksW(t,116,176,408,318);
 if(o.rain){ctx.strokeStyle='rgba(200,220,255,.6)';ctx.lineWidth=2;for(let i=0;i<60;i++){const x=116+((rnd(i)*408+t*80)%408),y=176+((rnd(i*2)*318+t*700)%318);ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x-6,y+22);ctx.stroke()}}
 ctx.restore();ctx.strokeStyle='#6b4423';ctx.lineWidth=12;ctx.beginPath();ctx.moveTo(320,176);ctx.lineTo(320,494);ctx.moveTo(116,335);ctx.lineTo(524,335);ctx.stroke();
 // banner + decorations
 const sad=o.sad||0;if(!o.xmas)banderitas(40,t,40,1);
 ctx.save();ctx.translate(960,230);ctx.rotate(sad*.06);rr(-460,-55,920,110,24,'#FCD116','#7a5a00',6);txt(o.banner||'HAPPY BIRTHDAY, PILIPINAS!',0,2,64,'#CE1126',{sw:10,sc:'#fff'});ctx.restore();
 const bc=['#ff4f7b','#4fc3ff','#ffd54a','#7cff6b','#b07cff','#ff9a3c'];if(o.xmas)xmasDeco(t,o);else [[640,420],[700,380],[600,360],[1290,400],[1350,360],[1240,350]].forEach(([x,y],i)=>balloon(x,y,48,bc[i],t,sad,i));
 clockFace(1460,420,62,...(o.clock||[6,0]));
 // floor
 g=ctx.createLinearGradient(0,820,0,1080);g.addColorStop(0,'#c98a55');g.addColorStop(1,'#8d5a33');ctx.fillStyle=g;ctx.fillRect(0,820,1920,260);ctx.strokeStyle='rgba(60,30,10,.35)';ctx.lineWidth=3;for(let y=860;y<1080;y+=50){ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(1920,y);ctx.stroke()}
 // door + videoke
 door(1700,390,o.door||{});
 if(!o.xmas)videoke(1530,700,.62,t,o.vk||{off:o.dark});
 // table
 ctx.fillStyle='#f4f4f4';ctx.beginPath();ctx.roundRect(560,690,800,40,10);ctx.fill();ctx.fillStyle='#e9e9ef';ctx.fillRect(570,730,780,120);ctx.fillStyle='#0038A8';ctx.fillRect(570,820,780,14);ctx.fillStyle='#CE1126';ctx.fillRect(570,834,780,14);
 if(o.table)o.table(t);else if(o.table!==false){lumpia(660,680,.9);lechonP(850,640,.8,o.cold);cake(1060,610,.85,o.candle??1,o.lit??1,t);pancit(1210,676,.85);haloHalo(1300,668,.8,o.melt||0)}
 if(o.chairs)chairs(t,o.chairs.x||640,960,o.chairs.n||6,o.chairs.xs||130,o.chairs.dec);
 if(o.dark){ctx.fillStyle=`rgba(5,5,25,${o.dark})`;ctx.fillRect(0,0,1920,1080);if(o.candleGlow){const gg=ctx.createRadialGradient(1060,520,10,1060,520,420);gg.addColorStop(0,`rgba(255,190,90,${.35*o.candleGlow})`);gg.addColorStop(1,'rgba(255,190,90,0)');ctx.fillStyle=gg;ctx.fillRect(0,0,1920,1080)}}
}
function fireworksW(t,x,y,w,h){ctx.save();ctx.globalCompositeOperation='lighter';const cols=['#ffd54a','#ff4f7b','#4fc3ff','#7cff6b'];for(let k=0;k<4;k++){const ph=((t+k*.6)%2.4)/2.4;const cx=x+w*(.2+.6*rnd(k+Math.floor((t+k*.6)/2.4)*7)),cy=y+h*(.2+.3*rnd(k*3+Math.floor((t+k*.6)/2.4)));ctx.globalAlpha=1-ph;ctx.fillStyle=cols[k];for(let i=0;i<16;i++){const a=i*Math.PI/8;ctx.beginPath();ctx.arc(cx+Math.cos(a)*ph*90,cy+Math.sin(a)*ph*90+ph*ph*30,4,0,7);ctx.fill()}}ctx.restore()}
function confetti(t,a=1,seed=0){ctx.save();ctx.globalAlpha=a;const cols=['#ffd54a','#ff4f7b','#4fc3ff','#7cff6b','#ffffff','#CE1126','#0038A8'];for(let i=0;i<90;i++){const sp=.12+rnd(i*2+seed)*.15;const ph=(t*sp+rnd(i*1.3+seed))%1;const x=1920*rnd(i*4.7+seed)+Math.sin(t*2+i)*40,y=-30+ph*1140;ctx.save();ctx.translate(x,y);ctx.rotate(t*3+i);ctx.fillStyle=cols[i%7];ctx.fillRect(-10,-5,20,10);ctx.restore()}ctx.restore()}
function vignette(a=.4){const g=ctx.createRadialGradient(960,540,350,960,540,1150);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,`rgba(0,0,0,${a})`);ctx.fillStyle=g;ctx.fillRect(0,0,1920,1080)}
function topCard(s,sub,t0,t,col='#e8102e',life=99){if(t<t0||t>t0+life)return;const k=eB(P(t,t0,.3));const a=1-P(t,t0+life-.3,.3);ctx.save();ctx.globalAlpha=a;ctx.translate(960,92);ctx.scale(k,k);const s1=58,w=Math.max(tw(s,s1),sub?tw(sub,30,'X'):0)+90,h=sub?128:92;rr(-w/2,-46,w,h,22,col,'#fff',6);txt(s,0,-2,s1,'#fff',{sw:8});if(sub)txt(sub,0,52,30,'#ffe9a8',{font:'X',sw:5});ctx.restore()}
function spkBubble(l,t,tx,ty,o={}){const w=o.w||620,size=o.size||40;const lines_=wrap(l.text,size,w-56);const h=lines_.length*size*1.22+40;let x=cl(tx-w/2+(o.dx||0),24,1920-w-24),y=o.below?ty+30:ty-h-36;y=cl(y,20,1080-h-20);lineBubble(l,t,x,y,w,tx,ty,size)}
function nameTag(code,x,y,t0,t,a=1){if(t<t0)return;const k=eB(P(t,t0,.3));const n=C[code].name;ctx.save();ctx.globalAlpha=a;ctx.translate(x,y);ctx.scale(k,k);const s=34,w=tw(n,s)+50;rr(-w/2,-26,w,52,16,'#111','#fff',4);txt(n,0,1,s,'#fff',{stroke:false});ctx.restore()}
// ---------- excuses ----------
const EXC={usa:'"FREEDOM\'S A FULL-TIME JOB"',chn:'"BUSY MAKING YOUR DECORATIONS"',jpn:'"SCHEDULE FULL UNTIL 2034"',kor:'"COMEBACK STAGE TONIGHT"',ind:'"5-DAY CRICKET MATCH"',gbr:'"IT\'S RAINING"',fra:'"ON STRIKE"',deu:'"NOT FILED IN TRIPLICATE"',ita:'"ON MY WAY!" (...after lunch)',esp:'"SIESTA"',rus:'"TOO HOT (32°C)"',can:'"MOOSE IN MY DRIVEWAY"',aus:'"A SPIDER STOLE MY CAR"',bra:'"CARNIVAL REHEARSAL"',are:'"MY COUNTRY WOULD STOP"',sgp:'"PRE-BOOKED A FINE"',idn:'"RENDANG WAR"',vnm:'"3 MILLION MOTORBIKES"',che:'"NEUTRAL"',pol:'"CANNOT INTO SPACE"',nzl:'"NOT ON THE MAP"'};
const BGC_={usa:['#0b1a4a','#3a5aa8'],chn:['#5a0b0b','#b8322a'],jpn:['#ffd6e4','#fff4f8'],kor:['#120a2e','#4b1a7a'],ind:['#2f8a3a','#8fd16a'],gbr:['#4a5560','#8a96a3'],fra:['#16336b','#6d8fd1'],deu:['#3b3b3b','#777'],ita:['#fff3d9','#f1c27d'],esp:['#1c1240','#ff8a5c'],rus:['#bcd8ff','#ffffff'],can:['#cfe8ff','#ffffff'],aus:['#e86a2c','#f6c36a'],bra:['#004d1f','#ffcc33'],are:['#ffcf8a','#fff3d6'],sgp:['#082a4a','#3b8bd1'],idn:['#5a1010','#e8a33a'],vnm:['#ff9a5c','#ffe0a8'],che:['#2d2d36','#6b6b78'],pol:['#05051a','#1b1b5a'],nzl:['#0a4a7a','#5ac8e8']};
function callBg(code,x,y,w,h,t,l){const c=BGC_[code]||['#333','#666'];const g=ctx.createLinearGradient(0,y,0,y+h);g.addColorStop(0,c[0]);g.addColorStop(1,c[1]);ctx.fillStyle=g;ctx.fillRect(x,y,w,h);const cx=x+w/2,by=y+h;const sh=SH[`c${code}_call`];const tt=t-sh[0].start;
 const gagT=(g)=>{const q=sh.find(z=>z.gag===g);return q?q.start:1e9};
 if(code==='usa'){for(let i=0;i<5;i++){const ph=((t*.5+i*.2)%1);ctx.save();ctx.globalAlpha=1-ph;ctx.globalCompositeOperation='lighter';ctx.fillStyle=['#ff4f4f','#fff','#4fc3ff','#ffd54a','#ff4f7b'][i];const fx=x+w*(.15+.7*rnd(i+Math.floor(t*.5+i*.2)*3)),fy=y+h*.25;for(let k=0;k<14;k++){const a=k*Math.PI/7;ctx.beginPath();ctx.arc(fx+Math.cos(a)*ph*110,fy+Math.sin(a)*ph*110,5,0,7);ctx.fill()}ctx.restore()}emo('🍔',x+w*.15,by-120,110);emo('🏈',x+w*.86,by-110,100,.4);emo('🇺🇸',x+w*.85,y+h*.18,80)}
 if(code==='chn'){ctx.fillStyle='#3a3a3a';ctx.fillRect(x,by-150,w,40);for(let i=0;i<7;i++){const bx=x+((i*150+t*120)%(w+150))-75;emo('🎈',bx,by-200,80);txt('MADE IN CHINA',bx,by-130,18,'#fff',{sw:4})}emo('🏭',x+w*.15,y+h*.25,110)}
 if(code==='jpn'){emo('🌸',x+w*.12,y+h*.15,80);emo('🌸',x+w*.88,y+h*.22,70);emo('🗻',x+w*.5,y+h*.2,120);emo('🚄',x+((t*300)%(w+400))-200,by-90,120);txt('今日も予定がいっぱい',x+w*.5,y+h*.08,26,'#c4142c',{font:'X',stroke:false})}
 if(code==='kor'){ctx.save();ctx.globalCompositeOperation='lighter';['#ff4fd8','#4fc3ff','#ffd54a','#7cff6b'].forEach((c2,i)=>{const a=Math.sin(t*1.5+i)*.4;ctx.fillStyle=hexA(c2,.2);ctx.beginPath();ctx.moveTo(x+w*(.15+i*.23),y);ctx.lineTo(cx+Math.sin(a)*300-70,by);ctx.lineTo(cx+Math.sin(a)*300+70,by);ctx.fill()});ctx.restore();for(let i=0;i<14;i++)emo('✨',x+w*rnd(i*3),y+h*rnd(i*7)*.6,30+20*Math.abs(Math.sin(t*3+i)));emo('🎤',x+w*.82,by-150,90)}
 if(code==='ind'){ctx.fillStyle='#d9c28a';ctx.fillRect(cx-60,y+h*.35,120,h*.6);emo('🏏',x+w*.18,by-120,110,-.3);rr(x+w*.62,y+30,w*.34,90,12,'#123','#fff',3);txt('DAY 1 of 5',x+w*.79,y+75,36,'#ffd54a',{sw:5})}
 if(code==='gbr'){ctx.strokeStyle='rgba(220,230,255,.6)';ctx.lineWidth=3;for(let i=0;i<70;i++){const rx=x+((rnd(i)*w+t*60)%w),ry=y+((rnd(i*2)*h+t*900)%h);ctx.beginPath();ctx.moveTo(rx,ry);ctx.lineTo(rx-5,ry+26);ctx.stroke()}emo('☔',x+w*.15,y+h*.2,100);emo('☕',x+w*.85,by-110,100);emo('🌧️',x+w*.55,y+h*.12,90)}
 if(code==='fra'){[['GRÈVE!',.16,.22,-.15],['NON!',.84,.2,.12],['NON!!',.2,.62,.1],['GRÈVE',.86,.6,-.1]].forEach(([s,a,b,r],i)=>{ctx.save();ctx.translate(x+w*a,y+h*b+Math.sin(t*4+i)*10);ctx.rotate(r);ctx.fillStyle='#6b4423';ctx.fillRect(-6,0,12,160);rr(-95,-70,190,90,8,'#fff','#222',4);txt(s,0,-25,40,'#c4142c',{stroke:false});ctx.restore()});emo('🥖',x+w*.5,by-60,90,.5)}
 if(code==='deu'){for(let i=0;i<5;i++){rr(x+40+i*16,by-180-i*30,170,26,4,'#fff','#999',2)}for(let i=0;i<5;i++){rr(x+w-230+i*10,by-180-i*30,170,26,4,'#fff','#999',2)}txt('FORMULAR 27-B',x+w*.5,y+60,34,'#fff',{sw:5});const st=gagT('stamp');if(t>st+1.2){const k=eB(P(t,st+1.2,.25));ctx.save();ctx.translate(x+w*.25,y+h*.3);ctx.rotate(-.2);ctx.scale(2-k,2-k);ctx.globalAlpha=k;ctx.strokeStyle='#c4142c';ctx.lineWidth=8;ctx.strokeRect(-150,-40,300,80);txt('ABGELEHNT',0,0,46,'#c4142c',{stroke:false});ctx.restore()}}
 if(code==='ita'){emo('🍝',x+w*.15,by-110,110);emo('☕',x+w*.85,by-100,90);emo('🛵',x+w*.82,y+h*.25,90);emo('🍕',x+w*.18,y+h*.22,80,t)}
 if(code==='esp'){ctx.fillStyle='#ffe9a8';ctx.beginPath();ctx.arc(x+w*.8,y+h*.25,50,0,7);ctx.fill();for(let i=0;i<4;i++){const ph=(t*.6+i*.25)%1;txt('Z',x+w*.62+ph*120,y+h*.45-ph*200,30+ph*40,'#fff',{alpha:1-ph,sw:5})}emo('💤',x+w*.15,y+h*.2,90);txt('SIESTA: 14:00–17:00 · CENA: 22:00',x+w*.5,by-40,30,'#ffd54a',{sw:5})}
 if(code==='rus'){for(let i=0;i<40;i++){ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(x+((rnd(i)*w+t*30)%w),y+((rnd(i*3)*h+t*90)%h),4,0,7);ctx.fill()}rr(x+w*.06,y+40,w*.38,110,14,'#fff','#c4142c',5);txt('PHILIPPINES:',x+w*.25,y+75,30,'#333',{stroke:false});txt('32°C 🔥',x+w*.25,y+120,44,'#c4142c',{stroke:false});emo('🥵',x+w*.85,y+h*.22,90);emo('❄️',x+w*.15,by-90,80)}
 if(code==='can'){ctx.fillStyle='#fff';ctx.beginPath();ctx.ellipse(cx,by,w*.7,90,0,Math.PI,0);ctx.fill();emo('🫎',x+w*.2,by-150,200);emo('🍁',x+w*.85,y+h*.18,80);emo('🏠',x+w*.85,by-110,120)}
 if(code==='aus'){ctx.fillStyle='#c4572a';ctx.fillRect(x,by-90,w,90);emo('🏠',x+w*.2,by-150,170);emo('🕷️',x+w*.2,by-270,180+Math.sin(t*3)*8);emo('🚗',x+w*.82,by-90,110);emo('🔑',x+w*.27,by-230,50,.5);emo('🦘',x+w*.88,y+h*.25,80)}
 if(code==='bra'){for(let i=0;i<16;i++)emo('🪶',x+w*rnd(i*5),y+h*rnd(i*9),40+30*rnd(i),Math.sin(t*2+i)*.5);emo('🥁',x+w*.15,by-90,100);emo('🥁',x+w*.85,by-90,100);confettiClip(t,x,y,w,h)}
 if(code==='are'){ctx.fillStyle='#8aa6c1';for(let i=0;i<7;i++){const bw=60+30*rnd(i),bh=180+260*rnd(i*3);ctx.fillRect(x+30+i*((w-60)/7),by-bh,bw,bh)}ctx.fillStyle='#6c8cab';ctx.beginPath();ctx.moveTo(cx-24,by);ctx.lineTo(cx,y+30);ctx.lineTo(cx+24,by);ctx.fill();
  [['🏥',.15],['🏨',.5],['✈️',.85]].forEach(([e,a],i)=>{emo(e,x+w*a,y+h*.42,70);ball('phl',x+w*a,by-70,40,{mood:'happy',talk:Math.max(0,Math.sin(t*6+i))*.3},t)})}
 if(code==='sgp'){ctx.fillStyle='#0d1f3a';for(let i=0;i<10;i++){const bh=150+200*rnd(i*2);ctx.fillRect(x+i*w/10,by-bh,w/10-8,bh)}rr(x+w*.05,y+30,w*.42,190,14,'#fff','#333',4);['18:00 MEETING','18:15 MEETING ABOUT MEETING','18:30 GUM FINE 💸'].forEach((s,i)=>txt(s,x+w*.26,y+70+i*50,22,i==2?'#c4142c':'#222',{font:'X',stroke:false}))}
 if(code==='idn'){ctx.fillStyle='#CE1126';ctx.fillRect(x,y,w/2,h*.04);ctx.fillStyle='#010066';ctx.fillRect(x+w/2,y,w/2,h*.04);ctx.strokeStyle='#fff';ctx.lineWidth=6;ctx.setLineDash([16,12]);ctx.beginPath();ctx.moveTo(cx,y);ctx.lineTo(cx,by);ctx.stroke();ctx.setLineDash([]);emo('🍛',cx+Math.sin(t*5)*30,by-90,120)}
 if(code==='vnm'){const gt=gagT('traffic');const k=cl((t-gt)/1.2);for(let i=0;i<60*k;i++){emo('🛵',x+((rnd(i)*w+(i%2?1:-1)*t*20)%w),y+h*.35+h*.6*rnd(i*3),40+20*rnd(i*5))}emo('🍜',x+w*.15,y+h*.15,90);if(k>0)txt('🏍️ 3,000,000',x+w*.75,y+60,44,'#c4142c',{sw:6})}
 if(code==='che'){ctx.fillStyle='#8a8a96';ctx.beginPath();ctx.arc(x+w*.8,y+h*.45,150,0,7);ctx.fill();ctx.strokeStyle='#444';ctx.lineWidth=14;ctx.stroke();for(let i=0;i<8;i++){const a=i*Math.PI/4+t*.3;ctx.beginPath();ctx.moveTo(x+w*.8,y+h*.45);ctx.lineTo(x+w*.8+Math.cos(a)*110,y+h*.45+Math.sin(a)*110);ctx.stroke()}emo('🎁',x+w*.8,y+h*.45,90);emo('🏦',x+w*.15,y+h*.2,100);emo('🧀',x+w*.15,by-80,80);emo('⌚',x+w*.32,by-60,60)}
 if(code==='pol'){for(let i=0;i<40;i++){ctx.fillStyle='#fff';ctx.globalAlpha=.6;ctx.fillRect(x+w*rnd(i),y+h*rnd(i*2)*.7,3,3)}ctx.globalAlpha=1;const r0=gagT('rocket'),c0=gagT('crash');let ry=by-120,rx=x+w*.8,rot=0;if(t>r0)ry-=Math.min(h*.7,(t-r0)**2*140);if(t>c0){const q=cl((t-c0)/1.0);ry=lerp(by-120-h*.7,by-60,q*q);rot=q*3;rx+=q*60}emo('🚀',rx,ry,110,rot-.6);if(t>c0+1){explosion(t,c0+1,rx,by-60,1);emo('💥',rx,by-80,140*(1-P(t,c0+2.5,1)))}}
 if(code==='nzl'){ctx.fillStyle='#f2e6c4';ctx.beginPath();ctx.moveTo(x+w*.1,y+h*.25);ctx.lineTo(x+w*.45,y+h*.2);ctx.lineTo(x+w*.52,y+h*.55);ctx.lineTo(x+w*.3,y+h*.7);ctx.lineTo(x+w*.08,y+h*.55);ctx.closePath();ctx.fill();txt('AUSTRALIA',x+w*.3,y+h*.45,26,'#6b4423',{stroke:false});const k=0.5+0.5*Math.sin(t*4);txt('???',x+w*.78,y+h*.55,60,'#ffd54a',{sw:6,scale:.9+.1*k});emo('📮',x+w*.82,by-80,90);ctx.strokeStyle='#ffd54a';ctx.setLineDash([10,10]);ctx.lineWidth=4;ctx.beginPath();ctx.arc(x+w*.78,y+h*.55,70,0,7);ctx.stroke();ctx.setLineDash([])}
}
function confettiClip(t,x,y,w,h){ctx.save();ctx.beginPath();ctx.rect(x,y,w,h);ctx.clip();const cols=['#ffd54a','#ff4f7b','#4fc3ff','#7cff6b','#fff'];for(let i=0;i<40;i++){const ph=(t*.2+rnd(i))%1;ctx.fillStyle=cols[i%5];ctx.save();ctx.translate(x+w*rnd(i*3),y+ph*h);ctx.rotate(t*3+i);ctx.fillRect(-7,-4,14,8);ctx.restore()}ctx.restore()}
// ---------- events for sfx ----------
const EVS=[];function E(type,t,v=1){EVS.push({type,t:+t.toFixed(3),v})}
const DECL=[];// [code, t]
CALLS.forEach(s=>{const ls=SH[s],c=callCode(s);E('ring',ls[0].start-1.25);E('whoosh',ls[0].start-.6);const st=ls.find(l=>l.stamp);if(st){E('stamp',st.end+.35);DECL.push([c,st.end+.35])}ls.forEach(l=>{if(/[A-Z]{3,}.*[!?]/.test(l.text)&&l.spk==='phl')E('boing',l.start)});
 if(c==='pol'){const r=ls.find(l=>l.gag==='rocket'),k=ls.find(l=>l.gag==='crash');E('launch',r.start);E('fall',k.start);E('boom',k.start+1)}if(c==='deu'){const g=ls.find(l=>l.gag==='stamp');E('stamp',g.start+1.2)}if(c==='jpn')ls.filter(l=>l.gag==='bow').forEach(l=>E('whoosh',l.start,.5))});
if(SH.chat_yes){SH.chat_yes.filter(l=>l.msg).forEach(l=>E('msg',l.start-.05));
{const l=ln('plan_list',0);['Lechon','Pancit','Lumpia','Check'].forEach((w,i)=>E('pop',wt(l,w,w==='Check'?2:0)))}
E('pop',wt(ln('plan_list',1),'videoke'));
E('horn',SHS.title_card.s+.2);E('whoosh',SHS.title_card.s);
{const l=ln('knock_door',0);E('knock',wt(l,'knock',0));E('knock',wt(l,'Knock',1)>l.start?wt(l,'Knock',1):wt(l,'knock',1))}
E('door',SHS.reveal_tls.s+.6);E('cheer',SH.party_go[1].start);E('horn',SH.party_go[1].start+.3);E('ding',SH.sad_sing[1].start);E('doorbell',SHS.next_door.s+1.4);E('boing',SH.next_ita[0].start);
for(let i=0;i<14;i++)E('msg',SH.montage_chat[1].start+i*.42,.7);}
window.EVENTS=EVS;window.END=TL.end;
// ---------- HUD counter ----------
function stillComing(t){let n=195;DECL.forEach(([c,tt])=>{if(t>=tt)n--});const m=SH.montage_chat;if(t>m[1].start){n=Math.round(lerp(n,0,eIO(P(t,m[1].start,m[2].start+1-m[1].start))))}return n}
function hud(t,a=1){const n=stillComing(t);ctx.save();ctx.globalAlpha=a;rr(30,28,380,96,20,'rgba(10,10,30,.75)','#fff',4);txt('STILL COMING',220,56,28,'#ffd54a',{font:'X',stroke:false});txt(String(n)+' / 195',220,96,44,n<50?'#ff4f4f':'#fff',{stroke:false});ctx.restore()}
// ---------- scenes ----------
function sceneHook(t,sh){const ls=SH[sh];
 if(sh==='hook_yes'){ctx.fillStyle='#14204f';ctx.fillRect(0,0,1920,1080);const codes=Object.keys(C);const n=60;for(let i=0;i<n;i++){const c=codes[i%codes.length];const x=110+(i%12)*155,y=150+Math.floor(i/12)*170;const t0=SHS[sh].s+i*.03;if(t<t0)continue;const k=eB(P(t,t0,.25));ball(c,x,y,58*k,{mood:'happy'},t);if(t>t0+.15){rr(x-34,y+40,68,34,10,'#22c55e','#fff',3);txt('YES',x,y+57,22,'#fff',{stroke:false})}}
  popTxt('195 / 195 SAID YES! ✓',960,840,80,'#7cff6b',ls[0].start,t);return}
 const dark=sh==='hook_room'?.35:.45;const push=1+P(t,SHS.hook_room.s,14)*.12;ctx.save();ctx.translate(960,540);ctx.scale(push,push);ctx.translate(-960,-540);
 room(t,{tod:'night',dark,candle:.3,lit:1,candleGlow:1,sad:.6,cold:1,chairs:{n:6,dec:CHAIRS},clock:[11,57],door:{light:sh==='hook_door'?1:0,sil:sh==='hook_door'}});
 B_('phl',960,520,110,t,{mood:'sad',look:sh==='hook_door'?'r':'c'});partyHat(960,520,110);ctx.restore();
 if(sh==='hook_room'){popTxt('195 COUNTRIES INVITED',960,120,84,'#ffd54a',wt(ls[1],'invited'),t)}
 if(sh==='hook_alone'){popTxt('ONLY 1 CAME.',960,130,120,'#ff4f4f',ls[1].start+.2,t)}
 if(sh==='hook_door'){const k=.5+.5*Math.sin(t*4);txt('?',1795,560,200,'#ffd54a',{sw:22,scale:.9+.1*k,glow:'#ffd54a'});popTxt('WHO?',960,130,120,'#ffd54a',ls[0].start,t)}
 vignette(.6)}
function sceneTitle(t,sh){const t0=SHS[sh].s;room(t,{tod:'day',chairs:{n:6}});ctx.fillStyle='rgba(10,20,80,.55)';ctx.fillRect(0,0,1920,1080);confetti(t,1);
 const k=eB(P(t,t0+.2,.5));B_('phl',960,700,170*k,t,{mood:'happy'});if(k>.1)partyHat(960,700,170*k);
 txt('COUNTRYBALLS',960,190,60,'#fff',{sw:10,scale:eB(P(t,t0,.4))});txt('THE BIRTHDAY PARTY',960,320,150,'#ffd54a',{sw:22,scale:eB(P(t,t0+.25,.45)),glow:'#ff9a3c'});
 popTxt('everyone was invited... only one came',960,440,44,'#fff',t0+.9,t)}
function scenePlan(t,sh){const ls=SH[sh];room(t,{tod:'morning',chairs:{n:6}});
 if(sh==='plan_cal'){B_('phl',520,640,160,t,{mood:moodOf('phl',t,'happy',sh),look:'r'});partyHat(520,640,160);
  const k=eB(P(t,SHS[sh].s+.3,.4));ctx.save();ctx.translate(1300,520);ctx.scale(k,k);ctx.rotate(.04);rr(-230,-260,460,520,24,'#fff','#333',6);ctx.fillStyle='#CE1126';ctx.fillRect(-230,-260,460,110);txt('JUNE',0,-205,70,'#fff',{stroke:false});txt('12',0,20,240,'#0038A8',{stroke:false});
  const c=P(t,ls[0].start+.8,1);if(c>0){ctx.strokeStyle='#e8102e';ctx.lineWidth=12;ctx.lineCap='round';ctx.beginPath();ctx.ellipse(0,20,160,130,0,-1.2,-1.2+c*6.4);ctx.stroke()}txt('INDEPENDENCE DAY',0,200,36,'#CE1126',{font:'X',stroke:false});ctx.restore();
  popTxt('🎂 128 YEARS!',1300,130,80,'#ffd54a',wt(ls[0],'twenty-eight'),t);popTxt('INVITE: EVERYONE 🌍',1300,940,64,'#fff',wt(ls[1],'EVERYONE'),t)}
 else{B_('phl',330,660,140,t,{mood:moodOf('phl',t,'happy',sh),look:'r'});partyHat(330,660,140);
  rr(1180,120,660,620,26,'#fffbe8','#333',6);txt('PARTY CHECKLIST',1510,180,46,'#CE1126',{stroke:false});
  const items=[['Check','LECHON 🐷',0],['Check','PANCIT (long life!) 🍜',1],['Lumpia','LUMPIA 🌯',0],['halo','HALO-HALO 🍧',0],['cake','GIANT CAKE 🎂',0],['videoke','VIDEOKE 🎤',-1]];
  items.forEach(([w,lab,n],i)=>{const tt=n<0?wt(ls[1],'videoke'):wt(ls[0],w,n);const yy=250+i*82;ctx.globalAlpha=t>=tt?1:.25;txt(lab,1250,yy,40,'#222',{align:'left',font:'X',stroke:false});ctx.globalAlpha=1;if(t>=tt){const k=eB(P(t,tt,.25));ctx.save();ctx.translate(1790,yy);ctx.scale(k,k);txt('✓',0,0,64,'#16a34a',{stroke:false});ctx.restore()}});
  if(t>wt(ls[1],'videoke')){const k=eB(P(t,wt(ls[1],'videoke'),.3));ctx.save();ctx.translate(960,760);ctx.scale(k,k);videoke(0,0,.9,t,{lyric:'♪ MY BIRTHDAY ♪'});ctx.restore()}
  if(ls[2])popTxt('NO VIDEOKE = JUST A MEETING',960,960,64,'#ffd54a',wt(ls[2],'meeting'),t,{rot:-.03})}}
function sceneInvite(t,sh){const ls=SH[sh],t0=SHS[sh].s;let g=ctx.createLinearGradient(0,0,0,1080);g.addColorStop(0,'#5ec8ff');g.addColorStop(1,'#1d7fd1');ctx.fillStyle=g;ctx.fillRect(0,0,1920,1080);
 ctx.fillStyle='rgba(255,255,255,.18)';for(let i=0;i<6;i++){const cx=((rnd(i)*1920+t*30*(1+i*.2))%2300)-200;ctx.beginPath();ctx.ellipse(cx,150+rnd(i*3)*300,160,40,0,0,7);ctx.fill()}
 const codes=Object.keys(C).filter(c=>c!=='phl'&&c!=='tls');for(let i=0;i<36;i++){const st=t0+.8+i*.25;if(t<st)continue;const p=P(t,st,2.6);const a=i*2.4;const x=960+Math.cos(a)*p*1100,y=560+Math.sin(a)*p*650;ctx.save();ctx.translate(x,y);ctx.rotate(Math.sin(t*3+i)*.2);rr(-50,-34,100,68,8,'#fff','#333',3);ctx.strokeStyle='#c4142c';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-50,-34);ctx.lineTo(0,4);ctx.lineTo(50,-34);ctx.stroke();ctx.fillStyle='#e8102e';ctx.beginPath();ctx.arc(0,4,11,0,7);ctx.fill();const im=IMG['flag_'+codes[i%codes.length]];if(im)ctx.drawImage(im,22,-28,22,15);ctx.restore()}
 B_('phl',960,560,150,t,{mood:'happy'});partyHat(960,560,150);
 const l1=ls[1];if(l1){const tp=wt(l1,'plane'),tb=wt(l1,'boat'),tj=wt(l1,'jeepney');if(t>tp)emo('✈️',-150+(t-tp)*700,250,120);if(t>tb)emo('🚢',2050-(t-tb)*400,900,130);if(t>tj){const jx=-250+(t-tj)*330;jeep(jx,940,t)}}
 const n=Math.min(195,Math.floor(P(t,t0+.8,9)*195));txt(`INVITATIONS SENT: ${n}`,960,90,64,'#fff',{sw:10})}
function jeep(x,y,t,lab='INVITATION EXPRESS'){ctx.save();ctx.translate(x,y+Math.sin(t*14)*3);ctx.fillStyle='#d8dde6';ctx.strokeStyle='#111';ctx.lineWidth=4;ctx.beginPath();ctx.roundRect(-150,-110,300,90,12);ctx.fill();ctx.stroke();ctx.fillStyle='#CE1126';ctx.fillRect(-150,-80,300,14);ctx.fillStyle='#0038A8';ctx.fillRect(-150,-62,300,10);ctx.fillStyle='#FCD116';ctx.beginPath();ctx.roundRect(-140,-140,260,30,8);ctx.fill();ctx.stroke();txt(lab,-10,-125,18,'#c4142c',{stroke:false});
 ctx.fillStyle='#c4ccd8';ctx.beginPath();ctx.moveTo(150,-110);ctx.lineTo(210,-70);ctx.lineTo(210,-20);ctx.lineTo(150,-20);ctx.fill();ctx.stroke();ctx.fillStyle='#ffd54a';ctx.beginPath();ctx.ellipse(196,-46,10,8,0,0,7);ctx.fill();ctx.fillStyle='#222';[-90,120].forEach(wx=>{ctx.beginPath();ctx.arc(wx,-16,26,0,7);ctx.fill()});ctx.restore()}
function phone(x,y,w,h,title,sub){ctx.save();ctx.shadowColor='rgba(0,0,0,.5)';ctx.shadowBlur=40;rr(x,y,w,h,50,'#111');ctx.shadowBlur=0;rr(x+16,y+16,w-32,h-32,38,'#eef1f6');rr(x+16,y+16,w-32,120,38,'#0038A8');ctx.fillStyle='#0038A8';ctx.fillRect(x+16,y+80,w-32,56);txt(title,x+w/2,y+70,38,'#fff',{stroke:false});txt(sub,x+w/2,y+112,24,'#cfe0ff',{font:'X',stroke:false});ctx.restore()}
function chatMsg(code,text,x,y,w,k,col='#fff'){ctx.save();ctx.globalAlpha=k;ctx.translate(0,(1-k)*30);ball(code,x+40,y+30,34,{mood:'happy',shadow:false},0);const s=30;const lines_=wrap(text,s,w-160);const h=lines_.length*s*1.2+34;rr(x+90,y,Math.min(w-100,Math.max(...lines_.map(q=>tw(q,s,'X')))+44),h,20,col,'#cdd3dd',2);txt(C[code]?C[code].name:code,x+110,y-14,20,'#567',{align:'left',font:'X',stroke:false});lines_.forEach((q,i)=>txt(q,x+112,y+17+s*.55+i*s*1.2,s,'#111',{align:'left',font:'X',stroke:false}));ctx.restore();return h+44}
function sceneChat(t,sh){const ls=SH[sh];room(t,{tod:'eve'});ctx.fillStyle='rgba(0,0,0,.35)';ctx.fillRect(0,0,1920,1080);const px=1060,py=40,pw=560,ph=1000;phone(px,py,pw,ph,'PINAS BIRTHDAY 🎉','195 members');
 ctx.save();ctx.beginPath();ctx.rect(px+16,py+136,pw-32,ph-152);ctx.clip();const msgs=ls.filter(l=>l.msg&&l.spk!=='n');let items=msgs.map(l=>[l.spk,l.text,l.start]);
 const fl=ls.find(l=>l.msg===6);if(fl){const others=['kor','ind','gbr','deu','esp','can','aus','bra','are','sgp','idn','mys','vnm','che','pol','nzl','chn'];others.forEach((c,i)=>items.push([c,['YES!!','Wouldn\'t miss it! 🎉','Count me in!','Yes po! 🙏','Of course!','See you there!'][i%6],fl.start+i*.18]))}
 let y=py+170;const vis=items.filter(q=>t>=q[2]);let total=0;vis.forEach(q=>total+=wrap(q[1],30,pw-160).length*36+78);const scroll=Math.max(0,total-(ph-200));y-=scroll;
 vis.forEach(q=>{const k=eO(P(t,q[2],.25));y+=chatMsg(q[0],q[1],px+30,y,pw-40,k)});ctx.restore();
 B_('phl',480,640,170,t,{mood:moodOf('phl',t,'happy',sh),look:'r'});partyHat(480,640,170);
 const lp=ls.find(l=>l.spk==='phl');if(lp)spkBubble(lp,t,480,470,{w:760,size:44});
 if(fl&&t>fl.start)popTxt('195 / 195 YES!',480,140,90,'#7cff6b',fl.start+.4,t);
 const sp=ls[ls.length-1];if(sp.spk==='n'&&t>sp.start){ctx.fillStyle=`rgba(0,0,0,${.5*P(t,sp.start,.4)})`;ctx.fillRect(0,0,1920,1080);popTxt('SPOILER: IT WAS NOT.',960,500,110,'#ff4f4f',wt(sp,'it')+.2,t,{rot:-.04})}}
function scenePrep(t,sh){const ls=SH[sh];const wait=sh==='prep_wait';room(t,{tod:wait?'eve':'eve',sky:wait?'dusk':'eve',chairs:{n:6},clock:wait?[6,15]:[6,0]});
 B_('phl',360,660,150,t,{mood:moodOf('phl',t,wait?'normal':'happy',sh),look:wait?'r':'c'});partyHat(360,660,150);
 const lp=ls.find(l=>l.spk==='phl');if(lp)spkBubble(lp,t,360,500,{w:720,size:42});
 if(!wait)popTxt('6:00 PM',1460,300,64,'#fff',ls[0].start,t);
 if(wait){popTxt('6:15 PM',1460,300,64,'#ffd54a',ls[0].start,t);popTxt('* crickets *',1050,560,52,'#fff',ls[0].start+.8,t,{rot:-.05});emo('🦗',1180,470,70);
  const lr=ls[ls.length-1];if(t>lr.start+.6){const sh_=Math.sin(t*60)*6;emo('📱',470+sh_,560,110);popTxt('RING RING!',600,430,56,'#ffd54a',lr.start+.8,t,{rot:.08})}}
 hud(t,P(t,SHS.prep_room.s+1,.5))}
function sceneCall(t,sh){const ls=SH[sh],code=callCode(sh),t0=ls[0].start;const idx=CALLS.indexOf(sh);const declined=DECL.filter(d=>t>=d[1]).map(d=>d[0]);
 const late=Math.min(1,idx/CALLS.length);room(t,{tod:late>.6?'night':'eve',sky:late>.6?'night':late>.3?'dusk':'eve',chairs:{n:6,dec:declined},clock:[6+Math.floor(idx*2.5/20),Math.floor((idx*7.5)%60)],sad:late*.4});
 // phl with phone
 const pm=moodOf('phl',t,idx>10?'sad':'normal',sh);const shk=(ls.find(l=>l.spk==='phl'&&/[A-Z]{3,}.*[!?]/.test(l.text)&&t>l.start&&t<l.start+.5))?Math.sin(t*80)*10:0;
 B_('phl',330+shk,700,140,t,{mood:pm,look:'r'});partyHat(330+shk,700,140);ctx.save();ctx.translate(450,700);ctx.rotate(.3);rr(-26,-50,52,100,10,'#222');rr(-20,-40,40,76,6,'#4fc3ff');ctx.restore();
 // ring before call
 if(t<t0){const k=Math.sin(t*50)*8;emo('📱',460+k,560,100);popTxt('📞 '+C[code==='idn'?'idn':code].name+' CALLING...',700,420,46,'#ffd54a',t0-1.25,t)}
 // window
 const wx=860,wy=120,ww=1000,wh=800;const ink=eO(P(t,t0-.7,.45));const outk=P(t,SHS[sh].e-.45,.45);const ox=(1-ink)*1200+outk*1200;
 ctx.save();ctx.translate(ox,0);ctx.shadowColor='rgba(0,0,0,.6)';ctx.shadowBlur=40;rr(wx-14,wy-70,ww+28,wh+120,40,'#15151c');ctx.shadowBlur=0;
 ctx.save();ctx.beginPath();ctx.roundRect(wx,wy,ww,wh,24);ctx.clip();callBg(code,wx,wy,ww,wh,t,ls[0]);
 if(code==='idn'){B_('idn',wx+ww*.25,wy+wh*.58,170,t,{mood:moodOf('idn',t,'happy',sh),look:'r'});B_('mys',wx+ww*.75,wy+wh*.58,170,t,{mood:moodOf('mys',t,'angry',sh),look:'l'})}
 else{let rot=0;const bow=ls.filter(l=>l.gag==='bow'&&t>l.start&&t<l.end+.3);if(bow.length)rot=Math.abs(Math.sin((t-bow[0].start)*5))*.9;
  B_(code,wx+ww/2,wy+wh*.6,210,t,{mood:moodOf(code,t,'normal',sh),look:'c',rot})}
 ctx.restore();
 // header
 const im=IMG['flag_'+code];ctx.save();ctx.beginPath();ctx.arc(wx+40,wy-34,24,0,7);ctx.clip();if(im)ctx.drawImage(im,wx+4,wy-58,72,48);ctx.restore();
 txt(code==='idn'?'INDONESIA + MALAYSIA':C[code].name,wx+80,wy-34,36,'#fff',{align:'left',stroke:false});ctx.fillStyle='#e8102e';ctx.beginPath();ctx.arc(wx+ww-150,wy-34,9,0,7);ctx.fill();const sec=Math.max(0,Math.floor(t-t0));txt(`LIVE 0:${String(sec).padStart(2,'0')}`,wx+ww-80,wy-34,26,'#fff',{font:'X',stroke:false});
 ctx.fillStyle='#e8102e';ctx.beginPath();ctx.arc(wx+ww/2,wy+wh+18,26,0,7);ctx.fill();emo('📞',wx+ww/2,wy+wh+18,28,2.3);
 // stamp
 const st=ls.find(l=>l.stamp);if(st&&t>st.end+.35){const k=P(t,st.end+.35,.18);ctx.save();ctx.translate(wx+ww/2,wy+wh*.45);ctx.rotate(-.18);ctx.scale(2.4-1.4*k,2.4-1.4*k);ctx.globalAlpha=k;ctx.strokeStyle='#e8102e';ctx.lineWidth=14;ctx.strokeRect(-300,-80,600,160);txt('DECLINED',0,4,118,'#e8102e',{stroke:false});ctx.restore()}
 if(code==='ita'&&t>ls[ls.length-1].end){popTxt('STATUS: "ON MY WAY" 🛵',wx+ww/2,wy+wh*.45,64,'#ffd54a',ls[ls.length-1].end+.2,t,{rot:-.08})}
 ctx.restore();
 // bubbles
 ls.forEach(l=>{if(l.spk==='n')return;if(l.spk==='phl')spkBubble(l,t,330,540,{w:640,size:40});else{const bx=code==='idn'?(l.spk==='idn'?wx+ww*.25:wx+ww*.75):wx+ww/2;spkBubble(l,t,bx+ox,wy+wh*.6-230,{w:760,size:40})}});
 // excuse card
 const ec=ls[0].end+.2;if(t>ec&&!window.NOEXC){const k=eB(P(t,ec,.3));ctx.save();ctx.translate(960,1000);ctx.scale(k,k);const s1=`EXCUSE #${idx+1}: ${EXC[code]}`;const sz=fitSize(s1,50,1700);const w=tw(s1,sz)+80;rr(-w/2,-42,w,84,20,'#111','#ffd54a',5);txt(s1,0,2,sz,'#ffd54a',{stroke:false});ctx.restore()}
 // gag overlays
 if(code==='chn'){const l=ls.find(q=>q.gag==='label');if(l&&t>l.start&&t<l.end+2){ctx.save();ctx.fillStyle='rgba(0,0,0,.5)';ctx.fillRect(0,0,1920,1080);const k=eB(P(t,l.start,.3));ctx.translate(560,480);ctx.scale(k,k);balloon(0,-60,140,'#ff4f7b',t,0,0);rr(-150,-40,300,70,10,'#fff','#000',4);txt('MADE IN CHINA',0,-4,38,'#c4142c',{stroke:false});ctx.restore()}}
 hud(t);
}
function sceneMontage(t,sh){const ls=SH[sh];room(t,{tod:'night',chairs:{n:6,dec:CHAIRS},clock:[9,0],sad:.6});ctx.fillStyle='rgba(0,0,0,.45)';ctx.fillRect(0,0,1920,1080);
 const px=1060,py=40,pw=560,ph=1000;phone(px,py,pw,ph,'PINAS BIRTHDAY 🎉','195 members · 0 coming');ctx.save();ctx.beginPath();ctx.rect(px+16,py+136,pw-32,ph-152);ctx.clip();
 const codes=['usa','chn','jpn','kor','ind','gbr','fra','deu','esp','rus','can','aus','bra','are','sgp','idn','mys','vnm','che','pol','nzl'];const words=['Sorry 😢','Can\'t!','Busy 😬','Next time!','Maybe?','Rain check ☔','Oops, forgot 🙈','Can\'t make it','So sorry!!','Next year?'];
 const t1=ls[1].start;let y=py+170;const items=[];for(let i=0;i<40;i++)items.push([codes[i%codes.length],words[i%words.length],t1+i*.3]);const vis=items.filter(q=>t>=q[2]);const scroll=Math.max(0,vis.length*96-(ph-220));y-=scroll;vis.forEach(q=>{y+=chatMsg(q[0],q[1],px+30,y,pw-40,eO(P(t,q[2],.2)),'#ffe4e4')});ctx.restore();
 B_('phl',480,660,170,t,{mood:'sad',look:'r'});partyHat(480,660,170);
 const n=stillComing(t);txt('STILL COMING',480,150,50,'#ffd54a',{sw:8});txt(String(n),480,280,190,n===0?'#ff4f4f':'#fff',{sw:20,scale:n===0?1+.1*Math.exp(-(t-ls[2].start)*3):1})}
function sceneSad(t,sh){const ls=SH[sh];const t0=SHS.sad_room.s;const melt=P(t,t0,8);const candle=lerp(.5,.03,P(t,t0,10));
 const push=sh==='sad_clock'?1.0:1+P(t,t0,25)*.1;ctx.save();ctx.translate(960,560);ctx.scale(push,push);ctx.translate(-960,-560);
 room(t,{tod:'night',rain:1,dark:.5,candleGlow:1,candle,lit:sh==='sad_room'?1:.6,melt,cold:1,sad:.9,chairs:{n:6,dec:CHAIRS},clock:sh==='sad_clock'?[11,58]:[10,30],vk:sh==='sad_sing'?{lyric:'♪ happy birthday to me ♪',score:t>ls[1].start?100:null}:{off:true}});
 B_('phl',sh==='sad_sing'?1300:760,640,120,t,{mood:'sad',look:sh==='sad_sing'?'r':'c'});partyHat(sh==='sad_sing'?1300:760,640,120,'#7a5a8a');
 if(sh==='sad_sing')emo('🎤',1390,650,60,.4);ctx.restore();
 ls.forEach(l=>{if(l.spk==='phl')spkBubble(l,t,sh==='sad_sing'?1300:760,500,{w:700,size:40})});
 if(sh==='sad_sing'){const l=ls[1];popTxt('PERFECT SCORE: 100 🎉',960,120,64,'#ffd54a',wt(l,'one')+.2,t);popTxt('(to an empty room)',960,210,44,'#fff',wt(l,'empty'),t)}
 if(sh==='sad_clock'){ctx.fillStyle='rgba(0,0,0,.45)';ctx.fillRect(0,0,1920,1080);const k=eB(P(t,SHS[sh].s,.5));ctx.save();ctx.translate(960,500);ctx.scale(k,k);clockFace(0,0,260,11,58);ctx.restore();popTxt('11:58 PM',960,880,110,'#fff',ls[0].start,t)}
 vignette(.7)}
function sceneKnock(t,sh){const ls=SH[sh];const l=ls[0];room(t,{tod:'night',rain:1,dark:.6,candleGlow:.4,candle:.03,lit:0,cold:1,melt:1,sad:.9,chairs:{n:6,dec:CHAIRS},clock:[11,58],door:{light:1,sil:t>wt(l,'knock')}});
 const k1=wt(l,'knock',0),k2=k1+.8;[k1,k2].forEach((kt,i)=>{if(t>kt&&t<kt+1.6){const a=1-P(t,kt+1,.6);txt('KNOCK!',1600+i*60,330+i*90,80,'#ffd54a',{rot:-.1+i*.2,alpha:a,scale:eB(P(t,kt,.2)),sw:12})}});
 const sk=Math.max(...[k1,k2].map(kt=>t>kt&&t<kt+.3?Math.sin(t*90)*6:0));ctx.save();ctx.translate(sk,0);ctx.restore();
 B_('phl',900,640,130,t,{mood:moodOf('phl',t,'sad',sh),look:'r'});partyHat(900,640,130,'#7a5a8a');
 ls.forEach(q=>{if(q.spk==='phl')spkBubble(q,t,900,490,{w:520,size:44})});
 if(t>ls[2].start){const k=.5+.5*Math.sin(t*5);txt('?',1795,250,170,'#ffd54a',{sw:18,scale:.9+.1*k,glow:'#ffd54a'});popTxt('WHO COULD IT BE?',960,120,90,'#fff',ls[2].start+.5,t)}
 vignette(.75)}
function outsideSea(x,y,w,h,t){const g=ctx.createLinearGradient(0,y,0,y+h);g.addColorStop(0,'#0b1033');g.addColorStop(1,'#24306b');ctx.fillStyle=g;ctx.fillRect(x,y,w,h);ctx.fillStyle='#163a6b';ctx.fillRect(x,y+h*.55,w,h*.45);emo('⛵',x+w*.7,y+h*.55,50);ctx.fillStyle='#f5f0d6';ctx.beginPath();ctx.arc(x+w*.25,y+h*.2,18,0,7);ctx.fill()}
function sceneReveal(t,sh){const ls=SH[sh];const t0=SHS.reveal_tls.s;const op=eO(P(t,t0+.6,1));const gift=sh==='reveal_gift';
 const zoom=gift?1.25:lerp(1.35,1.15,eIO(P(t,t0,3)));const fx=Math.min(gift?1250:1560,1920-960/zoom);ctx.save();ctx.translate(960,540);ctx.scale(zoom,zoom);ctx.translate(-fx,-560);
 room(t,{tod:'night',rain:1,dark:.45-.1*op,candleGlow:.6,candle:.03,lit:0,cold:1,melt:1,sad:.8,chairs:{n:6,dec:CHAIRS},clock:[11,58],door:{open:op,outsideFn:outsideSea}});
 // light flood
 if(op>0){ctx.save();ctx.globalCompositeOperation='lighter';const g=ctx.createRadialGradient(1795,600,20,1795,600,500);g.addColorStop(0,`rgba(255,220,160,${.35*op})`);g.addColorStop(1,'rgba(255,220,160,0)');ctx.fillStyle=g;ctx.fillRect(0,0,1920,1080);ctx.restore()}
 const tk=eO(P(t,t0+1.2,1.2));const tx=gift?1520:lerp(1795,1640,tk),ty=700;B_('tls',tx,ty,92,t,{mood:moodOf('tls',t,'happy',sh),look:'l',alpha:P(t,t0+1,.6)});drops(tx,ty,92,t);
 if(gift){ctx.save();ctx.translate(tx-120,ty+20);ctx.rotate(-.2);rr(-48,-60,96,120,12,'#7a4a2a','#2a1a0a',4);txt('KAPE',0,-10,28,'#ffd54a',{stroke:false});txt('☕',0,30,30,'#fff',{stroke:false});ctx.restore();drops(tx-120,ty+10,60,t+1)}
 B_('phl',gift?1200:1250,640,120,t,{mood:moodOf('phl',t,'sad',sh),look:'r'});partyHat(gift?1200:1250,640,120,'#7a5a8a');ctx.restore();
 // bubbles in screen coords
 const toS=(x,y)=>[(x-fx)*zoom+960,(y-560)*zoom+540];
 ls.forEach(l=>{if(l.spk==='tls'){const[sx,sy]=toS(tx,ty-100);spkBubble(l,t,sx,sy,{w:720,size:42})}if(l.spk==='phl'){const[sx,sy]=toS(gift?1200:1250,520);spkBubble(l,t,sx,sy,{w:640,size:42})}});
 if(!gift){nameTag('tls',960,90,ls[1].start,t);const lf=ls[2];if(t>lf.start){const k=eB(P(t,lf.start,.4));ctx.save();ctx.translate(330,420);ctx.scale(k,k);rr(-270,-150,540,300,24,'rgba(10,10,30,.85)','#ffd54a',5);txt('TIMOR-LESTE',0,-95,46,'#ffd54a',{stroke:false});['Independent since 2002','Population: ~1.4 million','Capital: Dili'].forEach((s,i)=>txt(s,0,-25+i*55,34,'#fff',{font:'X',stroke:false}));ctx.restore()}
  const sw=ls.find(l=>/SWAM/.test(l.text));if(sw)popTxt('🏊 HE SWAM?!',960,960,70,'#ffd54a',sw.start+.1,t)}
 vignette(.5)}
function sceneFlash(t,sh){const ls=SH[sh];if(sh==='flash_1999'){ctx.save();ctx.filter='sepia(.45) contrast(1.05)';let g=ctx.createLinearGradient(0,0,0,1080);g.addColorStop(0,'#87b7d8');g.addColorStop(1,'#d9c28a');ctx.fillStyle=g;ctx.fillRect(0,0,1920,1080);ctx.fillStyle='#6a8a4a';ctx.beginPath();ctx.moveTo(0,700);ctx.quadraticCurveTo(500,520,1000,650);ctx.quadraticCurveTo(1500,560,1920,680);ctx.lineTo(1920,1080);ctx.lineTo(0,1080);ctx.fill();
  ball('tls',960,780,70,{mood:'sad',look:'u'},t);ball('phl',700,700,150,{mood:'normal',look:'r'},t);unHelmet(700,700,150);ball('phl',1240,720,130,{mood:'normal',look:'l'},t);unHelmet(1240,720,130);ctx.restore();
  for(let i=0;i<120;i++){ctx.fillStyle=`rgba(0,0,0,${.15*rnd(i+Math.floor(t*24))})`;ctx.fillRect(1920*rnd(i*3+Math.floor(t*24)),1080*rnd(i*7+Math.floor(t*24)),3,3)}
  popTxt('1999',960,140,140,'#fff3c4',SHS[sh].s+.3,t);popTxt('FILIPINO PEACEKEEPERS 🇵🇭',960,260,58,'#fff',wt(ls[0],'peacekeepers'),t);
  if(ls[1])popTxt('A FILIPINO GENERAL LED THE UN FORCE',960,960,52,'#ffd54a',ls[1].start+.3,t);vignette(.8);return}
 // present: hug
 room(t,{tod:'night',dark:.35,candleGlow:.5,candle:.03,lit:0,cold:1,melt:1,sad:.6,clock:[11,58],door:{open:1,outsideFn:outsideSea}});
 const hg=ls[1]?eIO(P(t,ls[1].end,1)):0;const ax=lerp(1250,1060,hg),bx=lerp(1560,1210,hg);B_('phl',ax,640,120,t,{mood:moodOf('phl',t,'sad',sh),look:'r'});partyHat(ax,640,120,'#7a5a8a');B_('tls',bx,668,92,t,{mood:moodOf('tls',t,'normal',sh),look:'l'});
 if(hg>.8){for(let i=0;i<6;i++){const ph=(t*.5+i/6)%1;ctx.save();ctx.globalAlpha=1-ph;emo('❤️',1140+Math.sin(i*2+t)*80,520-ph*260,40+ph*20);ctx.restore()}}
 ls.forEach(l=>{if(l.spk==='tls')spkBubble(l,t,bx,560,{w:720,size:42});if(l.spk==='phl')spkBubble(l,t,ax,510,{w:520,size:44})});
 if(ls[2]&&t>ls[2].start){const k=eB(P(t,ls[2].start,.4));ctx.save();ctx.translate(960,170);ctx.scale(k,k);rr(-480,-90,960,180,26,'rgba(10,20,60,.9)','#ffd54a',5);txt('2025: TIMOR-LESTE JOINS ASEAN',0,-28,50,'#ffd54a',{stroke:false});txt('the 11th member',0,38,38,'#fff',{font:'X',stroke:false});ctx.restore()}
 vignette(.5)}
function sceneParty(t,sh){const ls=SH[sh];const t0=SHS.party_go.s;const on=SH.party_go[1].start;const lit=t>on?1:0;
 room(t,{tod:'night',fw:t>on,dark:lit?0:.35,candle:t>on?1:.03,lit,chairs:{n:6,dec:CHAIRS},clock:[11,59],door:{open:1,outsideFn:outsideSea},vk:{lyric:'♪ HAPPY BIRTHDAY ♪'}});
 if(t>on){confetti(t,1);ctx.save();ctx.globalCompositeOperation='lighter';['#ff4fd8','#4fc3ff','#ffd54a'].forEach((c,i)=>{ctx.fillStyle=hexA(c,.12);ctx.beginPath();ctx.moveTo(400+i*560,0);ctx.lineTo(960+Math.sin(t*1.5+i)*500-120,1080);ctx.lineTo(960+Math.sin(t*1.5+i)*500+120,1080);ctx.fill()});ctx.restore()}
 const hop=t>on?Math.abs(Math.sin(t*Math.PI*1.8))*30:0;
 B_('phl',760,640-hop,130,t,{mood:moodOf('phl',t,'happy',sh),look:'r'});partyHat(760,640-hop,130);B_('tls',1170,668-Math.abs(Math.sin(t*Math.PI*1.8+1))*(t>on?24:0),96,t,{mood:moodOf('tls',t,'happy',sh),look:'l'});partyHat(1170,668-Math.abs(Math.sin(t*Math.PI*1.8+1))*(t>on?24:0),96,'#4fc3ff',.15);
 if(sh==='party_sing'){emo('🎤',870,640,60,.4);emo('🎤',1070,660,50,-.4)}
 ls.forEach(l=>{if(l.spk==='phl')spkBubble(l,t,760,480,{w:620,size:44});if(l.spk==='tls')spkBubble(l,t,1170,540,{w:620,size:44})});
 popTxt('11:59 PM',1460,300,56,'#fff',SHS.party_go.s+.2,t);
 if(sh==='party_sing'){const l=ls[ls.length-1];popTxt('BEST. BIRTHDAY. EVER.',960,120,96,'#ffd54a',l.start,t,{glow:'#ff9a3c'})}}
function sceneMoral(t,sh){const ls=SH[sh];let g=ctx.createLinearGradient(0,0,0,1080);g.addColorStop(0,'#0b1033');g.addColorStop(1,'#3b2c6b');ctx.fillStyle=g;ctx.fillRect(0,0,1920,1080);for(let i=0;i<120;i++){ctx.fillStyle=`rgba(255,255,255,${.3+.6*Math.abs(Math.sin(t+i))})`;ctx.beginPath();ctx.arc(1920*rnd(i*3.1),700*rnd(i*5.3),2,0,7);ctx.fill()}
 fireworksW(t,0,0,1920,600);ctx.fillStyle='#1a1440';ctx.fillRect(0,820,1920,260);ball('phl',880,720,110,{mood:'happy',look:'r'},t);partyHat(880,720,110);ball('tls',1050,745,84,{mood:'happy',look:'l'},t);partyHat(1050,745,84,'#4fc3ff',.15);
 const q1=ls[0],q2=ls[1];if(t>q1.start)txt('Everyone said yes.',960,190,70,'#fff',{alpha:P(t,q1.start,.4),sw:10});if(t>wt(q1,'Only'))txt('Only one showed up.',960,290,70,'#ffd54a',{alpha:P(t,wt(q1,'Only'),.4),sw:10});
 if(q2&&t>wt(q2,'They\'re')){txt('Real friends are the ones',960,430,60,'#fff',{alpha:P(t,wt(q2,'They\'re'),.4),sw:9});txt('who actually come. ❤️',960,510,60,'#ff8aa8',{alpha:P(t,wt(q2,'actually'),.4),sw:9})}}
function sceneNext(t,sh){const ls=SH[sh];const t0=SHS.next_door.s;const op=eO(P(t,t0+1.6,.8));
 room(t,{tod:'morning',chairs:{n:6,dec:CHAIRS},clock:[9,0],sad:.5,candle:.03,lit:0,cold:1,melt:1,door:{open:op,outside:'#9ad9ff'}});
 const crowd=['usa','fra','jpn','kor','ind','gbr','deu','rus','can','aus','bra','esp'];crowd.forEach((c,i)=>{const k=eO(P(t,t0+2+i*.12,.6));const x=lerp(2100,1150+(i%6)*130,k)+(sh==='next_ita'?-80:0),y=600+Math.floor(i/6)*150;ball(c,x,y,62,{mood:moodOf(c,t,i%3?'happy':'normal'),talk:talk(c,t),look:'l'},t);if(k>.5)emo('🎁',x+50,y+45,40)});
 const im_=sh==='next_ita';const ix=im_?lerp(2100,1300,eO(P(t,ls[0].start-.8,.8))):2400;if(im_){B_('ita',ix,800,110,t,{mood:moodOf('ita',t,'happy',sh),look:'l'});emo('🍕',ix-130,820,90)}
 B_('phl',560,650,140,t,{mood:moodOf('phl',t,'normal',sh),look:'r'});B_('tls',380,690,84,t,{mood:'happy',look:'r'});
 ls.forEach(l=>{if(l.spk==='phl')spkBubble(l,t,560,500,{w:620,size:44});else if(l.spk==='tls')spkBubble(l,t,380,600,{w:560,size:40});else if(l.spk==='ita')spkBubble(l,t,ix,680,{w:640,size:44});else{const i=crowd.indexOf(l.spk);spkBubble(l,t,1150+(i%6)*130,560,{w:620,size:42})}});
 const ly=ls.find(l=>/YESTERDAY/.test(l.text));if(ly)popTxt('IT WAS YESTERDAY.',960,120,96,'#ff4f4f',wt(ly,'YESTERDAY'),t,{rot:-.03});
 if(im_){const l=ls.find(q=>/NEXT DAY/.test(q.text));if(l)popTxt('🇮🇹 ARRIVED: 15 HOURS LATE',960,120,70,'#ffd54a',l.end,t)}}
function sceneOutro(t,sh){const ls=SH[sh];room(t,{tod:'day',chairs:{n:6},fw:false});confetti(t,.8,3);ctx.fillStyle='rgba(10,20,60,.55)';ctx.fillRect(0,0,1920,1080);
 B_('phl',700,760,150,t,{mood:'happy',look:'r'});partyHat(700,760,150);B_('tls',920,790,100,t,{mood:'happy',look:'l'});partyHat(920,790,100,'#4fc3ff',.15);
 const k=eB(P(t,ls[0].start,.4));ctx.save();ctx.translate(960,260);ctx.scale(k,k);rr(-700,-160,1400,320,30,'#fff','#ffd54a',8);txt('WHICH COUNTRY ARE YOU?',0,-80,72,'#CE1126',{stroke:false});txt('😬 The one with the EXCUSE',0,10,50,'#222',{font:'X',stroke:false});txt('🏊 or the one who SHOWS UP?',0,80,50,'#0038A8',{font:'X',stroke:false});ctx.restore();
 if(ls[1]&&t>ls[1].start){const k2=eB(P(t,ls[1].start+.5,.4));ctx.save();ctx.translate(1450,780);ctx.scale(k2,k2);rr(-230,-60,460,120,60,'#e8102e');txt('SUBSCRIBE',0,2,60,'#fff',{stroke:false});ctx.restore();emo('👍',1450,620,90*k2)}}
function render(t){ctx.save();const sh=shotAt(t),r=ROOT[sh];ctx.clearRect(0,0,W,H);
 // crash-zoom shake for shouted lines
 const l=curLine(t);let shx=0,shy=0;if(l&&l.spk!=='n'&&/[A-Z]{4,}.*[!?]$/.test(l.text)&&t<l.start+.35){shx=Math.sin(t*95)*7;shy=Math.cos(t*80)*5}ctx.translate(shx,shy);
 if(r==='hook')sceneHook(t,sh);else if(r==='title')sceneTitle(t,sh);else if(r==='plan')scenePlan(t,sh);else if(r==='invite')sceneInvite(t,sh);else if(r==='chat')sceneChat(t,sh);else if(r==='prep')scenePrep(t,sh);
 else if(/^c[a-z]{3}$/.test(r))sceneCall(t,sh);else if(r==='montage')sceneMontage(t,sh);else if(r==='sad')sceneSad(t,sh);else if(r==='knock')sceneKnock(t,sh);else if(r==='reveal')sceneReveal(t,sh);else if(r==='flash')sceneFlash(t,sh);else if(r==='party')sceneParty(t,sh);else if(r==='moral')sceneMoral(t,sh);else if(r==='next')sceneNext(t,sh);else sceneOutro(t,sh);
 ctx.restore();
 // narrator captions
 window.CAPY=H*.9;if(!['moral'].includes(r))captions(t);
 // shot transition flash
 const s0=SHS[sh].s;if(t-s0<.25&&t>.3&&ROOT[sh]!==ROOT[SHORD[Math.max(0,SHORD.indexOf(sh)-1)]]){ctx.fillStyle=`rgba(255,255,255,${.5*(1-(t-s0)/.25)})`;ctx.fillRect(0,0,W,H)}
 const fi=1-P(t,0,.8),fo=P(t,TL.end-2.2,2);if(fi>0||fo>0){ctx.fillStyle=`rgba(0,0,0,${Math.max(fi,fo)})`;ctx.fillRect(0,0,W,H)}}
window.render=render;
