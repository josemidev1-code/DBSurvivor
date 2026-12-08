/* Majunior contra Krilin, 23.º torneo / capítulo 173. No se repinta ni escala el brazo.
   La palma dañina se lee del MISMO canvas del atlas 083 que se dibuja arriba del suelo. */
const BRAZO_MAJUNIOR=(()=>{
'use strict';
const PRE=.86,MED=.14,LARGO=.19,VUELTA=.16,REC=.48,CD=2.85,Z=.62,TORSO=14,RJ=3.0;
const cache=new WeakMap;
function es(e,s){const i=s?.isl;return !!(e?.boss&&e.type==='piccoloB'&&s.map==='budokai'&&s.bossIdx===1&&!s.endless&&i?.from==='budokai'&&i.map==='budokai'&&i.budokaiMaJunior===true)}
function manos(o){
 if(!o?.Attack3?.R||o.Attack3.R.length!==3)return null;if(cache.has(o))return cache.get(o);
 const tab={};for(const lado of ['L','R'])for(const j of [1,2]){
  const im=o.Attack3[lado]?.[j];if(!im||im.width!==142||im.height!==46){cache.set(o,null);return null}
  let px;try{px=im.getContext('2d').getImageData(0,0,im.width,im.height).data}catch{cache.set(o,null);return null}const lista=[];
  // Muestrea la mano, nunca los trazos del antebrazo ni el rectángulo transparente del fotograma.
  const c=j===1?110:130;
  for(let col=c;col<c+10;col++)for(let y=14;y<=23;y++){const x=lado==='R'?col:im.width-1-col,k=4*(y*im.width+x);
   if(px[k+3]>180&&px[k+1]>px[k]+8&&px[k+1]>px[k+2]+8)lista.push([(x+.5-im.width/2)*Z,(y+.5-im.height)*Z])}
  if(!lista.length){cache.set(o,null);return null}tab[lado+j]=lista
 }cache.set(o,tab);return tab
}
function indice(t){return t<PRE?0:t<PRE+MED?1:t<PRE+MED+LARGO?2:t<PRE+MED+LARGO+VUELTA?1:0}
function pose(e){const a=e.brazo23?.agarre;return !a?null:['Attack3',indice(a.t)]}
function toca(p,e,lista){return lista.some(([x,y])=>(p.x-e.x-x)**2+(p.y-TORSO-e.y-y)**2<=RJ*RJ)}
function libre(x,y,r,I,radio,sol){return Math.hypot(x-I.x,y-I.y)<radio-r&&!sol(x,y,r)}
function haySalida(p,I,radio,sol){for(const dir of [-1,1]){let ok=true;for(let j=2;j<=16;j+=2)if(!libre(p.x,p.y+dir*j,5,I,radio,sol)){ok=false;break}if(ok)return true}return false}
function tick(e,dt,p,I,radio,sol,mover,impacto,tab){
 const m=e.brazo23||(e.brazo23={cd:1.75,agarre:null,cuenta:0});if(e.dead||e.stun>0){m.agarre=null;m.cd=Math.max(m.cd,1.10);return}
 if(e.powT>0||!(dt>0)||!tab)return;const a=m.agarre;
 if(!a){m.cd-=dt;const actual=e.x<=p.x?1:-1;let dir=actual,tx=p.x-actual*39,ty=p.y+3.5;
  if(!libre(tx,ty,e.r,I,radio,sol)&&libre(p.x+actual*39,ty,e.r,I,radio,sol)){dir=-actual;tx=p.x-39*dir}
  let dx=tx-e.x,dy=ty-e.y,d=Math.hypot(dx,dy);
  // Al cambiar de lado cerca del borde, rodea al luchador en vez de atravesar su cuerpo.
  if(d>1){const u=dx/d,v=dy/d,proy=(p.x-e.x)*u+(p.y-e.y)*v;
   if(proy>1&&proy<d&&Math.abs((p.y-e.y)*u-(p.x-e.x)*v)<21){
    const orden=e.y>p.y?[1,-1]:[-1,1];let paso=null;for(const sy of orden){
     const x=p.x+(e.x>p.x?1:-1)*10,y=p.y+sy*31;if(libre(x,y,e.r,I,radio,sol)){paso=[x,y];break}}
    if(!paso)return;dx=paso[0]-e.x;dy=paso[1]-e.y;d=Math.hypot(dx,dy)||1}}
  if(d>1){const paso=Math.min(47*dt,d);
   const mx=dx/d*paso,my=dy/d*paso;if(Math.hypot(e.x+mx-I.x,e.y+my-I.y)<radio-e.r)mover(e,mx,my,e.r)}
  if(m.cd>0||Math.abs(tx-e.x)>1.2||Math.abs(ty-e.y)>1.2||!haySalida(p,I,radio,sol))return;
  m.agarre={dir,t:0,acerto:false,gastado:false,recogido:0};m.cuenta++;return
 }
 const i=indice(a.t+=dt);
 if(i>0&&a.t<PRE+MED+LARGO&&!a.gastado&&toca(p,e,tab[(a.dir>0?'R':'L')+i])){
  a.gastado=true;a.acerto=!!impacto(e.dmg*.95)
 }
 // Tirón corto únicamente si llegó la mano; no inmoviliza, teletransporta ni arrastra hasta el jefe.
 if(a.acerto&&i>0&&a.t<PRE+MED+LARGO&&a.recogido<3&&toca(p,e,tab[(a.dir>0?'R':'L')+i])&&a.dir*(p.x-e.x)>25){
   const mx=Math.min(3-a.recogido,18*dt);mover(p,-a.dir*mx,0,5);a.recogido+=mx}
 if(a.t>=PRE+MED+LARGO+VUELTA+REC){m.agarre=null;m.cd=CD}
}
function guia(g,e,cx,cy){const a=e.brazo23?.agarre;if(!a||e.dead||a.t>=PRE)return;
 // Las dos rayas cortas acotan SOLO la zona de la palma; no hay rayo continuo ni destellos.
 const x=e.x-cx,y=Math.round(e.y-cy-3.5),s=a.dir;g.save();g.lineWidth=1;
 for(const v of [-1,1]){const yy=y+v*5;for(const [co,w] of [['#27252b',3],['#f5e5bb',1]]){g.strokeStyle=co;g.lineWidth=w;g.beginPath();g.moveTo(Math.round(x+s*24),yy);g.lineTo(Math.round(x+s*39),yy);g.lineTo(Math.round(x+s*42),yy-v*2);g.stroke()}}
 g.restore()
}
function gestoSinAura(e){const a=e.brazo23?.agarre;return !!a&&a.t<PRE+MED+LARGO+VUELTA}
return {es,manos,pose,indice,toca,tick,guia,gestoSinAura,haySalida,PRE,MED,LARGO,VUELTA,REC,CD,TORSO,RJ,Z}
})();
