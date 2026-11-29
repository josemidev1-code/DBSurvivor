/* Panel de revisión de animaciones. No conecta a servicios ni consume créditos. */
(function (root) {
  'use strict';
  const ESTADOS = {
    sin_revisar:'Sin revisar', correcta:'Correcta', mejorable:'Mejorable',
    en_pack:'Encontrada en pack', borrador_local:'Borrador Piskel', sin_material:'No encontrada tras revisar', no_aplica:'No necesaria'
  };
  const PRIORIDADES = { alta:'Alta', media:'Media', baja:'Baja' };
  const PRIORIDAD = {attack:'alta',kick:'alta',ki:'alta',move:'alta',beam:'alta',
    attack2:'media',attack3:'media',kick2:'media',pow:'media',up:'media',hurt:'media',idle:'baja',faint:'baja'};
  const TECNICO = {animada:'Asignada',quieta:'1 fotograma',falta:'Sin asignar'};
  const COSTE = 15, MAX = {pruebas:5,produccion:36,reintentos:10};
  const KEY = 'dbsurvivor-produccion-v1';
  const has = (o,k) => Object.prototype.hasOwnProperty.call(o,k);

  function tareas(dex) {
    return dex.personajes.flatMap(p => p.formas.flatMap(f => dex.anim.filter(([a])=>a!=='portrait')
      .map(([a,n])=>({id:p.id+'/'+f.n+'/'+a, personaje:p.nombre, heroe:p.id, forma:f.nombre,
        n:f.n, anim:a, nombre:n, pack:f.pack||'', tecnico:has(TECNICO,f.animaciones[a])?f.animaciones[a]:'falta',
        prioridad:PRIORIDAD[a]||'media'}))));
  }
  function inicial() {
    return {version:1, revisiones:{}, gasto:{pruebas:0,produccion:0,reintentos:0}};
  }
  function revision(t,s) {
    return s.revisiones[t.id]||{estado:'sin_revisar',prioridad:t.prioridad,nota:'',autorizado:false,cola:false};
  }
  function apta(r) {
    return r.estado==='sin_material' && r.autorizado===true && r.nota.trim().length>0;
  }
  function normalizar(s,ts) {
    if(!s || s.version!==1 || !s.revisiones || typeof s.revisiones!=='object' || Array.isArray(s.revisiones)) throw Error('Copia de producción incompatible.');
    const out=inicial();
    for(const k of Object.keys(MAX)) {
      const v=s.gasto?.[k];
      if(!Number.isInteger(v)||v<0||v>MAX[k]) throw Error('Gasto fuera del presupuesto: '+k);
      out.gasto[k]=v;
    }
    for(const t of ts) {
      if(!has(s.revisiones,t.id))continue;
      const r=s.revisiones[t.id];
      if(!r||!has(ESTADOS,r.estado)||!has(PRIORIDADES,r.prioridad)||typeof r.nota!=='string') throw Error('Revisión inválida: '+t.id);
      const nota=r.nota.trim().slice(0,600);
      if(['en_pack','borrador_local','sin_material','mejorable'].includes(r.estado)&&!nota) throw Error('Falta evidencia: '+t.id);
      const rr={estado:r.estado,prioridad:r.prioridad,nota,autorizado:r.autorizado===true,cola:r.cola===true};
      if(!apta(rr))rr.cola=false;
      out.revisiones[t.id]=rr;
    }
    if(cantidadCola(out)+out.gasto.produccion>MAX.produccion) throw Error('La cola supera la reserva de producción.');
    return out;
  }
  function cantidadCola(s) {return Object.values(s.revisiones).filter(r=>r.cola).length}
  function presupuesto(s) {
    const usadas=Object.values(s.gasto).reduce((a,n)=>a+n,0);
    return {usadas,creditos:usadas*COSTE,saldo:(51-usadas)*COSTE,cola:cantidadCola(s),
      disponibles:MAX.produccion-s.gasto.produccion-cantidadCola(s)};
  }
  function editar(s,t,cambio) {
    const r={...revision(t,s),...cambio};
    return {...s,revisiones:{...s.revisiones,[t.id]:r}};
  }
  function resumen(ts,s) {
    const out={total:ts.length,asignadas:0,quietas:0,faltan:0,revisadas:0,recuperables:0,locales:0,sinMaterial:0};
    for(const t of ts) {
      if(t.tecnico==='animada')out.asignadas++;
      else if(t.tecnico==='quieta')out.quietas++;
      else out.faltan++;
      const r=revision(t,s);
      if(r.estado!=='sin_revisar')out.revisadas++;
      if(r.estado==='en_pack')out.recuperables++;
      if(r.estado==='borrador_local')out.locales++;
      if(r.estado==='sin_material')out.sinMaterial++;
    }
    return out;
  }
  const api={tareas,inicial,revision,apta,normalizar,cantidadCola,presupuesto,editar,resumen,MAX,COSTE};
  if(typeof module!=='undefined'&&module.exports)module.exports=api;
  if(!root.document)return;

  const $=id=>document.getElementById(id);
  const esc=v=>String(v??'').replace(/[&<>"']/g,ch=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
  const ts=tareas(root.DEX), porId=new Map(ts.map(t=>[t.id,t]));
  let s=inicial(), selected=null, pagina=1, lista=[], persistente=true;
  const perPage=30;
  function mensaje(t){$('aviso').textContent=t}
  try {
    const saved=localStorage.getItem(KEY);
    if(saved)s=normalizar(JSON.parse(saved),ts);
  } catch(e){persistente=false;mensaje('No se pudo recuperar el estado local. Importa una copia si la tienes.')}
  function guardar(){
    try {localStorage.setItem(KEY,JSON.stringify(s));persistente=true}
    catch(e){persistente=false}
    $('persistencia').textContent=persistente?'Guardado en este navegador · exporta una copia de seguridad.':'Sin guardado local disponible · exporta la copia antes de cerrar.';
  }
  function aplicar(next,msg){
    try {s=normalizar(next,ts);guardar();mensaje(msg);actualizar();return true}
    catch(e){mensaje(e.message);return false}
  }
  const fArticulo=$('accion');
  root.DEX.anim.filter(a=>a[0]!=='portrait').forEach(([a,n])=>fArticulo.add(new Option(n,a)));
  for(const [k,n] of Object.entries(ESTADOS))$('estado').add(new Option(n,k));
  $('estado').add(new Option('En cola de generación','cola'));
  for(const [k,n] of Object.entries(PRIORIDADES))$('prioridad').add(new Option(n,k));
  $('origen').textContent='Datos de la Dex: '+root.DEX.generado+' · '+root.DEX.personajes.length+' entradas · '+root.DEX.personajes.reduce((n,p)=>n+p.formas.length,0)+' formas catalogadas. No es una lectura en tiempo real de los packs.';
  function actualizar(){
    const r=resumen(ts,s),b=presupuesto(s);
    $('contador-total').textContent=r.total.toLocaleString('es');
    $('contador-pendientes').textContent=r.faltan+r.quietas;
    $('contador-revisadas').textContent=r.revisadas;
    $('contador-recuperables').textContent=r.recuperables;
    $('contador-locales').textContent=r.locales;
    $('contador-sinmaterial').textContent=r.sinMaterial;
    $('saldo').textContent=b.saldo+' / 765';
    $('gasto-total').textContent=b.creditos+' créditos registrados · '+b.usadas+' intentos';
    $('cola-total').textContent=b.cola+' / '+(MAX.produccion-s.gasto.produccion)+' tareas · '+b.cola*COSTE+' créditos previstos';
    $('saldo-bar').style.width=(b.saldo/765*100)+'%';
    for(const k of Object.keys(MAX)){$('gasto-'+k).value=s.gasto[k];$('gasto-'+k).max=MAX[k]}
    pintarLista();pintarDetalle();
  }
  function pintarLista(){
    const q=$('busqueda').value.trim().toLocaleLowerCase('es'),a=$('accion').value,estado=$('estado').value,pt=$('prioridad').value,tec=$('tecnico').value;
    lista=ts.filter(t=>{
      const r=revision(t,s);
      return (!q||(t.personaje+' '+t.forma+' '+t.heroe+' '+t.nombre+' '+t.pack).toLocaleLowerCase('es').includes(q))
        &&(!a||t.anim===a)&&(!pt||r.prioridad===pt)
        &&(!estado||(estado==='cola'?r.cola:r.estado===estado))
        &&(!tec||(tec==='pendiente'?t.tecnico!=='animada':t.tecnico===tec));
    }).sort((a,b)=>{
      const ra=revision(a,s),rb=revision(b,s),rank={alta:0,media:1,baja:2};
      return rank[ra.prioridad]-rank[rb.prioridad] ||
        Number(a.tecnico==='animada')-Number(b.tecnico==='animada') ||
        a.personaje.localeCompare(b.personaje,'es') || a.n-b.n || a.nombre.localeCompare(b.nombre,'es');
    });
    const pages=Math.max(1,Math.ceil(lista.length/perPage));pagina=Math.min(pagina,pages);
    $('resultados').textContent=lista.length+' tareas · página '+pagina+' de '+pages;
    $('prev').disabled=pagina===1;$('next').disabled=pagina===pages;
    $('filas').innerHTML=lista.slice((pagina-1)*perPage,pagina*perPage).map(t=>{
      const r=revision(t,s);
      return '<tr class="'+(t.id===selected?'seleccionada':'')+'"><td><strong>'+esc(t.personaje)+'</strong><small>'+esc(t.forma)+'</small></td><td>'+esc(t.nombre)+'</td>'+
      '<td><span class="tag tecnico-'+t.tecnico+'">'+TECNICO[t.tecnico]+'</span></td>'+
      '<td><span class="tag rev-'+r.estado+'">'+ESTADOS[r.estado]+'</span>'+(r.cola?'<small>En cola</small>':'')+'</td>'+
      '<td class="prioridad-'+r.prioridad+'">'+PRIORIDADES[r.prioridad]+'</td><td><button data-id="'+esc(t.id)+'" class="mini" aria-label="Revisar '+esc(t.personaje+' '+t.forma+' '+t.nombre)+'">Revisar</button></td></tr>';
    }).join('')||'<tr><td colspan="6">No hay tareas con estos filtros.</td></tr>';
  }
  function pintarDetalle(){
    const t=porId.get(selected);
    $('vacio').hidden=!!t;$('detalle').hidden=!t;if(!t)return;
    const r=revision(t,s);
    $('titulo-tarea').textContent=t.personaje+' · '+t.forma;
    $('nombre-tarea').textContent=t.nombre+' · '+TECNICO[t.tecnico];
    $('pack').textContent=t.pack||'Sin pack registrado en la Dex';
    $('dex-enlace').href='index.html#'+encodeURIComponent(t.heroe)+'/'+encodeURIComponent(t.n);
    $('comando').textContent='python herramientas/ver_pack.py "'+t.pack+'"';
    $('revision-estado').innerHTML=Object.entries(ESTADOS).map(([k,n])=>'<option value="'+k+'">'+n+'</option>').join('');
    $('revision-estado').value=r.estado;
    $('revision-prioridad').value=r.prioridad;
    $('nota').value=r.nota;$('autorizado').checked=r.autorizado;
    $('cola').checked=r.cola;$('cola').disabled=!apta(r);
    $('cola-ayuda').textContent=apta(r)?'La cola reserva 15 créditos por tarea. No genera nada automáticamente.':'Solo encola después de revisar el pack y descartar una solución local razonable, con evidencia y derechos.';
    $('detalle').dataset.id=t.id;
  }
  $('filas').addEventListener('click',e=>{
    const b=e.target.closest('button[data-id]');if(!b)return;
    selected=b.dataset.id;pintarLista();pintarDetalle();
    if(root.innerWidth<850)$('detalle').scrollIntoView({behavior:'smooth',block:'start'});
  });
  for(const k of ['busqueda','accion','estado','prioridad','tecnico'])$(k).addEventListener(k==='busqueda'?'input':'change',()=>{pagina=1;pintarLista()});
  $('prev').onclick=()=>{pagina--;pintarLista()};$('next').onclick=()=>{pagina++;pintarLista()};
  $('reiniciar-filtros').onclick=()=>{for(const k of ['busqueda','accion','estado','prioridad','tecnico'])$(k).value='';pagina=1;pintarLista()};
  $('form-revision').onsubmit=e=>{
    e.preventDefault();const t=porId.get(selected);if(!t)return;
    const cambio={estado:$('revision-estado').value,prioridad:$('revision-prioridad').value,nota:$('nota').value.trim(),autorizado:$('autorizado').checked,cola:$('cola').checked};
    if(!apta(cambio))cambio.cola=false;
    if(aplicar(editar(s,t,cambio),'Revisión guardada.'))$('titulo-tarea').focus();
  };
  function habilitarCola(){
    const cand={estado:$('revision-estado').value,nota:$('nota').value,autorizado:$('autorizado').checked};
    $('cola').disabled=!apta(cand);if($('cola').disabled)$('cola').checked=false;
  }
  for(const id of ['revision-estado','nota','autorizado'])$(id).addEventListener(id==='nota'?'input':'change',habilitarCola);
  $('registrar-intento').onclick=()=>{
    const t=porId.get(selected);if(!t||!revision(t,s).cola){mensaje('Primero guarda esta tarea en la cola.');return}
    const next=editar(s,t,{cola:false});
    next.gasto={...s.gasto,produccion:s.gasto.produccion+1};
    aplicar(next,'Intento de producción registrado (15 créditos). Revisa el resultado antes de darlo por correcto.');
  };
  for(const k of Object.keys(MAX))$('gasto-'+k).addEventListener('change',e=>{
    const next={...s,gasto:{...s.gasto,[k]:Number(e.target.value)}};
    if(!aplicar(next,'Gasto manual actualizado.'))e.target.value=s.gasto[k];
  });
  $('exportar').onclick=()=>{
    const blob=new Blob([JSON.stringify(s,null,2)],{type:'application/json'});
    const href=URL.createObjectURL(blob),a=document.createElement('a');
    a.href=href;a.download='dbsurvivor-produccion.json';a.click();setTimeout(()=>URL.revokeObjectURL(href),1000);
    mensaje('Copia de revisión preparada.');
  };
  $('importar').onchange=async e=>{
    const file=e.target.files?.[0];if(!file)return;
    try{if(file.size>3*1024*1024)throw Error('La copia supera 3 MB.');
      const next=JSON.parse(await file.text());
      if(confirm('¿Sustituir las revisiones y el gasto local por esta copia?'))aplicar(next,'Copia importada.');
    }catch(err){mensaje('No se pudo importar: '+err.message)}
    e.target.value='';
  };
  guardar();actualizar();
})(typeof window!=='undefined'?window:globalThis);
