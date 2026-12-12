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
