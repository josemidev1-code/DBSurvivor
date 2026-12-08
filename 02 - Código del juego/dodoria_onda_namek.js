/* Firma exclusiva de Dodoria en el primer encuentro de Namek. La onda con las dos palmas
   tras perder de vista a los fugitivos está en el relato 256. El círculo y los tiempos son adaptación.
   https://en.dragon-ball-official.com/news/01_3406.html  Sin sprites nuevos ni proyectiles de bola. */
const DODORIA_NAMEK=(()=>{
'use strict';
const R=22,PRE=1.08,VUELO=.23,GOLPE=PRE+VUELO,VUELTA=.60,CD=4.20;const cap=(n,a,b)=>Math.max(a,Math.min(n,b));
function es(e,s){const i=s?.isl;return !!(e?.boss&&e.type==='dodoria'&&s.map==='namek'&&!s.endless&&s.bossIdx===1&&i?.from==='namek'&&i.map==='namek'&&i.namekDodoria===true)}
function puedeSalir(tx,ty,I,radio,sol){
 // El borde y la nave no encajonan al jugador. Comprobamos la pisada, no solo el centro.
 for(let k=0;k<16;k++){const a=k*Math.PI/8,dx=Math.cos(a),dy=Math.sin(a);let ok=true;
  for(let j=0;j<=R+12;j+=2){const x=tx+dx*j,y=ty+dy*j;if(Math.hypot(x-I.x,y-I.y)>radio||sol(x,y,5)){ok=false;break}}
  if(ok)return true
 }return false
}
function tick(e,dt,p,I,radio,sol,mover,impacto,sonido){
 const m=e.ondaNamek||(e.ondaNamek={cd:1.75,tiro:null,cuenta:0});
 if(e.dead||e.stun>0){m.tiro=null;m.cd=Math.max(m.cd,1.10);return}
 if(e.powT>0||!(dt>0))return;
 let b=m.tiro;if(!b){
  const dx=p.x-e.x,dy=p.y-e.y,d=Math.hypot(dx,dy)||1;
  if(d>93||d<44){const signo=d>93?1:-1,z=signo*Math.min(42*dt,Math.abs(d-68)),mx=dx/d*z,my=dy/d*z;
   if(Math.hypot(e.x+mx-I.x,e.y+my-I.y)<radio-1)mover(e,mx,my,e.r)}
  m.cd-=dt;if(m.cd>0)return;
  if(d<30||d>155||!puedeSalir(p.x,p.y,I,radio,sol)){m.cd=.32;return}
  // Fija la última posición vista, no sigue la esquiva. Solo el impacto contra el suelo es dañino.
  m.tiro={x:p.x,y:p.y,izq:p.x<e.x,t:0,aplicado:false,acerto:false};m.cuenta++;return
 }
 b.t+=dt;
 if(!b.aplicado&&b.t>=GOLPE){
  b.aplicado=true;if(Math.hypot(p.x-b.x,p.y-b.y)<=R){b.acerto=!!impacto(e.dmg*1.25)}sonido?.()
 }
 if(b.t>=GOLPE+VUELTA){m.tiro=null;m.cd=CD}
}
function pose(e){const b=e.ondaNamek?.tiro;if(!b)return null;return b.t<PRE*.48?['Pow',0]:b.t<PRE?['Cast',0]:b.t<GOLPE+.22?['Cast',1]:['Idle',0]}
const oscuro='#322c3e',borde='#f8e6bf',tierra='#9c735c',ambar='#eeb668';
function pix(g,x,y,w,h,c){g.fillStyle=c;g.fillRect(Math.round(x),Math.round(y),w,h)}
function dibujar(g,e,cx,cy,calma){const b=e?.ondaNamek?.tiro;if(!b||e.dead)return;const x=b.x-cx,y=b.y-cy,t=b.t;
 g.save();g.lineCap='butt';
 if(t<=GOLPE+.18){
  // La delimitación es el mismo radio del impacto. Cuatro muescas constantes, también en fotosensibilidad.
  for(let k=0;k<8;k++){const a=k*Math.PI/4+.09;for(const [w,c] of [[2.6,oscuro],[1,borde]]){
   g.beginPath();g.arc(x,y,R,a,a+.44);g.strokeStyle=c;g.lineWidth=w;g.stroke()}}
  for(let k=0;k<4;k++){const a=Math.PI*k/2,qx=Math.cos(a),qy=Math.sin(a);pix(g,x+qx*R-1,y+qy*R-1,3,3,oscuro);pix(g,x+qx*R,y+qy*R,1,1,borde)}
 }
 if(t<GOLPE){
  // El polvo se recoge en el blanco; no dibujar una línea de fuego atravesable entre los dos.
  const k=cap(t/PRE,0,1);for(let i=0;i<4;i++){const a=i*Math.PI/2+.63,r=9-3*k;pix(g,x+r*Math.cos(a)-1,y+r*Math.sin(a)-1,3,2,tierra)}
  if(t>=PRE){const f=cap((t-PRE)/VUELO,0,1),hx=e.x-cx+(b.izq?-10:10),hy=e.y-cy-16;
   // Un solo paquete aéreo con silueta de lágrima, no un abanico de bolas. La sombra está en el destino.
   const px=hx+(x-hx)*f,py=hy+(y-hy)*f-Math.sin(f*Math.PI)*10,ang=Math.atan2(y-hy-Math.cos(f*Math.PI)*31,x-hx);
   g.save();g.translate(Math.round(px),Math.round(py));g.rotate(ang);const forma=(c,n)=>{g.fillStyle=c;g.beginPath();g.moveTo(-11*n,0);g.lineTo(-2*n,-4*n);g.lineTo(3*n,-3*n);g.lineTo(5*n,0);g.lineTo(3*n,3*n);g.lineTo(-2*n,4*n);g.closePath();g.fill()};
   // Dos estelas cortas de palma se reúnen en un frente romo: no es una bola reutilizada.
   const cola=6+14*Math.sin(Math.PI*f);for(const off of [-2.7,2.7]){
    g.beginPath();g.moveTo(-cola,off*1.35);g.lineTo(-3,off*.55);g.strokeStyle=oscuro;g.lineWidth=2.5;g.stroke();
    g.beginPath();g.moveTo(-cola+1,off*1.35);g.lineTo(-3,off*.55);g.strokeStyle=ambar;g.lineWidth=1;g.stroke()}
   forma(oscuro,1.22);forma(ambar,.90);pix(g,0,-1,4,2,'#fff0c8');g.restore()}
 }else{
  const k=cap((t-GOLPE)/VUELTA,0,1);
  // Cuatro surcos cortos abren el suelo; penacho de tierra escalonado bajo los actores.
  // El contorno de peligro permanece fijo. Brillo local y opaco; nunca blanquea el lienzo.
  for(let i=0;i<4;i++){const a=i*Math.PI/2+.29,r=7+9*Math.min(1,k*4),u=Math.cos(a),v=Math.sin(a);
   g.beginPath();g.moveTo(x+2*u,y+2*v);g.lineTo(x+r*.60*u-1.6*v,y+r*.60*v+1.6*u);g.lineTo(x+r*u,y+r*v);g.strokeStyle=k<.79?oscuro:tierra;g.lineWidth=1.5;g.stroke()}
  const alto=(1-k)*Math.min(1,.38+k*5),ancho=7+5*Math.sin(k*Math.PI);
  if(k<.74){for(const [off,h] of [[-.66,9],[-.20,18],[.46,12]]){const xx=x+off*ancho,yy=y-2;
   const pol=(color,z)=>{g.fillStyle=color;g.beginPath();g.moveTo(Math.round(xx-4*z),Math.round(yy));g.lineTo(Math.round(xx-3*z),Math.round(yy-5*alto));
    g.lineTo(Math.round(xx+off*3),Math.round(yy-h*alto*z));g.lineTo(Math.round(xx+2*z),Math.round(yy-h*alto*.65));g.lineTo(Math.round(xx+4*z),Math.round(yy));g.closePath();g.fill()};
   pol(oscuro,1);pol(tierra,.72);if(!calma&&k<.42)pix(g,xx,yy-h*alto*.52,2,2,ambar)}}
  // Brota TIERRA en vez de ocupar toda la pantalla. Los fragmentos no tienen colisión ni daño repetido.
  for(let i=0;i<(calma?5:8);i++){const a=i*2.39+.4,r=7+13*k,qx=x+r*Math.cos(a),qy=y+r*Math.sin(a)-Math.sin(k*Math.PI)*(5+i%3*2);
   if(k>.82&&i%2)continue;pix(g,qx-2,qy-1,4,3,oscuro);pix(g,qx-1,qy-1,2,2,i%2?tierra:ambar)}
  if(k<.40){g.beginPath();g.arc(x,y,4+10*k*Math.PI,0,2*Math.PI);g.lineWidth=1;g.strokeStyle=tierra;g.stroke()}
 }g.restore()
}
return {es,tick,pose,dibujar,puedeSalir,R,PRE,VUELO,GOLPE,VUELTA,CD}
})();
