// Coreografías de enemigo. Ningún temporizador de pared: la pausa, el KO y el aturdimiento cancelan o congelan la acción.
const KAME_ENEMIGOS=(()=>{
 const defs={
  // Cui en Namek, cap. 249: https://en.dragon-ball-official.com/news/01_4036.html
  // Distracción y salva confirmadas; tres tiros, la mirada y sus tiempos son adaptación.
  fintaCui:{clip:'FintaCui',warn:.90,end:.62,cd:4.15,min:60,max:155,y:-13,reach:158,speed:138,r:3,color:'#ffb173',kind:'ball',vfxCom:'hostil',side:[0],times:[0,.16,.32],mul:.48},
  acido:{clip:'Acido',warn:.68,end:.32,cd:5.2,min:55,max:112,y:-18,reach:112,speed:122,r:3,color:'#b9eb6b',kind:'acid',side:[0],times:[0],mul:.65},
  tiro:{clip:'Disparo',warn:.56,end:.31,cd:3.6,min:60,max:155,y:-13,reach:158,speed:145,r:2.5,color:'#ffca77',kind:'laser',side:[0],times:[0],mul:.70},
  rafaga:{clip:'Rafaga',warn:.68,end:.40,cd:3.4,min:60,max:155,y:-13,reach:158,speed:145,r:2.5,color:'#ff967c',kind:'laser',side:[0],times:[0,.16],mul:.55},
  domingo:{clip:'Domingo',warn:.95,end:.50,cd:3.4,min:0,max:220,y:-13,reach:222,speed:173,r:3,color:'#ffca5c',kind:'domingo',side:[1,-1],times:[0],mul:.8}
 };
 const by={saiba:'acido',saibaB:'acido',soldier:'tiro',soldierE:'rafaga',raditz:'domingo',raditzE:'domingo',raditzssjE:'domingo'};
 const FUSE=.86,RADIUS=36,MAX_WARNINGS=2;
 function available(e){return e.type==='cuiE'&&e.fintaNamek?'fintaCui':by[e.type]}
 function izquierda(s){const left=s.ux<0;return s.key==='fintaCui'&&s.t<.30?!left:left}
 function shape(e,dx,dy){const angle=Math.atan2(dy-12-defs[available(e)].y,dx);return [Math.cos(angle),Math.sin(angle)]}
 function lane(def,st,side){
  return def.kind==='domingo'?{dx:st.ux*side,dy:st.uy*side,ox:(st.ux<0?-1:1)*side*10,oy:def.y}
                            :{dx:st.ux,dy:st.uy,ox:st.ux*6-st.uy*side,oy:def.y+st.uy*6+st.ux*side}
 }
 function onda(g,x,y,s){
  // Pulso de palma: silueta abombada y cola de energía, distinta de un láser recto.
  g.save();g.translate(x,y);g.rotate(s.a);
  const poly=(color,points)=>{g.fillStyle=color;g.beginPath();g.moveTo(points[0],points[1]);for(let i=2;i<points.length;i+=2)g.lineTo(points[i],points[i+1]);g.closePath();g.fill()};
  poly('#633c25',[-14,-1,-8,-2,-10,-4,-3,-3,0,-5,4,-3,6,0,4,3,0,5,-4,3,-10,4,-8,2,-14,1]);
  poly('#ffb842',[-11,0,-6,-2,-1,-3,2,-3,4,-1,4,1,1,3,-2,3,-7,1]);
  poly('#fff4b8',[-6,0,-1,-2,2,-1,3,0,1,1,-1,2]);g.restore()
 }
 function cancel(e){if(e.choreo){e.choreo=null;e.choreoCd=1.1}}
 function tick(e,dt,dx,dy,perm,bullets,cap,shoot){
  const key=available(e);if(!key)return;
  const def=defs[key];let st=e.choreo;
  if(e.stun>0||e.dead){cancel(e);return}
  if(!st){
   e.choreoCd=(e.choreoCd??(e.boss?2.1:1.75+(e.anim%2.1)))-dt;
   const d2=dx*dx+dy*dy;
   if(e.choreoCd>0||!perm||d2<def.min**2||d2>def.max**2||e.atk||e.powT>0||bullets+def.side.length>cap)return;
   const [ux,uy]=shape(e,dx,dy);st=e.choreo={key,ux,uy,t:0,fire:0};return
  }
  st.t+=dt;
  for(;st.fire<def.times.length&&st.t>=def.warn+def.times[st.fire];st.fire++){
   if(bullets+def.side.length>cap)continue;
   for(const side of def.side){
    const l=lane(def,st,side),x=e.x+l.ox,y=e.y+l.oy;
    const extra={life:def.reach/def.speed};if(def.vfxCom)extra.vfxCom=def.vfxCom;
    shoot(x,y,Math.atan2(l.dy,l.dx),def.speed,e.dmg*def.mul,def.r,def.color,def.kind,extra);
   }
   bullets+=def.side.length;
  }
  if(st.t>=def.warn+def.end){e.choreo=null;e.choreoCd=def.cd}
 }
 // Índice de celda real con preparación, salida (al mismo tick del disparo) y recuperación.
 function pose(e){
  if(e.fuse!==undefined)return ['Sacrificio',Math.min(3,Math.floor((1-Math.max(0,e.fuse)/FUSE)*4))];
  const s=e.choreo;if(!s)return null;const p=defs[s.key],t=s.t-p.warn;
  if(s.key==='fintaCui')return [p.clip,s.t<.30?0:t<0?1:t<.08?2:t<.16?3:t<.24?4:t<.32?5:t<.47?6:7];
  return [p.clip,t<0?(s.t/p.warn<.36?0:1):s.key==='rafaga'?(t<.08?2:t<.16?3:t<.24?4:5):s.key==='tiro'?(t<.13?2:3):(t<.13?2:t<.26?3:4)]
 }
 // Esta rama no distribuye ningún archivo artístico nuevo: sólo clips del pack que ya carga el juego.
 const bases={
  FintaCui:[['Idle',0],['Cast',0],['Cast',1],['Cast',0],['Cast',1],['Cast',0],['Cast',1],['Idle',1]],
  Acido:[['Idle',0],['Attack2',0],['Beam',0],['Beam',1],['Idle',1]],
  Sacrificio:[['Idle',0],['Attack2',0],['Attack2',1],['Attack',0]],
  Disparo:[['Idle',0],['Cast',0],['Cast',1],['Idle',1]],
  Rafaga:[['Idle',0],['Cast',0],['Cast',1],['Cast',0],['Cast',1],['Idle',1]],
  Domingo:[['Idle',0],['Up',0],['Beam',0],['Beam',1],['Idle',1]]};
 function poseBase(o,guion){const sel=bases[guion[0]]?.[guion[1]];if(!sel)return null;
  const A=o[sel[0]]||o.Cast||o.Attack||o.Idle;if(!A?.R?.length)return null;
  return [A,Math.min(sel[1],A.R.length-1)]
 }
 // Diálogo local del amago: un solo sello estático, sin fuentes web ni destellos.
 // El rabo vincula la exclamación a Cui, no al jefe/HUD. Nunca reemplaza el carril.
 const frasesCui={};
 function bocadilloCui(g,x,y,ancla){
  if(!frasesCui[ancla]){
   const c=document.createElement('canvas');c.width=37;c.height=12;const p=c.getContext('2d');
   const tinta='#292638',papel='#fff3d8';p.fillStyle=tinta;p.fillRect(1,0,35,9);p.fillRect(0,1,37,7);
   p.fillRect(Math.max(0,ancla-4),8,6,2);p.fillRect(ancla-2,10,4,1);p.fillRect(ancla,11,2,1);
   p.fillStyle=papel;p.fillRect(1,1,35,7);p.fillRect(ancla-3,8,4,1);p.fillRect(ancla-1,9,2,1);
   const tipo={F:[7,4,6,4,4],R:[6,5,6,5,5],E:[7,4,6,4,7],Z:[7,1,2,4,7],'¡':[1,0,1,1,1],'!':[1,1,1,0,1]};
   p.fillStyle=tinta;let col=3;for(const ch of '¡FREEZER!'){const w=ch==='!'||ch==='¡'?1:3;
    tipo[ch].forEach((bits,f)=>{for(let j=0;j<w;j++)if(bits&(1<<(w-1-j)))p.fillRect(col+j,2+f,1,1)});col+=w+1}
   frasesCui[ancla]=c
  }
  g.drawImage(frasesCui[ancla],Math.round(x)-ancla,Math.round(y)-15)
 }
 // El texto es ornamental: antes de dibujarlo respeta el HUD, Goku y las marcas
 // reales (también el carril del propio Cui si apunta hacia arriba).
 function anclaVoz(e,x,y,vw,vh,hud,p,rivales,priorizar=true){
  const red=Math.round,top=red(y-(e.dh||e.h||27)-7)-15;
  if(top<(vw/hud<285?55:41)*hud||top+12>=vh)return 0;
  let antes=true;if(priorizar)for(const o of rivales){if(o===e){antes=false;continue}
   if(!o.dead&&o.choreo?.key==='fintaCui'&&o.choreo.t<.62&&Math.abs(o.x-e.x)<52&&Math.abs(o.y-e.y)<26&&
    (o.y<e.y||(o.y===e.y&&antes))&&anclaVoz(o,x+o.x-e.x,y+o.y-e.y,vw,vh,hud,p,rivales,false))return 0;
  }
  for(const a of [20,32,3]){const xx=red(x)-a;if(xx<1||xx+37>=vw)continue;
   const cruza=(cx,cy,w,h)=>xx<cx+w+1&&xx+38>cx&&top<cy+h+1&&top+13>cy;
   if(cruza(x+p.x-e.x-10,y+p.y-e.y-30,20,31))continue;
   let libre=true;for(const o of rivales){const s=o.choreo;if(o.dead||!s)continue;
    const rx=x+o.x-e.x,ry=y+o.y-e.y,alto=o.dh||o.h||27,d=defs[s.key];
    if(o!==e&&cruza(rx-9,ry-alto-9,18,alto+10)){libre=false;break}
    if(!d||s.t>=d.warn)continue;
    for(const dir of d.side){const l=lane(d,s,dir);
     for(let j=12;j<d.reach;j+=13)if(cruza(red(rx+l.ox+l.dx*j)-1,red(ry+l.oy+l.dy*j)-1,4,3)){libre=false;break}
     if(!libre)break
    }if(!libre)break
   }if(libre)return a
  }return 0
 }
 function guide(g,e,x,y,voz) {
  if(e.fuse!==undefined){
   // La misma distancia euclídea que el chequeo de daño. Sin cambios intermitentes de brillo.
   const q=1-Math.max(0,e.fuse)/FUSE;
   g.save();g.lineWidth=2;g.strokeStyle='#35263c';g.beginPath();g.arc(x,y,RADIUS,0,Math.PI*2);g.stroke();
   g.lineWidth=1;g.strokeStyle='#ffae78';g.stroke();g.strokeStyle='#ffe2ad';g.lineWidth=2;g.beginPath();g.arc(x,y,RADIUS-3,-Math.PI/2,-Math.PI/2+Math.PI*2*q);g.stroke();g.restore();return
  }
  const s=e.choreo;if(!s)return;const d=defs[s.key];
  if(s.key==='fintaCui'&&s.fire<3){
   // Tres muescas mantienen legible la longitud de la salva, también sin color o movimiento.
   const yy=Math.round(y-(e.dh||e.h||22)-7);if(s.t<.62){const a=voz?anclaVoz(e,x,y,voz.w,voz.h,voz.hud,voz.p,voz.rivales):20;if(a)bocadilloCui(g,x,yy,a)}g.save();for(let i=s.fire;i<3;i++){const xx=Math.round(x-5+i*4);g.fillStyle='#422d36';g.fillRect(xx-1,yy-1,4,4);g.fillStyle='#ffdc9e';g.fillRect(xx,yy,2,2)}g.restore()
  }if(s.t>=d.warn)return;
  g.save();g.fillStyle=d.color;
  const progress=s.t/d.warn,last=d.reach+6;
  for(const off of d.side){const l=lane(d,s,off),ox=x+l.ox,oy=y+l.oy;
   // Marcas separadas dejan ver balas, gemas, enemigos y suelo entre ellas.
   for(let j=12;j<d.reach;j+=13){
    const px=Math.round(ox+l.dx*j),py=Math.round(oy+l.dy*j);
    g.fillStyle='#372632';g.fillRect(px-1,py-1,4,3);
    g.fillStyle=d.color;g.fillRect(px,py,j/last<progress?2:1,1)
   }
  }g.restore()
 }
 return {available,izquierda,tick,cancel,pose,poseBase,guide,lane,onda,defs,FUSE,RADIUS,MAX_WARNINGS};
})();
