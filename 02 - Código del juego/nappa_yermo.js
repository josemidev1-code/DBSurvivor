/* Nappa, Tierra, puesto 2. Fuente y licencias del atlas en NAPPA_YERMO.md.
   La onda canónica nace ante el gesto; el frente trapezoidal es una adaptación jugable. */
const NAPPA_YERMO=(()=>{
'use strict';
const INI=10,FIN=122,PRE=1.05,AVANCE=.54,COLA=.53,CD=3.65,ESPESOR=3.5;
const cap=(x,a,b)=>Math.max(a,Math.min(x,b));
function es(e,s){const i=s?.isl;return !!(e?.boss&&e.type==='nappa'&&s.map==='tierra'&&s.bossIdx===2&&!s.endless&&i?.from==='tierra'&&i.tierraNappa===true)}
const semiancho=d=>5+.19*d;
const frente=t=>INI+(FIN-INI)*cap((t-PRE)/AVANCE,0,1);
function local(b,x,y){const dx=x-b.x,dy=y-b.y;return [dx*b.u+dy*b.v,dy*b.u-dx*b.v]}
function barrido(b,x,y,anterior,t){
 if(t<PRE||anterior>PRE+AVANCE)return false;
 const [d,l]=local(b,x,y);return d>=INI&&d<=FIN&&Math.abs(l)<=semiancho(d)&&d>=frente(anterior)-ESPESOR&&d<=frente(t)+ESPESOR
}
function salida(b,p,I,radio,sol){ // No descargar si el jugador queda sin un lado ni retroceso caminable.
 for(let n=0;n<16;n++){const a=n*Math.PI/8,u=Math.cos(a),v=Math.sin(a);
  for(let paso=2;paso<=40;paso+=2){const x=p.x+u*paso,y=p.y+v*paso;if(Math.hypot(x-I.x,y-I.y)>radio||sol(x,y,5)||Math.hypot(x-b.x,y-b.y)<19)break;
   const [d,l]=local(b,x,y);if(d<INI-3||d>FIN+4||Math.abs(l)>semiancho(d)+4)return true}
 }return false
}
function tick(e,dt,p,I,radio,sol,mover,impacto,sonido){
 const m=e.frenteYermo||(e.frenteYermo={cd:1.55,onda:null,cuenta:0});if(e.dead||e.stun>0){m.onda=null;m.cd=Math.max(m.cd,1.0);return}
 if(e.powT>0||!(dt>0))return;const b=m.onda;
 if(!b){const dx=p.x-e.x,dy=p.y-e.y,d=Math.hypot(dx,dy)||1;
  if(d>88||d<44){const z=Math.sign(d-66)*Math.min(45*dt,Math.abs(d-66)),u=dx/d*z,v=dy/d*z;
   if(Math.hypot(e.x+u-I.x,e.y+v-I.y)<radio)mover(e,u,v,e.r)}
  m.cd-=dt;if(m.cd>0)return;
  // El ápice está en Nappa, nunca se teletransporta bajo el jugador.
  const dist=Math.hypot(p.x-e.x,p.y-e.y),b0={x:e.x,y:e.y,u:(p.x-e.x)/(dist||1),v:(p.y-e.y)/(dist||1),t:0,acerto:false,sonado:false};
  if(dist<30||dist>110||!salida(b0,p,I,radio,sol)){m.cd=.28;return}
  m.onda=b0;m.cuenta++;return
 }
 const antes=b.t;b.t+=dt;
 if(!b.sonado&&b.t>=PRE){b.sonado=true;sonido?.()}
 if(!b.gastado&&barrido(b,p.x,p.y,antes,b.t)){b.gastado=true;b.acerto=!!impacto(e.dmg*1.12)}
 if(b.t>=PRE+AVANCE+COLA){m.onda=null;m.cd=CD}
}
function pose(e){const b=e.frenteYermo?.onda;if(!b)return null;return b.t<.15?['Cast',0]:b.t<PRE+AVANCE*.72?['Up',0]:b.t<PRE+AVANCE+.25?['Cast',1]:['Idle',0]}
function dibujar(g,e,cx,cy,calma){const b=e.frenteYermo?.onda;if(!b||e.dead)return;const t=b.t;
 const q=(d,l,h=0)=>[Math.round(b.x-cx+b.u*d-b.v*l),Math.round(b.y-cy+b.v*d+b.u*l-h)];
 const linea=(p,c,w)=>{g.beginPath();p.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.strokeStyle=c;g.lineWidth=w;g.stroke()};
 const pin=(p,c)=>{linea(p,'#29202a',2.8);linea(p,c,1)};
 const tinta='#29202a',luz='#ffe6a1',barro='#a16c45';
 g.save();g.lineCap='butt';g.lineJoin='bevel';
 if(t<PRE+AVANCE){
  // Bordes discontinuos, no rayos: el trazo transversal grueso es el ÚNICO frente dañino.
  const pasado=t<PRE?INI:frente(t);
  for(let d=INI;d<FIN;d+=12){if(d+7<pasado)continue;for(const sign of [-1,1]){const e=Math.min(d+7,FIN);pin([q(d,sign*semiancho(d)),q(e,sign*semiancho(e))],luz)}}
  // Culata y dos muescas de alcance final en vez de cerco completo.
  for(const s of [-1,1])pin([q(FIN-4,s*semiancho(FIN-4)),q(FIN,s*semiancho(FIN)),q(FIN,s*(semiancho(FIN)-4))],luz);
  if(t<PRE){for(const d of [16,49,82]){const h=2+Math.min(1,t/PRE)*1.5;
   pin([q(d,-h),q(d+4,0),q(d,h)],'#d69a58')}}
 }
 if(t>=PRE&&t<=PRE+AVANCE){const d=frente(t),w=semiancho(d);
  // Corte en el suelo exactamente donde evalúa barrido(). El polvo fracturado detrás es decorativo.
  const gajos=calma?5:7,corte=[];for(let i=0;i<=gajos;i++)corte.push(q(d,-w+2*w*i/gajos));
  linea(corte,tinta,4);linea(corte,'#ffc55d',2);
  for(let i=0;i<gajos;i++){const l=-w+(i+.5)*2*w/gajos,alto=(i%3+2)*2;
   pin([q(d-1,l-2),q(d-4,l,alto),q(d-5,l+2,1)],i%2?'#dca66a':'#d18a48')}
 }else if(t>PRE+AVANCE){
  const k=cap((t-PRE-AVANCE)/COLA,0,1);
  // Al cesar el daño no queda ningún contorno luminoso. Escombros pequeños, sin flash ni sacudida.
  for(let i=0;i<(calma?4:6);i++){if(k>.68&&i%2)continue;const l=-22+9*i,p=q(FIN-3-i%3+k*4,l+Math.sign(l)*k*2,Math.sin(k*Math.PI)*(5+i%3*2));g.fillStyle=barro;g.fillRect(p[0]-1,p[1]-1,3,2)}
 }g.restore()
}
return {es,tick,pose,dibujar,barrido,salida,local,semiancho,frente,INI,FIN,PRE,AVANCE,COLA,CD}
})();
