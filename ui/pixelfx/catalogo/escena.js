/* Previsualización local; los intérpretes de poses solo existen en este visor. */
window.PixelFXEscena=({fx,core})=>{
 const m=fx.meta,b=fx.act?core.actBounds(fx):null,[w,h]=b?[Math.ceil(b.x1-b.x0),Math.ceil(b.y1-b.y0)]:m.size,[x,y]=b?[-b.x0,-b.y0]:m.origin;
 const v=(b?core.createAct:core.createFx)(fx,{x,y}),f=core.createFrame(w,h),D=m.duration||1;
 function dibujar(bytes){core.clearFrame(f);if(b)v.draw(f);else{v.draw(f,'back');if(m.actor)core.drawActor(core.painterFor(f).place(x,y,false),v.options.actor||core.stockActor(),core.actorAlphaOf(fx,v.t,v.options));v.draw(f,'front')}core.composite(f,bytes)}
 return {w,h,D,update:dt=>v.update(dt),dibujar,terminado:()=>m.loop?v.t>=D:v.done()};
};
