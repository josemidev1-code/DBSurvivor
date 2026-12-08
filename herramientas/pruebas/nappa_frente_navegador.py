"""Juego real, reloj adelantado al hito (no partida completa); disparo natural del jefe, teclas del juego.
En el checkout combinado no hay inyección. `--estudio` SOLO permite prueba mecánica sin terreno aprobado,
marcada explícitamente, y no genera entregables de mapa real.
BROWSER_BIN=/ruta/chromium python herramientas/pruebas/nappa_frente_navegador.py [--gif /salida] [--estudio]
"""
from pathlib import Path
import tempfile,subprocess,sys,os,json,base64,io,argparse
from playwright.sync_api import sync_playwright
ap=argparse.ArgumentParser();ap.add_argument('--gif',type=Path);ap.add_argument('--estudio',action='store_true');a=ap.parse_args();base=Path(__file__).resolve().parents[2]
with sync_playwright() as pw:
 kw=dict(headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files'])
 if os.getenv('BROWSER_BIN'):kw['executable_path']=os.environ['BROWSER_BIN']
 b=pw.chromium.launch(**kw);w,h=map(int,os.getenv('VISTA','760x520').split('x'));page=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1);errores=[]
 page.on('pageerror',lambda e:errores.append(str(e)));page.route('https://**',lambda x:x.abort())
 page.add_init_script("""localStorage.setItem('animesurvivor-accessibility-v1',JSON.stringify({photosens:true,shake:0}));const raf=requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>f.name==='loop'?(window.__loop=f,1):raf(f)""")
 page.goto((base/'index.html').as_uri());page.wait_for_function('!!window.AS&&!!window.__loop',polling=80);page.evaluate("AS.start('goku','tierra');AS.enemySprite('nappa')")
 page.wait_for_function("AS.enemySprite('nappa').pk?.Up && AS.enemySprite('nappa').pk?.Cast",polling=80)
 r=page.evaluate("""()=>{const A=AS,out=[];for(const m of A.maps())for(let j=0;j<5;j++){A.start('goku',m);const s=A.S;s.t=[180,360,540,720,900][j]-.01;s.bossIdx=j;s.spawnT=s.evT=999;s.waveIdx=8;s.ringIdx=5;s.minute=99;A.tick(1/30);
 const e=s.boss,I=s.isl;if(!e||!I)throw Error(m+' sin jefe');if(I.tierraNappa||e.frenteYermo||e.type==='nappa')out.push([m,j+1,e.type,I.map,!!e.frenteYermo])}return out}""");print('120 hitos, ocurrencias Nappa:',r,flush=True)
 assert [x[:3] for x in r]==[['tierra',2,'nappa'],['vegetasei',3,'nappa']],r
 assert not r[1][4] and (r[0][4] or a.estudio),r
 if a.estudio and a.gif:raise RuntimeError('No exportar GIF de un escenario incorrecto')
 control=page.evaluate("""()=>{const out=[];for(const [m,infinito,j,id] of [['vegetasei',false,3,'nappa'],['tierra',true,2,'nappa'],['tierra',false,1,'nappa'],['tierra',false,2,'vegetaB']]){
  const A=AS;A.start('goku',m);const s=A.S,p=A.P;s.bossIdx=j;s.endless=infinito;p.sigs=[];p.moves={};p.order=[];p.iframe=1e4;A.spawnBoss(id,false);
  let ray=false,dash=false,bolas=new Set();for(let i=0;i<30*10;i++){A.tick(1/30);ray||=A.ebeamT()!==null;dash||=s.boss.aiS>0;for(const q of A.eshots())bolas.add(q.k)}
  out.push([m,infinito,j,id,!!s.boss.frenteYermo,dash,ray,[...bolas]])}return out}""")
 assert all(not x[4] and x[5] for x in control),control;print('Controles convencionales:',control,flush=True)
 page.evaluate("""()=>{window.caso=(z,modo,media,estudio)=>{
  let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
  const A=AS,H=NAPPA_YERMO;A.start('goku','tierra');const s=A.S,p=A.P;s.t=359.99;s.bossIdx=1;s.spawnT=s.evT=999;s.ringIdx=5;s.waveIdx=8;s.minute=10;p.sigs=[];p.moves={};p.order=[];A.tick(1/30);
  const e=s.boss,I=s.isl,T=s.t;if(estudio)I.tierraNappa=true;if(!H.es(e,s))throw Error('No es el Nappa correcto');
  const sol=(x,y,r)=>Math.hypot(x-I.x,y-I.y)<=164&&!A.solid(x,y,r);
  if(z!=='director'){const d={n:[0,-1],e:[1,0],s:[0,1],o:[-1,0]}[z];let loc=null,boss=null;
   for(const g of [0,.12,-.12,.24,-.24]){const n=[d[0]*Math.cos(g)-d[1]*Math.sin(g),d[0]*Math.sin(g)+d[1]*Math.cos(g)],x=I.x+n[0]*155,y=I.y+n[1]*155;
    if(!sol(x,y,5))continue;for(const k of [0,28,-28,43,-43]){const xx=x-n[0]*76-n[1]*k,yy=y-n[1]*76+n[0]*k;if(sol(xx,yy,e.r)){loc=[x,y];boss=[xx,yy];break}}if(loc)break}
   if(!loc)throw Error('Sin zona de borde '+z);[p.x,p.y]=loc;[e.x,e.y]=boss}
  const keys=[],tecla=(n,k)=>dispatchEvent(new KeyboardEvent(n,{code:k,key:k,bubbles:true})),sueltos=()=>{keys.forEach(k=>tecla('keyup',k));keys.length=0};
  let gest=null,f=0,primero=null,antes=0,hit=null,dist=null,arranque=null,last=null,now=performance.now(),cuenta=0,render=0,maxBalas=0,beam=false,escapes=null,imagenes=[],tHit=null;
  const old=H.dibujar;H.dibujar=(...q)=>{render++;return old(...q)};
  try{for(let i=0;i<580;i++){const a=e.frenteYermo?.onda;if(a&&a!==last){last=a;cuenta++;if(cuenta===1){primero=a;antes=p.hp;arranque=s.t-T}}
   if(a===primero&&a&&modo==='lado'&&escapes===null&&a.t>=.30){
    const rutas=[[0,-1],[0,1],[1,0],[-1,0],[.7071,.7071],[-.7071,.7071],[-.7071,-.7071],[.7071,-.7071]];
    const d=rutas.filter(([u,v])=>{for(let j=0;j<=42;j+=2)if(!sol(p.x+u*j,p.y+v*j,5)||Math.hypot(p.x+u*j-e.x,p.y+v*j-e.y)<24)return false;
      const [k,l]=H.local(a,p.x+u*42,p.y+v*42);return Math.abs(l)>H.semiancho(k)+4||k>H.FIN+5}).sort((d1,d2)=>Math.abs(a.u*d1[0]+a.v*d1[1])-Math.abs(a.u*d2[0]+a.v*d2[1]))[0];
    if(!d)throw Error('fixture sin lado de teclado en '+z);const [u,v]=d;if(Math.abs(u)>.4)keys.push(u>0?'ArrowRight':'ArrowLeft');if(Math.abs(v)>.4)keys.push(v>0?'ArrowDown':'ArrowUp');keys.forEach(k=>tecla('keydown',k));escapes=d
   }if(a===primero&&a&&a.t>.96)sueltos();
   if(a===primero&&a){if(!gest&&a.t>=.3)gest=H.pose(e);if(a.acerto&&tHit===null)tHit=a.t;
    if(a.t>=H.PRE+H.AVANCE+.06&&hit===null){hit=antes-p.hp;dist=H.local(a,p.x,p.y)}
    if(media&&f++%2===0){const cv=document.querySelector('#game');imagenes.push(cv.toDataURL())}}
   maxBalas=Math.max(A.eshots().length,maxBalas);beam||=A.ebeamT()!==null;
   if(primero&&((media&&!a)||cuenta>1))break;now+=1000/30;__loop(now)
  }}finally{sueltos();H.dibujar=old}
  return {z,modo,arranque,res:primero?.acerto,hp:hit,dist,escapes,cuenta,render,gest,maxBalas,beam,tHit,imagenes}
 }}""")
 for z in ['director','n','e','s','o']:
  for modo in ['quieto','lado']:
   q=page.evaluate('([a,b,c,d])=>caso(a,b,c,d)',[z,modo,bool(a.gif and z=='director'),a.estudio]);im=q.pop('imagenes');print(q,flush=True)
   assert q['res']==(modo=='quieto') and q['hp'] is not None and (q['hp']>2 if modo=='quieto' else q['hp']<=.05),q
   assert q['render']>=24 and q['gest']==['Up',0] and q['arranque']>=3 and not q['beam'] and q['maxBalas']==0,q
   if not im:assert q['cuenta']>=2,q
   if im:
    from PIL import Image,ImageDraw,ImageFont
    a.gif.mkdir(parents=True,exist_ok=True);imgs=[Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))).convert('RGB') for x in im]
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14);out=[]
    for frame in imgs:
     plate=Image.new('RGB',(frame.width,frame.height+27),(30,28,29));plate.paste(frame,(0,27));ImageDraw.Draw(plate).text((9,4),'PRUEBA PRIVADA · NAPPA / '+('IMPACTO' if modo=='quieto' else 'ESQUIVA'),font=font,fill='#eee1cb');out.append(plate)
    out[0].save(a.gif/('Nappa_'+str(w)+'_'+modo+'.gif'),save_all=True,append_images=out[1:],duration=[70,60,70]*(len(out)//3)+[70,60][:len(out)%3],loop=0,disposal=2)
 assert not errores,errores;print('120 hitos localizados; director y 4 bordes; sin balas ni rayo superpuestos.');b.close()
