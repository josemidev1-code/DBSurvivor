/* Los cuatro hermanos de Murasaki son personas, no duplicados mágicos:
   https://en.dragon-ball-official.com/news/01_2047.html (relato 62).
   Las parejas, señales y tiempos son una adaptación. Sin recursos nuevos. */
const HERMANOS_MURASAKI=(()=>{
 'use strict';
 const HIT=[.90,2.20],DUR=.24,END=HIT[1]+DUR,REC=1,CD=3.20,R=9,STEP=7,ESC=45;
 // La galería queda tras la franja de madera. Corren por ella sin colisionar ni infligir daño.
 const ENTRA=[0,1.10],PREPARADO=[.67,1.91],VUELVE=.44,SALE=.54;
 const NUMEROS=[[2,6,2,2,7],[6,1,2,4,7],[6,1,2,1,6],[5,5,7,1,1]];
 const cap=(n,a,b)=>Math.max(a,Math.min(n,b)),slots=[0,1];
 const es=(e,isla)=>!!isla?.jardinMurasaki&&e.type==='murasakiB'&&e.boss;
 const at=(a,normal,tang)=>[a.x+a.ex*normal-a.ey*tang,a.y+a.ey*normal+a.ex*tang];
 function dentro(I,x,y,radio){return (x-I.x)**2+(y-I.y)**2<=radio*radio}
 function ruta(e,p,I,rivales,sol,radio){
  const bloquea=(x,y,r)=>!dentro(I,x,y,radio)||sol(x,y,r);
  const cerca=rivales.filter(o=>!o.dead&&!o.crate&&Math.hypot(o.x-p.x,o.y-p.y)<115);
  const ocupado=(x,y,r)=>cerca.some(o=>(o.x-x)**2+(o.y-y)**2<((o.r||6)+r)**2);
  // Primero probar hacia el interior. En el centro, preferir alejarse del jefe.
  const dx=I.x-p.x,dy=I.y-p.y,dc=Math.hypot(dx,dy),bx=dc>65?dx:p.x-e.x,by=dc>65?dy:p.y-e.y;
  const dirs=[[1,0],[0,1],[-1,0],[0,-1],[.7071,.7071],[-.7071,.7071],[-.7071,-.7071],[.7071,-.7071]].sort((a,b)=>(b[0]-a[0])*bx+(b[1]-a[1])*by);
  for(const [ex,ey] of dirs){
   let ok=true;for(let i=0;i<=ESC;i+=3){const x=p.x+ex*i,y=p.y+ey*i;if(bloquea(x,y,5)||ocupado(x,y,6)){ok=false;break}}if(!ok)continue;
   for(const shift of [0,6.5])for(const len of [52,42]){
    const a={x:p.x+ex*shift,y:p.y+ey*shift,ex,ey,len};
    let limpio=true;for(let z=-len;z<=len;z+=2){const [x,y]=at(a,0,z);if(bloquea(x,y,6)){limpio=false;break}}
    if(!limpio)continue;
    for(const z of [-len,len]){const [x,y]=at(a,0,z);if(ocupado(x,y,8)){limpio=false;break}}
    if(limpio)return a
   }
  }return null
 }
 function signo(i){return i?1:-1}
 function galeria(a,i,p,I,sol,r){
  const [x,y]=at(a,0,signo(i)*a.len),dx=x-I.x,dy=y-I.y,rx=x-p.x,ry=y-p.y,ar=Math.atan2(dy,dx);
  let mejor=null;
  for(let k=0;k<32;k++){
   const ang=ar+(k%2?1:-1)*Math.ceil(k/2)*Math.PI/16,nx=Math.cos(ang),ny=Math.sin(ang);
   if(nx*rx+ny*ry<-.001)continue; // El corredor siempre se aproxima desde el lado contrario a Goku.
   const dot=dx*nx+dy*ny,rim=r+8,l=Math.sqrt(Math.max(0,dot*dot+rim*rim-dx*dx-dy*dy))-dot;
   const coste=l+(l<32?(32-l)*2.1:0);if(mejor&&coste>=mejor.coste)continue;
   let ok=true;for(let j=0;j<=l;j+=3){if(sol(x+nx*j,y+ny*j,4)){ok=false;break}}if(!ok)continue;
   // El extremo exterior queda tras el muro, incluso para la cabeza del mayor frame.
   mejor={x,y,nx,ny,l,total:l+62,coste,cx:I.x,cy:I.y,rim}
  }return mejor
 }
 function transito(a,i,t){
  const c=a.galerias?.[i];if(!c)return null;
  const h=HIT[i],vuelta=h+DUR+VUELVE,entra=t<PREPARADO[i],sale=t>=vuelta;
  if(!entra&&!sale)return null;
  const f=entra?cap((t-ENTRA[i])/(PREPARADO[i]-ENTRA[i]),0,1):cap((t-vuelta)/SALE,0,1);
  // Velocidad continua: llegan a su marca y dejan de correr antes del golpe.
  const q=entra?(1-f)*(1-.19*f):f*(.81+.19*f);
  return {x:c.x+c.nx*c.total*q,y:c.y+c.ny*c.total*q,vx:c.nx*(entra?-1:1),f,q,c}
 }
 function pos(a,i,t){
  const camina=transito(a,i,t);if(camina)return [camina.x,camina.y];
  const sign=signo(i),start=HIT[i],q=cap((t-start)/DUR,0,1),v=cap((t-start-DUR)/.44,0,1);
  return at(a,0,sign*(a.len-(a.len+14)*q*(1-v)))
 }
 function distancia(px,py,x0,y0,x1,y1){const dx=x1-x0,dy=y1-y0,n=dx*dx+dy*dy;
  const k=n?cap(((px-x0)*dx+(py-y0)*dy)/n,0,1):0;return Math.hypot(px-x0-k*dx,py-y0-k*dy)}
 function tick(e,dt,p,I,rivales,sol,move,radio,impact){
  const m=e.hermanos||(e.hermanos={cd:1.45,ciclo:0,turno:null});
  if(e.dead||e.stun>0){m.turno=null;m.cd=Math.max(m.cd,1.1);return}
  if(e.powT>0)return;
  const a=m.turno;
  if(!a){m.cd-=dt;const dx=p.x-e.x,dy=p.y-e.y,d=Math.hypot(dx,dy)||1;
   if(d<48||d>118){const sign=d<48?-1:1,step=sign*Math.min(36*dt,Math.abs(d-82));
    const mx=step*dx/d,my=step*dy/d;if(dentro(I,e.x+mx,e.y+my,radio-1))move(e,mx,my,e.r)}
   if(m.cd>0)return;
   const lane=ruta(e,p,I,rivales,sol,radio);if(!lane){m.cd=.35;return}
   m.turno={...lane,galerias:slots.map(i=>galeria(lane,i,p,I,sol,radio)),t:0,impactos:[false,false],ids:m.ciclo%2?[3,4]:[1,2]};m.ciclo++;return
  }
  const old=a.t;a.t+=dt;
  for(const i of slots){const start=HIT[i];
   if(a.impactos[i]||a.t<start||old>=start+DUR)continue;
   const u=pos(a,i,Math.max(start,old)),v=pos(a,i,Math.min(a.t,start+DUR));
   if(distancia(p.x,p.y,...u,...v)<=R){a.impactos[i]=true;
    // Nunca empujar dos veces por un barrido, ni al jugador intangible. Paso sólido y limitado a la arena.
    if(impact(e.dmg*.70)){const sg=-signo(i),mx=-a.ey*STEP*sg,my=a.ex*STEP*sg;
     for(let j=0;j<STEP;j++){const sx=mx/STEP,sy=my/STEP;if(!dentro(I,p.x+sx,p.y+sy,radio)||sol(p.x+sx,p.y+sy,5))break;move(p,sx,sy,5)}
    }}
  }
  if(a.t>=END+REC){m.turno=null;m.cd=CD}
 }
 function miembros(e,list){
  const a=e?.hermanos?.turno;if(!a||e.dead)return;
  for(const i of slots){if(a.t<ENTRA[i]||a.t>=HIT[i]+DUR+VUELVE+(a.galerias?.[i]?SALE:0))continue;const [x,y]=pos(a,i,a.t);
   list.push({x,y,hermanoM:e,i})}
 }
 function gesto(e){
  const a=e.hermanos?.turno;if(!a)return null;if(a.t>=END)return ['Idle',0];
  return a.t<HIT[0]-.45?['Pow',0]:a.t>1.28&&a.t<1.78?['Cast',0]:['Idle',1]
 }
 function guia(g,e,cx,cy){
  const a=e?.hermanos?.turno;if(!a||e.dead)return;const t=a.t,i=t<HIT[0]+DUR?0:1,wait=i?1.28:0;
  if(t<wait||t>=HIT[i]+DUR)return;const sg=signo(i);
  // Un carril activo cada vez; las flechas forman la señal incluso sin color ni destellos.
  g.save();
  // Tres pares de pequeñas marcas al borde del barrido: la anchura usa el mismo R del impacto.
  for(const z of [5,(a.len+14)*.5,a.len+12])for(const side of [-1,1]){
   const [wx,wy]=at(a,side*R,sg*(a.len-z));const x=Math.round(wx-cx),y=Math.round(wy-cy);
   g.fillStyle='#594c48';g.fillRect(x-1,y-1,3,3);g.fillStyle='#d3bb94';g.fillRect(x,y,1,1)
  }
  for(let z=8;z<a.len+12;z+=11){
   const [wx,wy]=at(a,0,sg*(a.len-z)),x=Math.round(wx-cx),y=Math.round(wy-cy);
   const dx=sg*a.ey,dy=-sg*a.ex;g.strokeStyle='#352831';g.lineWidth=3;g.lineCap='round';
   const chevron=()=>{g.beginPath();g.moveTo(x-dx*2-dy*2,y-dy*2+dx*2);g.lineTo(x+dx,y+dy);g.lineTo(x-dx*2+dy*2,y-dy*2-dx*2);g.stroke()};
   chevron();g.strokeStyle=t>=HIT[i]?'#f4d396':'#f1e4c2';g.lineWidth=1;chevron()
  }g.restore()
 }
 function actor(g,o,cx,cy){
  const e=o.hermanoM,a=e.hermanos?.turno;if(!a||!e.spr?.pk)return;
  const i=o.i,t=a.t,h=HIT[i],pre=i?1.28:0,sg=signo(i),x=Math.round(o.x-cx),y=Math.round(o.y-cy);
  const strike=t>=h&&t<h+DUR,regresa=t>=h+DUR,etiqueta=a.ids[i],s=e.spr.pk;
  const camina=transito(a,i,t);
  const key=camina?'Walk':strike?(etiqueta%2?'Attack':'Kick'):regresa?'Walk':t>=pre?'Attack':'Idle';
  const A=s[key]||s.Attack||s.Idle;if(!A?.R?.length)return;
  const vx=camina?camina.vx:a.ey*sg*(regresa?-1:1),left=Math.abs(vx)>.12?vx<0:x>Math.round(a.x-cx);
  const frames=(left?A.L:A.R)||A.R;const idx=camina?Math.min(frames.length*2-1,Math.floor(camina.f*frames.length*2))%frames.length:strike?Math.min(frames.length-1,Math.floor((t-h)*frames.length/DUR)):regresa?Math.floor((t-h-DUR)*12)%frames.length:0;
  const im=frames[idx]||frames[0],z=.62,w=im.width*z,hh=im.height*z;g.save();
  // Solo se recorta al corredor contra su puerta mientras la atraviesa; nunca la guía ni al jugador.
  // El lienzo del luchador siempre es opaco, sin copia espectral ni efecto de disolución.
  if(camina){const c=camina.c,dist=camina.q*c.total,interior=cap((c.l-dist)/24,0,1);
   g.beginPath();g.arc(Math.round(c.cx-cx),Math.round(c.cy-cy),c.rim+interior*50,0,Math.PI*2);g.clip()}
  g.fillStyle='rgba(40,34,37,.45)';g.fillRect(x-5,y-1,10,2);g.drawImage(im,Math.round(x-w/2),Math.round(y-hh),w,hh);
  // Identidad de la pareja sin recolorear hermanos que en la serie son idénticos.
  if(!regresa&&(!camina||camina.f>.76)){const bx=x-3,by=Math.round(y-hh)-9;g.fillStyle='#352b33';g.fillRect(bx,by,7,7);
   g.fillStyle=t>=pre?'#f9deaa':'#cfcbc4';const n=NUMEROS[etiqueta-1];
   for(let f=0;f<5;f++)for(let j=0;j<3;j++)if(n[f]&(4>>j))g.fillRect(bx+2+j,by+1+f,1,1);
   if(t>=pre)g.fillRect(bx,by+8,7,1)}
  g.restore()
 }
 return {es,tick,ruta,galeria,transito,miembros,guia,actor,gesto,pos,HIT,DUR,END,REC,CD,R,ESC}
})();
