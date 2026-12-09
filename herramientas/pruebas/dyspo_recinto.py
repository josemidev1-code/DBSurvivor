"""Chromium · campaña real y regreso. BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/dyspo_recinto.py [prefijoPNG]
El director elige el jefe; solo se adelanta el reloj. El retorno con jefe a 1 PV es otro ensayo.
"""
from pathlib import Path
import math,os,json,subprocess,sys
from playwright.sync_api import sync_playwright
if __package__:from .bills_claro import quitar_traslados_posteriores
else:from bills_claro import quitar_traslados_posteriores
ROOT=Path(__file__).resolve().parents[2]; SCRIPT='02 - Código del juego/script.js'; BASE='d69a78a50ae897e81f57b0c91cb099f84675db1c'
MATRIZ="""()=>{let out=[];for(const m of AS.maps())for(let k=0;k<5;k++){AS.start('goku',m);const s=AS.S;s.t=[180,360,540,720,900][k]-.01;s.bossIdx=k;s.spawnT=999;AS.tick(.08);const I=s.isl,b=s.boss;out.push([m,k+1,b.type,b.ai,b.maxhp,I.from,I.map,I.name,I.landmark||null,!!I.jardinMurasaki,!!I.namekDodoria,!!I.tierraNappa,!!I.budokaiMaJunior,!!I.namekZarbon,!!I.poderDyspo,s.banner.text,s.banner.sub])}return out}"""
INIT="""window.__q=[];window.requestAnimationFrame=f=>__q.push(f);window.t=performance.now();window.step=()=>{t+=1000/60;__q.splice(0).forEach(f=>f(t))};window.frame=n=>{for(let k=0;k<n;k++)step()};"""
def pagina(b,dims,dpr=1,old=False):
 p=b.new_page(viewport=dict(width=dims[0],height=dims[1]),device_scale_factor=dpr,has_touch=True,is_mobile=True)
 err=[];p.on('pageerror',lambda e:err.append(str(e)));p.add_init_script(INIT)
 s=subprocess.check_output(['git','-C',str(ROOT),'show',BASE+':'+SCRIPT]).decode() if old else (ROOT/SCRIPT).read_text()
 # Solo lectura del fotograma real y cámara para medir muestras de luminancia; sin cambiar el dibujo.
 s=s.replace('window.AS={auditKits','window.__fot={cam,view,ctx};window.AS={auditKits');p.route('**/script.js*',lambda q:q.fulfill(status=200,content_type='application/javascript',body=s))
 p.goto((ROOT/'index.html').as_uri());p.wait_for_function('!!window.AS&&!!__q.length')
 p.evaluate("document.querySelector('#start').click();document.querySelector('[data-k=play]').click();document.querySelector('[data-map=poder]').click()");p.wait_for_function("AS.S.map==='poder'&&AS.scHero('dyspo',0)?.ok")
 return p,err
