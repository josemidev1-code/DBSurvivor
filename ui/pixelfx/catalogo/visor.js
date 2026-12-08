(()=>{'use strict';const $=id=>document.getElementById(id),a=PixelFXCatalogo,cat=$('familia'),ef=$('efecto'),cv=$('vista'),st=$('estado'),mq=matchMedia('(prefers-reduced-motion: reduce)');let token=0;
function stop(){token++;st.textContent='Vista detenida.'}const opt=(s,v)=>s.add(new Option(v,v));
for(const k of new Set(a.ids.map(x=>x.split('/')[0])))opt(cat,k);
function fill(){stop();ef.replaceChildren();for(const id of a.ids.filter(x=>x.startsWith(cat.value+'/')))opt(ef,id)}
const key='animesurvivor-accessibility-v1',seguro=new URLSearchParams(location.search).get('seguro')==='1';function quiet(){if(mq.matches||seguro)return true;try{return JSON.parse(localStorage.getItem(key))?.photosens===true}catch{return true}}function accesible(){stop();$('animar').disabled=quiet();if(quiet())st.textContent='Protección de movimiento o destellos: solo fotogramas estáticos.'}
async function ver(anim){const t=++token;st.textContent='Cargando…';try{const {fx,core}=await a.cargar(ef.value);if(t!==token)return;
const m=fx.meta,v=PixelFXEscena({fx,core}),{w,h,D}=v;cv.width=w;cv.height=h;cv.style.width=Math.min(w*2,640)+'px';const g=cv.getContext('2d'),img=g.createImageData(w,h);
function pintar(){v.dibujar(img.data);g.putImageData(img,0,0)}
if(!anim||quiet()){for(let i=0;i<Math.max(1,Math.ceil(D*.36*30));i++)v.update(1/30);pintar();st.textContent='Fotograma fijo: '+m.name;return}
st.textContent='Reproduciendo: '+m.name;let prev=0;function frame(ts){if(t!==token)return;if(prev)v.update(Math.min(.05,(ts-prev)/1000));prev=ts;pintar();if(!v.terminado())requestAnimationFrame(frame);else st.textContent='Finalizado: '+m.name}requestAnimationFrame(frame)
}catch(e){if(t===token){cv.getContext('2d').clearRect(0,0,cv.width,cv.height);st.textContent='No se pudo mostrar el efecto. '+e.message}}}
cat.onchange=fill;ef.onchange=stop;$('ver').onclick=()=>ver(false);$('animar').onclick=()=>ver(true);$('parar').onclick=stop;mq.addEventListener('change',accesible);addEventListener('storage',e=>{if(e.key===key||e.key===null)accesible()});fill();accesible();
})();
