/* El mismo suelo, banda, cráteres, columnas y vacío de WORLD.poder; no incluye gráficos ni IA. */
(function(){
'use strict';
const encuentro=(mapa,id,etapa,infinito)=>mapa==='poder'&&id==='dyspoB'&&etapa===1&&!infinito;
function decor(x,y,D){
 if(x===0&&y===-13)return D.zenobox; // palco fuera de la zona de duelo
 if((x===-7||x===6)&&(y===-7||y===6))return D.pillar;
 if((x===-3&&y===-4)||(x===5&&y===1)||(x===-4&&y===4))return D.tpcrater;
 return null
}
function fuera(x,y,r,I){const dx=x-I.x,dy=y-I.y,R=I.pistaRadio-r;return dx*dx+dy*dy>R*R+.001}
function devolver(o,r,I){if(!fuera(o.x,o.y,r,I))return 0;
 const dx=o.x-I.x,dy=o.y-I.y,k=(I.pistaRadio-r-.01)/Math.hypot(dx,dy);o.x=I.x+dx*k;o.y=I.y+dy*k;return 1
}
function draw(ctx,I,cx,cy,VW,VH,t,T,tiles,D,ground,decorVivo){
 const px=I.x-cx,py=I.y-cy,R=I.pistaRadio,wf=Math.floor(t*3)%4;
 const ax=Math.floor(-px/T)-1,ay=Math.floor(-py/T)-1,bx=Math.ceil((VW-px)/T)+1,by=Math.ceil((VH-py)/T)+1;
 const ring=(mx,my)=>tiles.tpband[(mx+my)&1];
 // No hay huecos bajo los pies: el núcleo de torneo está intacto. Los cráteres de superficie no bloquean.
 // Exterior oscuro y anillo de losas claras (con marcas en relieve): no dependen de identificar un color.
 for(let y=ay;y<=by;y++)for(let x=ax;x<=bx;x++){
   if(Math.hypot((x+.5)*T,(y+.5)*T)>R-T)ctx.drawImage(tiles.void[(wf+((3*x+y)&3))%4],px+x*T,py+y*T)
 }
 ctx.save();ctx.beginPath();ctx.arc(px,py,R,0,Math.PI*2);ctx.clip();
 for(let y=Math.max(ay,-11);y<=Math.min(by,10);y++)for(let x=Math.max(ax,-11);x<=Math.min(bx,10);x++){
   const h=Math.hypot((x+.5)*T,(y+.5)*T);if(h>R+T)continue;
   const tile=h<47?tiles.tpcore[(x+y)&1]:h>=R-16||Math.abs(h-96)<7?ring(x,y):ground(tiles.tpfloor,x,y);
   ctx.drawImage(tile,px+x*T,py+y*T)
 }
 ctx.restore();
 for(let y=Math.max(-13,ay-2);y<=Math.min(6,by+2);y++)for(let x=Math.max(-7,ax-2);x<=Math.min(6,bx+2);x++){
   const d=decor(x,y,D);if(d)decorVivo(d,x*T+px-d.width/2+8,y*T+py-d.height/2+8,t)
 }
}
window.RecintoDyspo=Object.freeze({encuentro,decor,fuera,devolver,draw});
})();