ENTRA="""()=>{const A=AS;A.start('goku','poder');A.P.x=8;A.P.y=16;A.place(A.P,5);const from=[A.P.x,A.P.y];A.S.t=179.99;A.S.spawnT=999;A.tick(.08);return from}"""
FIS="""()=>{const A=AS;for(const [m,id,k,end,map] of [['poder','dyspoB',1,true,'kame'],['namek','dyspoB',1,false,'kame'],['poder','dyspoB',2,false,'budokai'],['poder','hitB',1,false,'kame'],['bills','dyspoB',1,false,'kame']]){A.start('goku',m);A.S.endless=end;A.S.bossIdx=k;A.spawnBoss(id,false);const I=A.S.isl;if(I.poderDyspo||I.map!==map)throw Error('Encuentro incorrecto '+m+' '+k)}
 let old=Math.random,seed=6377;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};let dirs=new Set;
 try{for(let k=0;k<64;k++){entrar();let I=A.S.isl,B=A.S.boss;if(A.solid(A.P.x,A.P.y,5)||A.solid(B.x,B.y,B.r)||Math.hypot(B.x-I.x,B.y-I.y)>I.pistaRadio-B.r||Math.hypot(B.x-A.P.x,B.y-A.P.y)<B.r+5)throw Error('Salida solapada');dirs.add(Math.floor(((Math.atan2(B.y-A.P.y,B.x-A.P.x)+2*Math.PI)%(2*Math.PI))/(Math.PI/4)))}}finally{Math.random=old}if(dirs.size!==8)throw Error('Sectores incompletos');
 const origen=entrar(),I=A.S.isl,B=A.S.boss,R=I.pistaRadio;A.P.need=1e7;A.P.iframe=1e5;
 for(const x of [-7,6])for(const y of [-7,6]){let q=A.obstacle(I.x/16+x,I.y/16+y);if(!q||!A.solid(q.x,q.y,0))throw Error('Columna sin huella')}
 for(const [x,y] of [[-3,-4],[5,1],[-4,4]])if(A.obstacle(I.x/16+x,I.y/16+y)||A.solid(I.x+x*16+8,I.y+y*16+8,5))throw Error('Cráter pintado bloquea');
 let pasos=0;for(const [dx,dy] of [[0,1],[0,-1],[1,0],[-1,0]]){const o={x:I.x,y:I.y};for(let k=0;k<88;k++){A.move(o,2*dx,2*dy,5);pasos++}let dist=Math.hypot(o.x-I.x,o.y-I.y);
 if(dist>R-5+.1||dist<R-7.5||!A.solid(I.x+dx*(R+1),I.y+dy*(R+1),5))throw Error('Borde físico '+dist);
 for(let k=0;k<82;k++){A.move(o,-dx*2,-dy*2,5);pasos++}if(Math.hypot(o.x-I.x,o.y-I.y)>5)throw Error('Sin retorno desde el borde')}
 // Empuje/impulso/objeto fuera de pista: resolver con el radio que usa el motor, sin daño ni muerte.
 for(const r of [3,4,5,B.r])for(let n=0;n<16;n++){const a=n*Math.PI/8,o={x:I.x+240*Math.cos(a),y:I.y+240*Math.sin(a)};A.place(o,r);if(A.solid(o.x,o.y,r)||Math.hypot(o.x-I.x,o.y-I.y)>R-r+.1)throw Error('Entidad quedó fuera')}
 const testigo=A.putPickup({k:'zeni',x:I.x+188,y:I.y});if(A.solid(testigo.x,testigo.y,4))throw Error('Botín perdido en el vacío');
 B.hp=1;B.x=A.P.x+44;B.y=A.P.y;A.place(B,B.r);A.addMove('kiblast');
 for(let i=0;i<180&&A.S.boss;i++)A.tick(.1);if(A.S.boss||!A.S.bossKills)throw Error('Sigue jefe');
 const cofre=A.pickups().find(v=>v.bossReward),prev=!!A.S.mastery;if(!cofre&&!prev)throw Error('Falta cofre');
 for(let i=0;i<100&&A.S.isl;i++)if(A.state==='play')A.tick(.1);else A.pick(0);
 if(A.S.isl||A.S.map!=='poder'||Math.hypot(A.P.x-origen[0],A.P.y-origen[1])>1||A.solid(A.P.x,A.P.y,5))throw Error('Mal retorno');
 let regreso=[A.P.x,A.P.y],z=A.S.zeni;function recoge(v){for(let j=0;j<200&&!v.got;j++){if(A.state!=='play'){A.pick(0);continue}const dx=v.x-A.P.x,dy=v.y-A.P.y,d=Math.max(.1,Math.hypot(dx,dy));A.move(A.P,2*dx/d,2*dy/d,5);A.tick(.05)}if(!v.got)throw Error('Objeto inalcanzable')}
 recoge(testigo);const zeni=A.S.zeni-z;if(zeni!==10)throw Error('Zeni');if(cofre)recoge(cofre);return {origen,regreso,apariciones:64,sectores:dirs.size,columnas:4,crateresTransitables:3,accesos:4,pasos,radiosVerificados:4,cofre:true,zeni}}"""
