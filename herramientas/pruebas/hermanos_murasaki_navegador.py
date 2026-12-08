"""Prueba de integración desde el index real. Escenas controladas, no partidas naturales.
Uso: BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/hermanos_murasaki_navegador.py [carpeta_tomas]
"""
import json, os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parents[2]
with sync_playwright() as pw:
 opts=dict(headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files'])
 if os.getenv('BROWSER_BIN'):opts['executable_path']=os.environ['BROWSER_BIN']
 w,h=map(int,os.getenv('MURASAKI_VISTA','760x520').split('x'));browser=pw.chromium.launch(**opts);p=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1);errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.add_init_script("""localStorage.setItem('animesurvivor-accessibility-v1',JSON.stringify({photosens:true,shake:0}));
 const raf=requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>f.name==='loop'?(window.__loop=f,1):raf(f);""")
 p.route('https://**',lambda route:route.abort());p.goto((base/'index.html').as_uri());p.wait_for_function("!!document.querySelector('#start')?.onclick&&!!window.AS&&!!window.__loop",timeout=6000,polling=100)
 p.evaluate("document.querySelector('#start').click();AS.start('goku','musculo');for(const id of ['murasakiB','murasakiE','rrsoldier'])AS.enemySprite(id)")
 p.wait_for_function("['murasakiB','murasakiE','rrsoldier'].every(k=>AS.enemySprite(k).pk?.Idle)")
 p.evaluate("""()=>{window.ensayo=(zona,modo,n,segundo)=>{
  let seed=2177;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
  AS.start('goku','musculo');const s=AS.S,p=AS.P;p.sigs=[];p.moves={};p.order=[];s.spawnT=9999;s.evT=9999;s.ringIdx=5;s.waveIdx=8;s.minute=10;s.t=179.99;AS.enemies().length=0;
  AS.tick(1/30);const e=s.boss,I=s.isl,H=HERMANOS_MURASAKI;if(!H.es(e,I)||I.from!=='musculo'||e.type!=='murasakiB')throw Error('Ruta equivocada');
  const dirs={centro:[0,0],n:[0,-1],s:[0,1],e:[1,0],o:[-1,0]},[nx,ny]=dirs[zona];
  const rad=160;const rim=(x,y)=>Math.hypot(x-I.x,y-I.y)<=166,libre=(x,y,r)=>rim(x,y)&&!AS.solid(x,y,r);
  let loc;for(const mod of [0,.08,-.08,.16,-.16,.22,-.22]){
   const co=Math.cos(mod),si=Math.sin(mod),x=I.x+(zona==='centro'?15:(nx*co-ny*si)*rad),y=I.y+(zona==='centro'?32:(nx*si+ny*co)*rad);
   if(libre(x,y,6)){loc=[x,y];break}
  }if(!loc)throw Error('No hay suelo: '+zona);[p.x,p.y]=loc;
  // El sargento se mantiene en un flanco; el objetivo no está cercado artificialmente.
  const inside=zona==='centro'?[0,-1]:[-nx,-ny],cross=[-inside[1],inside[0]];
  const spots=[];for(const k of [1,-1])for(const a of [32,52,15,68])for(const b of [59,78,94]){
   const x=p.x+inside[0]*a+k*cross[0]*b,y=p.y+inside[1]*a+k*cross[1]*b;
   if(libre(x,y,13)&&!spots.some(q=>Math.hypot(q[0]-x,q[1]-y)<20))spots.push([x,y])}
  if(!spots.length)throw Error('No hay base del jefe');[e.x,e.y]=spots[0];s.banner=null;e.powT=0;e.hermanos={cd:0,ciclo:0,turno:null};e.hp=e.maxhp;e.stun=0;
  const mob=[];for(let i=0;i<32&&mob.length<n;i++){
   const a=(i*.61803398875%1)*Math.PI*2;for(const dist of [110,95,125,83]){
    const x=p.x+Math.cos(a)*dist,y=p.y+Math.sin(a)*dist;
    if(libre(x,y,8)&&Math.hypot(x-e.x,y-e.y)>20&&!mob.some(o=>Math.hypot(x-o.x,y-o.y)<19)){
     const q=AS.spawnAt('rrsoldier',x-p.x,y-p.y);q.x=x;q.y=y;mob.push(q);break}}
  }if(mob.length!==n)throw Error('Solo '+mob.length+' refuerzos');const basePos=mob.map(o=>[+(o.x-I.x).toFixed(2),+(o.y-I.y).toFixed(2)]);
  const key=(type,name)=>dispatchEvent(new KeyboardEvent(type,{code:name,key:name,bubbles:true})),keys=[];
  const nueva=(dx,dy)=>{if(Math.abs(dx)>.35)keys.push(dx>0?'ArrowRight':'ArrowLeft');if(Math.abs(dy)>.35)keys.push(dy>0?'ArrowDown':'ArrowUp');keys.forEach(k=>key('keydown',k))};
  let now=performance.now(),later=0,old=null,poses=0,draws=0,shows=0,health=p.hp,peaks=0,stages=[],hits=[],kept=false,first=null,goodDistance=null;
  const orig=H.actor,guide=H.guia;H.actor=(...args)=>{draws++;return orig(...args)};H.guia=(...args)=>{shows++;return guide(...args)};
  try{for(let frame=0;frame<(segundo?350:132);frame++){
   const pre=e.hermanos.turno;if(pre===first&&pre&&pre.t>=.30&&!kept&&modo==='lado'){nueva(pre.ex,pre.ey);kept=true}if(pre===first&&pre&&pre.t>=1.12&&keys.length){keys.forEach(k=>key('keyup',k));keys.length=0}
   const x=p.x,y=p.y,hp=p.hp,was=pre?pre.impactos.slice():[];
   now+=1000/30;__loop(now);const a=e.hermanos.turno;peaks=Math.max(peaks,AS.eshots().length);
   if(a&&a!==old){first??=a;const min=Math.min(...[0,1].map(i=>Math.hypot(p.x-H.pos(a,i,0)[0],p.y-H.pos(a,i,0)[1])));const salida=a.galerias.map((g,i)=>{if(!g)return null;const arr=H.pos(a,i,i?1.91:.67),d=Math.hypot(p.x-arr[0],p.y-arr[1]);
    return {marca:+d.toFixed(2),distOrigen:+Math.hypot(p.x-g.x-g.nx*g.total,p.y-g.y-g.ny*g.total).toFixed(2),pasillo:+g.l.toFixed(2)}});stages.push({ids:a.ids.slice(),f:frame,min:+min.toFixed(2),salida,dir:[a.ex,a.ey],len:a.len});old=a}
   if(a===first&&a){if(goodDistance==null&&(p.x-loc[0])*a.ex+(p.y-loc[1])*a.ey>20)goodDistance=a.t;
    for(let i=0;i<2;i++)if(a.impactos[i]&&!was[i])hits.push({i,t:a.t,push:+Math.hypot(x-p.x,y-p.y).toFixed(3),damage:+(hp-p.hp).toFixed(3)})}
   if(a)poses++;else if(first&&draws)later++;
   if(!segundo&&first&&later>=2)break
  }}finally{keys.forEach(k=>key('keyup',k));H.actor=orig;H.guia=guide}
  return {zona,modo,n,ids:e.type,f:!!I.jardinMurasaki,stages,hits,goodDistance,health:+(health-p.hp).toFixed(2),draws,shows,poses,later,peakShots:peaks,basePos,dist:Math.round(Math.hypot(loc[0]-I.x,loc[1]-I.y))}
 };}""")
 final=[]
 for zone in ('centro','n','e','s','o'):
  for action in ('quieto','lado'):
   r=p.evaluate('([a,b,c])=>ensayo(a,b,c,false)',[zone,action,8]);print(json.dumps(r,ensure_ascii=False),flush=True);final.append(r)
   assert r['f'] and r['n']==8 and r['stages'] and r['stages'][0]['ids']==[1,2],(zone,action,r)
   assert all(g and g['marca']>=39 and g['distOrigen']>=95 and g['pasillo']>15 for g in r['stages'][0]['salida']),(zone,action,r)
   assert r['stages'][0]['min']>=95 and r['draws']>20 and r['shows']>10,(zone,action,r)
   if action=='lado': assert r['hits']==[] and r['goodDistance'] is not None and r['goodDistance']<.90,(zone,action,r)
   else: assert len(r['hits'])>=1 and any(x['damage']>0 and x['push']>4 for x in r['hits']),(zone,action,r)
  assert final[-1]['basePos']==final[-2]['basePos']
 r=p.evaluate('ensayo("centro","lado",0,true)');print('dos relevos',r['stages'],r['draws'],r['peakShots'])
 assert len(r['stages'])>=2 and [x['ids'] for x in r['stages'][:2]]==[[1,2],[3,4]] and r['stages'][1]['f']-r['stages'][0]['f']>=198
 assert r['peakShots']==0
 scope=p.evaluate("""()=>{const h=HERMANOS_MURASAKI,leader={type:'murasakiB',boss:true},I={x:0,y:0,jardinMurasaki:true};
 const cage=Array.from({length:8},(_,i)=>({x:18*Math.cos(Math.PI*i/4),y:18*Math.sin(Math.PI*i/4),r:8}));
 return [h.es(leader,I),h.es(leader,{}),h.es({type:'murasakiE',boss:false},I),h.es({type:'raditz',boss:true},I),h.ruta({...leader,x:55,y:0},{x:0,y:0},I,cage,()=>false,166)===null]}
 """)
 assert scope==[True,False,False,False,True];assert errors==[],errors
 real=p.evaluate("""()=>{const out=[];for(const map of ['kame','musculo']){
   AS.start('goku',map);const s=AS.S;s.spawnT=9999;s.evT=9999;s.ringIdx=5;s.waveIdx=8;s.minute=10;
   s.bossIdx=map==='musculo'?2:1;AS.spawnBoss('murasakiB',false);const e=s.boss;e.spd=0;e.x=s.isl.x-52;e.y=s.isl.y+40;AS.P.x=s.isl.x+40;AS.P.y=s.isl.y+40;e.aiT=.15;
   let balls=0;for(let i=0;i<60;i++){AS.tick(1/30);balls=Math.max(balls,AS.eshots().filter(o=>o.k==='ball').length)}out.push([!!e.hermanos,!!s.isl.jardinMurasaki,e.ai,balls])}return out}""")
 assert all(not x[0] and not x[1] and x[2]=='spiral' and x[3]>0 for x in real),real
 timing=p.evaluate("""()=>{AS.start('goku','musculo');const s=AS.S,p=AS.P;s.t=179.99;s.spawnT=9999;s.ringIdx=5;s.waveIdx=8;s.minute=10;AS.tick(1/30);const e=s.boss,I=s.isl;const born=s.t;
   let first=null,banner=null;for(let i=0;i<240&&!first;i++){AS.tick(1/30);if(e.hermanos?.turno){first=s.t-born;banner=s.banner?.t||0}}return [first,banner]}""")
 assert timing[0] and timing[0]>=3.0 and timing[1]<=0,timing
 print('Fuera del jardín: espiral conserva balas, sin hermanos.',real,'Primera señal sin cartel de llegada',timing)
 muestra=p.evaluate("""()=>{const A=AS,I=A.S.isl,H=HERMANOS_MURASAKI,datos={parejas:0,caminos:0,perdidos:0,pasos:0,menor:1000,fallos:0,choques:0};
 for(const rad of [0,30,62,95,130,148,160])for(let n=0;n<(rad?32:1);n++){
   const ang=n*Math.PI/16,p={x:I.x+rad*Math.cos(ang),y:I.y+rad*Math.sin(ang)};if(A.solid(p.x,p.y,5))continue;
   const a=H.ruta({x:I.x+62,y:I.y+85},p,I,[],A.solid,166);if(!a)continue;datos.parejas++;
   a.galerias=[0,1].map(i=>H.galeria(a,i,p,I,A.solid,166));
   for(let i=0;i<2;i++){const c=a.galerias[i];if(!c){datos.perdidos++;continue}datos.caminos++;
    for(let n=0;n<=120;n++){const q=n/120,t1=(i?1.10:0)+(i?.81:.67)*q,t2=H.HIT[i]+H.DUR+.44+.54*(1-q);
     const [x,y]=H.pos(a,i,t1),[v,w]=H.pos(a,i,t2);datos.pasos++;
     if(Math.hypot(x-v,y-w)>9)datos.fallos++;
     if(A.solid(x,y,4))datos.choques++;
     datos.menor=Math.min(datos.menor,Math.hypot(x-p.x,y-p.y))
    }
   }
 }return datos}""")
 print('Accesos desde la galería en el suelo del mapa:',muestra)
 assert muestra['parejas']>110 and muestra['caminos']>220 and muestra['menor']>=39 and not any(muestra[k] for k in ['perdidos','fallos','choques']),muestra

 if len(sys.argv)>1:
  # Para la entrega se graba otra entrada real: no recolocar ni invocar hermanos o jefe.
  # Saltamos el reloj hasta el hito y desactivamos las técnicas automáticas para aislar la coreografía.
  out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
  clip=p.evaluate("""()=>{let seed=4803;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
   AS.start('goku','musculo');const s=AS.S,p=AS.P;s.t=179.99;s.ringIdx=5;s.waveIdx=8;s.minute=10;s.spawnT=999;p.sigs=[];p.moves={};p.order=[];
   let now=performance.now(),keys=[],f,cycles=0,last=null;const imgs=[[],[]],direcciones=[],boss=[];
   const key=(ev,key)=>dispatchEvent(new KeyboardEvent(ev,{key,code:key,bubbles:true}));const soltar=()=>{keys.forEach(k=>key('keyup',k));keys=[]};
   try{for(let i=0;i<560;i++){const a=s.boss?.hermanos?.turno;if(a&&a!==last){last=a;cycles++;f=0;direcciones.push([a.ex,a.ey]);boss.push([s.boss.x-s.isl.x,s.boss.y-s.isl.y])}
    if(a&&f===9){if(Math.abs(a.ex)>.35)keys.push(a.ex>0?'ArrowRight':'ArrowLeft');if(Math.abs(a.ey)>.35)keys.push(a.ey>0?'ArrowDown':'ArrowUp');keys.forEach(k=>key('keydown',k))}
    if(a&&f===20)soltar();if(a&&f%2===0&&cycles<=2){const c=document.createElement('canvas'),cv=document.querySelector('#game');c.width=cv.width;c.height=cv.height;c.getContext('2d').drawImage(cv,0,0);imgs[cycles-1].push(c)}
    if(a)f++;else if(cycles>=2)break;now+=1000/30;__loop(now)
   }}finally{soltar()}window.__paresCaptura=imgs;return {n:imgs.map(p=>p.length),direcciones,boss}
  }""")
  import base64
  assert min(clip['n'])>=48,clip
  for k,n in enumerate(clip['n']):
   folder=out/f'pareja_{k+1}';folder.mkdir(exist_ok=True)
   for i in range(n): (folder/f'{i:03}.png').write_bytes(base64.b64decode(p.evaluate('([a,b])=>__paresCaptura[a][b].toDataURL().split(",")[1]',[k,i])))
  print('Toma del combate sin recolocaciones:',clip)
 print('Dos relevos, cuatro bordes, ocho refuerzos, salida y contacto: OK');browser.close()
