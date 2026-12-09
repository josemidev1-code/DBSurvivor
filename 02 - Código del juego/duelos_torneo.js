// Dos élites de Kame/Tenkaichi. Pausa con la simulación; ni la X ni el rayo siguen al jugador.
const DUELOS_TORNEO=(()=>{
 const NAM='namE',TAM='tambourineE';
 const cfg={
  namE:{wind:.26,impact:.86,end:1.42,cd:3.35,r:11,range:82,mul:.9},
  tambourineE:{wind:.86,impact:.86,beamEnd:1.02,end:1.54,cd:3.2,r:6,range:117,mul:.85}
 };
 const roots={
  namE:'sprites/07_Personajes_sin_saga_concreta/DeviantArt/477_NAM (LSW-Sprite)/',
  tambourineE:'sprites/07_Personajes_sin_saga_concreta/DeviantArt/467_TAMBOURINE (KrystalDragonX546)/'
 };
 const frames={namE:[4,15,28,23],tambourineE:[0,31,30,3]},images={};
 const is=e=>e.type===NAM||e.type===TAM;
 function prep(id){if(images[id])return;const o=images[id]={};for(const n of frames[id]){
  const im=new Image();im.src=roots[id]+String(n).padStart(3,'0')+'.png';o[n]=im}}
 function pose(id,t){
  if(id===NAM)return t<.26?15:t<.58?28:t<.86?23:t<1.17?15:4;
  return t<.25?0:t<.86?31:t<1.02?30:t<1.24?31:3
 }
 function clear(e,cd){e.duelo=null;e.dueloCd=cd}
 function lane(s,px,py,rad){const dx=px-s.ox,dy=py-s.oy,dot=dx*s.ux+dy*s.uy;
  return dot>=0&&dot<=s.len&&Math.abs(dx*s.uy-dy*s.ux)<=rad}
 function routeFree(x0,y0,x1,y1,r,solid){const len=Math.hypot(x1-x0,y1-y0),steps=Math.max(1,Math.ceil(len/5));
  for(let i=1;i<=steps;i++)if(solid(x0+(x1-x0)*i/steps,y0+(y1-y0)*i/steps,r))return false;
  return true}
 function tick(e,dt,p,allow,boss,solid,hit){
  const id=e.type,d=cfg[id];if(!d)return;prep(id);
  if(e.dead||e.stun>0||boss){if(e.duelo)clear(e,1.3);return}
  let s=e.duelo;
  if(!s){e.dueloCd=(e.dueloCd??(.9+e.anim%1.35))-dt;if(!allow||e.dueloCd>0||e.powT>0)return;
   const dx=p.x-e.x,dy=p.y-e.y,dist=Math.hypot(dx,dy);if(dist>d.range||(id===TAM&&dist<42))return;
   const face=dx<0?-1:1;
   if(id===NAM){
    if(!routeFree(e.x,e.y,p.x,p.y,e.r,solid)){e.dueloCd=.3;return}
    e.duelo={x:e.x,y:e.y,tx:p.x,ty:p.y,t:0,face,hit:false,z:0};
   }else{
    const ox=e.x+face*7,oy=e.y-13,ax=p.x-ox,ay=p.y-12-oy,n=Math.hypot(ax,ay)||1,ux=ax/n,uy=ay/n;
    let len=d.range;for(let i=4;i<=len;i+=4)if(solid(ox+ux*i,oy+uy*i+12,1)){len=i-4;break}
    if(len<18){e.dueloCd=.35;return}
    e.duelo={x:e.x,y:e.y,ox,oy,ux,uy,len,t:0,face,hit:false,z:0};
   }return
  }
  s.t+=dt;
  if(id===NAM){
   const q=Math.min(1,Math.max(0,(s.t-d.wind)/(d.impact-d.wind))),ease=q*q*(3-2*q);
   e.x=s.x+(s.tx-s.x)*ease;e.y=s.y+(s.ty-s.y)*ease;
   s.z=Math.round(32*4*q*(1-q));
   if(!s.hit&&s.t>=d.impact){s.hit=true;if(Math.hypot(p.x-s.tx,p.y-s.ty)<=d.r)hit(e.dmg*d.mul)}
  }else if(!s.hit&&s.t>=d.impact&&s.t<d.beamEnd&&lane(s,p.x,p.y-12,d.r)){s.hit=true;hit(e.dmg*d.mul)}
  if(s.t>=d.end)clear(e,d.cd)
 }
 function velocity(e,dx,dy,dist){
  if(e.duelo||dist<.001)return [0,0];const tam=e.type===TAM;
  // Los dos rivales pueden volver a preparar su técnica; no encadenan además el combo genérico de élite.
  const k=dist<(tam?55:24)?-.58:dist>(tam?88:55)?.83:0;return [dx/dist*e.spd*k,dy/dist*e.spd*k]
 }
 function line(g,x0,y0,x1,y1,col,w,dash){
  g.strokeStyle=col;g.lineWidth=w;g.setLineDash(dash);g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y1);g.stroke()
 }
 function guide(g,e,x,y){
  const s=e.duelo,id=e.type,d=cfg[id],t=s.t;g.save();
  if(id===NAM){if(t>d.impact+.19){g.restore();return}
   const xx=Math.round(x+s.tx-e.x),yy=Math.round(y+s.ty-e.y),r=d.r;
   g.setLineDash([]);g.beginPath();g.arc(xx,yy,r,0,Math.PI*2);g.strokeStyle='#40303a';g.lineWidth=2;g.stroke();g.strokeStyle='#ffcb73';g.lineWidth=1;g.stroke();
   const v=t<d.impact?3+Math.floor(3*t/d.impact):7;
   line(g,xx-v,yy-v,xx+v,yy+v,'#583728',2,[]);line(g,xx-v,yy+v,xx+v,yy-v,'#583728',2,[]);
   if(s.z>1){g.fillStyle='rgba(36,30,42,.35)';g.beginPath();g.ellipse(x,y,5,2,0,0,2*Math.PI);g.fill()}
  }else if(t<d.beamEnd){const ox=x+s.ox-e.x,oy=y+s.oy-e.y,ex=ox+s.ux*s.len,ey=oy+s.uy*s.len,nx=-s.uy,ny=s.ux;
   if(t<d.impact){
    const q=Math.min(3,1+Math.floor(t/.3));g.fillStyle='#56372e';g.fillRect(Math.round(ox-q),Math.round(oy-q),q*2+1,q*2+1);g.fillStyle='#ffd98b';g.fillRect(Math.round(ox-1),Math.round(oy-1),3,3);
   }else{
    for(const side of [-d.r,d.r])line(g,ox+nx*side,oy+ny*side,ex+nx*side,ey+ny*side,'#946034',1,[3,7]);
    line(g,ox,oy,ex,ey,'#5e3a32',5,[]);line(g,ox,oy,ex,ey,'#e39b34',3,[]);line(g,ox,oy,ex,ey,'#fff0aa',1,[])
   }
  }g.restore()
 }
 function draw(g,e,x,y){
  const s=e.duelo;if(!s)return false;const id=e.type,n=pose(id,s.t),im=images[id]?.[n];guide(g,e,x,y);
  if(!im?.complete||!im.naturalWidth)return false;
  const mouth=id===TAM&&n===30,w=mouth?33:im.naturalWidth,h=im.naturalHeight,z=.52;
  g.save();g.translate(Math.round(x),Math.round(y-s.z));g.scale(s.face,1);g.drawImage(im,0,0,w,h,-Math.round((mouth?17:w/2)*z),-Math.round(h*z),Math.round(w*z),Math.round(h*z));g.restore();e.dh=Math.round(h*z)+s.z;return true
 }
 // Solo las dos líneas de aviso cambian de capa. La boca y el rayo siguen dentro del dibujo del actor.
 function avisaCarril(e){return e.type===TAM&&e.duelo&&e.duelo.t<cfg[TAM].impact}
 function carrilFrontal(g,e,x,y){
  const s=e.duelo,ox=x+s.ox-e.x,oy=y+s.oy-e.y,ex=ox+s.ux*s.len,ey=oy+s.uy*s.len,nx=-s.uy,ny=s.ux,r=cfg[TAM].r;
  g.save();for(const side of [-r,r]){const xx=ox+nx*side,yy=oy+ny*side;
   line(g,xx,yy,ex+nx*side,ey+ny*side,'#452e37',2,[3,7]);line(g,xx,yy,ex+nx*side,ey+ny*side,'#ffc460',1,[3,7])}
  g.restore()
 }
 return {cfg,is,tick,velocity,pose,lane,draw,avisaCarril,carrilFrontal};
})();