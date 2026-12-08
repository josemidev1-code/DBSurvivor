/* Adaptador local de DBSurvivor. Sin red, eval, guardados ni dependencias. */
(()=>{'use strict';
const base=new URL('./',document.currentScript.src),ids=Object.freeze([...(window.PixelFXRegistro||[])]),permitidos=new Set(ids);
const fuentes=new Map(),lotes=new Map(),urls=new Map();
function registrar(k,dict){if(!/^[a-z0-9-]+$/.test(k))throw Error('Paquete inválido');for(const [p,s] of Object.entries(dict))if(/^src\/(?:core|fx)\/[\w./-]+\.js$/.test(p)&&typeof s==='string')fuentes.set(p,s)}
function paquete(k){if(!lotes.has(k)){const pendiente=new Promise((ok,no)=>{const a=document.createElement('script');a.src=new URL('paquetes/'+k+'.js',base);a.onload=()=>ok();a.onerror=()=>no(Error('Paquete local no disponible: '+k));document.head.append(a)}).catch(e=>{lotes.delete(k);throw e});lotes.set(k,pendiente)}return lotes.get(k)}
async function modulo(p){if(!urls.has(p)){const task=(async()=>{if(!fuentes.has(p)){await paquete(p.startsWith('src/core/')||p.split('/').length<4?'core':p.split('/')[2])}let s=fuentes.get(p);if(!s)throw Error('Fuente no disponible: '+p);
const re=/\bfrom\s*(["'])(\.\.?\/[^"'\n]+)\1/g;
const remap=new Map(await Promise.all([...new Set([...s.matchAll(re)].map(m=>m[2]))].map(async ref=>[ref,await modulo(new URL(ref,new URL(p,'https://pixelfx.invalid')).pathname.slice(1))])));
s=s.replace(re,(m,q,ref)=>'from '+q+remap.get(ref)+q);return URL.createObjectURL(new Blob([s],{type:'text/javascript'}))})();urls.set(p,task);task.catch(()=>urls.delete(p))}return urls.get(p)}
async function cargar(id){if(!permitidos.has(id))throw Error('Efecto desconocido');const [fx,core]=await Promise.all([modulo('src/fx/'+id+'.js'),modulo('src/core/index.js')]);return {fx:await import(fx),core:await import(core)}}
window.PixelFXCatalogo=Object.freeze({ids,cargar,registrar});
})();
