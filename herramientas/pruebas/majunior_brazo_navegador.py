"""Prueba controlada del juego real; no es una partida natural de 3 min.
Comandos en 01 - Guía y documentación/MAJUNIOR_BRAZO.md.
"""
import os,json,argparse,base64,io
from pathlib import Path
from playwright.sync_api import sync_playwright
args=argparse.ArgumentParser();args.add_argument('--gif',type=Path);args.add_argument('--estudio',action='store_true');a=args.parse_args();base=Path(__file__).resolve().parents[2]
assert not (a.gif and a.estudio),'No capturar el escenario incorrecto.'
with sync_playwright() as pw:
 kw=dict(headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files'])
 if os.getenv('BROWSER_BIN'):kw['executable_path']=os.environ['BROWSER_BIN']
 b=pw.chromium.launch(**kw);w,h=map(int,os.getenv('VISTA','760x520').split('x'));page=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1);err=[]
 page.on('pageerror',lambda e:err.append(str(e)));page.route('https://**',lambda x:x.abort());page.add_init_script("""localStorage.setItem('animesurvivor-accessibility-v1',JSON.stringify({photosens:true,shake:0}));const raf=requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>f.name==='loop'?(window.__loop=f,1):raf(f)""")
 page.goto((base/'index.html').as_uri());page.wait_for_function('!!window.AS&&!!window.__loop',polling=80);page.evaluate("AS.start('krilin','budokai');AS.enemySprite('piccoloB')");page.wait_for_function("AS.enemySprite('piccoloB').pk?.Attack3",polling=80)
 r=page.evaluate("""()=>{const A=AS,out=[];for(const m of A.maps())for(let j=0;j<5;j++){A.start('krilin',m);const s=A.S;s.t=[180,360,540,720,900][j]-.01;s.bossIdx=j;s.spawnT=s.evT=999;s.waveIdx=8;s.ringIdx=5;s.minute=99;A.tick(1/30);
 const e=s.boss,I=s.isl;if(!e||!I)throw Error(m+' sin jefe');if(I.budokaiMaJunior||e.brazo23||e.type==='piccoloB')out.push([m,j+1,e.type,I.map,!!e.brazo23])}return out}""");print('120 hitos, variantes del ID:',r,flush=True)
 assert ['budokai',1] in [x[:2] for x in r] and all(not row[4] for row in r if row[:2]!=['budokai',1]),r
 if not a.estudio:assert [x for x in r if x[4]]==[['budokai',1,'piccoloB','budokai',True]],r
 geo=page.evaluate("""()=>{const A=AS,H=BRAZO_MAJUNIOR,o=A.enemySprite('piccoloB').pk,tab=H.manos(o),res=[];if(o!==A.scHero('piccolo',0)||!tab)throw Error('No es el atlas 083 activo');for(const l of ['L','R'])for(const i of [1,2]){
 const n=l+i,bits=tab[n],im=o.Attack3[l][i],d=im.getContext('2d').getImageData(0,0,im.width,im.height).data;
 for(const [x,y] of bits){const X=Math.floor(x/H.Z+im.width/2),Y=Math.floor(y/H.Z+im.height);if(d[(Y*im.width+X)*4+3]<180)throw Error('Pixel de palma vacío');}
 res.push([n,bits.length,Math.min(...bits.map(x=>x[0])),Math.max(...bits.map(x=>x[0]))]);
 if(!H.toca({x:bits[0][0],y:bits[0][1]+H.TORSO},{x:0,y:0},bits)||H.toca({x:l==='R'?48:-48,y:-3},{x:0,y:0},bits)||H.toca({x:0,y:-3},{x:0,y:0},bits))throw Error('Mano no coincide')}
 return {pack:ANIM_SET.h.piccolo['0'].pack,frames:o.Attack3.R.map(x=>[x.width,x.height]),mascaras:res,nombreGlobal:A.ET.piccoloB.n}}""");print('Geometría:',geo,flush=True);assert '083_Piccolo' in geo['pack'] and geo['nombreGlobal']=='PICCOLO DAIMAKU'
 page.evaluate("""()=>{window.caso=(z,modo,media,estudio)=>{
  let seed=5;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
  const A=AS,H=BRAZO_MAJUNIOR;A.start('krilin','budokai');const s=A.S,p=A.P;s.t=179.99;s.bossIdx=0;s.spawnT=s.evT=999;s.ringIdx=5;s.waveIdx=8;s.minute=10;p.sigs=[];p.moves={};p.order=[];A.tick(1/30);
  const e=s.boss,I=s.isl,T=s.t;if(estudio){I.budokaiMaJunior=true;I.map='budokai'}if(!H.es(e,s))throw Error('Hito incorrecto');
  const sol=(x,y,r)=>Math.hypot(x-I.x,y-I.y)<160&&!A.solid(x,y,r);
  if(z!=='director'){const loc={izq:[0,40,-1],der:[0,40,1],n:[0,-112,1],s:[0,112,-1],e:[105,0,1],o:[-105,0,-1]}[z];let sitio=null;
   for(const v of [0,8,-8,16,-16,24,-24,36,-36]){const x=I.x+loc[0]+v,y=I.y+loc[1]+v*.25;
    if(sol(x,y,5)&&sol(x-loc[2]*40,y+3.5,e.r)&&([-1,1].some(d=>sol(x,y+d*20,5)))){sitio=[x,y];break}}
   if(!sitio)throw Error('Sin zona de borde '+z);[p.x,p.y]=sitio;e.x=p.x-loc[2]*40;e.y=p.y+3.5}
  const keys=[],tecla=(n,k)=>dispatchEvent(new KeyboardEvent(n,{code:k,key:k,bubbles:true})),sueltos=()=>{keys.forEach(k=>tecla('keyup',k));keys.length=0};
  let f=0,ref=null,antes=0,hit=null,arranque=null,last=null,now=performance.now(),cuenta=0,maxBalas=0,beam=false,escapes=null,imagenes=[],tHit=null,huellas=[],mueveJ=0,recoloca=0,ori=null,contacto=null;
  const proto=CanvasRenderingContext2D.prototype,old=proto.drawImage,pintados=[0,0,0];let deformado=false,orientacionFalsa=false;
  proto.drawImage=function(im,...v){const a=e.brazo23?.agarre;if(a){const k=H.indice(a.t),lado=a.dir>0?'R':'L',otro=a.dir>0?'L':'R';
   if(im===e.spr.pk.Attack3[lado][k]&&v.length===4){pintados[k]++;deformado||=Math.abs(v[2]-im.width*.62)>.001||Math.abs(v[3]-im.height*.62)>.001}
   if(im===e.spr.pk.Attack3[otro][k]&&v.length===4)orientacionFalsa=true}
   return old.call(this,im,...v)};
  try{for(let i=0;i<630;i++){const a=e.brazo23?.agarre;if(a&&a!==last){last=a;cuenta++;if(cuenta===1){ref=a;antes=p.hp;arranque=s.t-T;ori=[e.x,e.y];contacto=[p.x,p.y]}}
   if(a===ref&&a&&modo==='lado'&&escapes===null&&a.t>=.30){
    const rutas=[-1,1];const d=rutas.filter(v=>{for(let j=0;j<=32;j+=2)if(!sol(p.x,p.y+v*j,5))return false;return true})[0];if(!d)throw Error('Sin ruta de entrada');keys.push(d>0?'ArrowDown':'ArrowUp');keys.forEach(k=>tecla('keydown',k));escapes=d
   }if(a===ref&&a&&a.t>.68)sueltos();
   if(a===ref&&a){const g=H.pose(e);if(!huellas.includes(g[1]))huellas.push(g[1]);if(a.acerto&&tHit===null)tHit=a.t;
    recoloca=Math.max(recoloca,Math.hypot(e.x-ori[0],e.y-ori[1]));mueveJ=Math.max(mueveJ,Math.abs(p.x-contacto[0]));
    if(a.t>=H.PRE+H.MED+H.LARGO+H.VUELTA+.1&&hit===null)hit=antes-p.hp;
    if(media&&f++%2===0)imagenes.push(document.querySelector('#game').toDataURL())}
   maxBalas=Math.max(A.eshots().length,maxBalas);beam||=A.ebeamT()!==null;
   if(ref&&((media&&!a)||cuenta>1))break;now+=1000/30;__loop(now)
  }}finally{sueltos();proto.drawImage=old}
  return {z,modo,arranque,res:ref?.acerto,hp:hit,escapes,cuenta,huellas,maxBalas,beam,tHit,dir:ref?.dir,recoloca,mueveJ,pintados,deformado,orientacionFalsa,imagenes}
 }}""")
 for z in ['director','izq','der','n','e','s','o']:
  for modo in ['quieto','lado']:
   q=page.evaluate('([a,b,c,d])=>caso(a,b,c,d)',[z,modo,bool(a.gif and z=='director'),a.estudio]);im=q.pop('imagenes');print(q,flush=True)
   assert q.get('res')==(modo=='quieto') and q.get('hp') is not None and (q['hp']>2 if modo=='quieto' else q['hp']<.1),q
   assert q['huellas']==[0,1,2] and q['recoloca']<1 and q['mueveJ']<=3.05 and not q['beam'] and q['maxBalas']==0,q
   assert min(q['pintados'])>0 and not q['deformado'] and not q['orientacionFalsa'],q
   if z in ('izq','der'):assert q['dir']==(-1 if z=='izq' else 1),q
   if not im:assert q['cuenta']>=2,q
   if im:
    from PIL import Image,ImageDraw,ImageFont
    a.gif.mkdir(parents=True,exist_ok=True);imgs=[Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))).convert('RGB') for x in im]
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14);out=[]
    for frame in imgs:
     plate=Image.new('RGB',(frame.width,frame.height+27),(27,26,35));plate.paste(frame,(0,27));ImageDraw.Draw(plate).text((8,4),'PRUEBA PRIVADA · MA JUNIOR / '+('AGARRE' if modo=='quieto' else 'ESQUIVA'),font=font,fill='#eee1cb');out.append(plate)
    out[0].save(a.gif/('MaJunior_'+str(w)+'_'+modo+'.gif'),save_all=True,append_images=out[1:],duration=[70,60,70]*(len(out)//3)+[70,60][:len(out)%3],loop=0,disposal=2)
 assert not err,err;print('PASS: 120 hitos; palma real en 4 máscaras; 2 flancos + 4 bordes + director.');b.close()