LUMA="""()=>{let I=AS.S.isl,{ctx,view,cam}=__fot,dx=I.x-Math.floor(cam.x),dy=I.y-Math.floor(cam.y),a=[];
 function lum(x,y){const im=ctx.getImageData(Math.round(x*2),Math.round(y*2),4,4).data;let sum=0;for(let i=0;i<im.length;i+=4)sum+=.2126*im[i]+.7152*im[i+1]+.0722*im[i+2];return Math.round(sum/(im.length/4))}
 for(let theta=0;theta<6.28;theta+=.012){const x=Math.cos(theta),y=Math.sin(theta),inn=[dx+x*(I.pistaRadio-5),dy+y*(I.pistaRadio-5)],out=[dx+x*(I.pistaRadio+7),dy+y*(I.pistaRadio+7)];
 if([inn,out].some(([X,Y])=>X<10||X>=view.width/2-10||Y<view.height/2*.24||Y>=view.height/2*.76))continue;a.push(lum(...inn)-lum(...out))}
 a.sort((x,y)=>x-y);return [a.length,a[Math.floor(a.length*.50)],a[Math.floor(a.length*.20)]]}"""
def main():
 with sync_playwright() as pw:
  b=pw.chromium.launch(headless=True,executable_path=os.getenv('BROWSER_BIN') or None,args=['--no-sandbox','--allow-file-access-from-files'])
  original,e=pagina(b,(760,390),2,True);base=original.evaluate(MATRIZ);assert not e;original.close();p,e=pagina(b,(760,390),2);rows=p.evaluate(MATRIZ);diff=[(a,v) for a,v in zip(base,rows) if a!=v];quitar_traslados_posteriores(diff);assert len(base)==len(rows)==120 and len(diff)==1,diff
  ant,nue=diff[0];assert ant[:3]==['poder',1,'dyspoB'] and ant[6:9]==['kame','KAME HOUSE','kamehouse'] and nue[:6]==ant[:6] and nue[6:9]==['poder','TORNEO DEL PODER',None] and nue[14] and nue[15]==ant[15]=='¡DYSPO!';p.evaluate('window.entrar='+ENTRA);print(json.dumps({'sinCambios':118,'anterior':ant,'actual':nue,'prueba':p.evaluate(FIS)},ensure_ascii=False),flush=True);assert not e;p.close()
  for w,h in [(760,390),(320,568)]:
   p,e=pagina(b,(w,h),2);p.evaluate('window.entrar='+ENTRA);p.evaluate("let seed=2801;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};entrar();frame(15)");c=p.context.new_cdp_session(p);cx=int(w*.19);cy=int(h*.63)
   def touch(k,x=0,y=0):c.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':([] if k=='touchEnd' else [{'id':1,'x':x,'y':y}])})
   antes=p.evaluate('[AS.P.x,AS.P.y]');touch('touchStart',cx,cy);touch('touchMove',cx+42,cy)
   for i in range(120):
    p.evaluate('frame(4)');d=p.evaluate('Math.hypot(AS.P.x-AS.S.isl.x,AS.P.y-AS.S.isl.y)')
    if d>162:break
   assert d>162,(w,d);touch('touchEnd');p.evaluate('frame(3)');datos=p.evaluate(LUMA);assert datos[0]>35 and datos[1]>75 and datos[2]>45,(w,datos)
   print(w,h,'arco visible, n/diferencia mediana/p20 (0–255):',datos,flush=True)
   if len(sys.argv)>1:
    path=sys.argv[1]+'-'+str(w)+'.png';p.screenshot(path=path,scale='css')
    if w==320:
     from PIL import Image
     im=Image.open(path);im.convert('L').save(sys.argv[1]+'-320-gris.png')
   assert p.evaluate("AS.S.isl.poderDyspo&&AS.S.boss?.type==='dyspoB'&&AS.S.boss.spr.pk===AS.scHero('dyspo',0)") and not e,e
   p.close()
  b.close()
if __name__=='__main__':main()
