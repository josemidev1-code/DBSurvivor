"""Primer Vegeta de campaña en Planeta de Bills. BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/bills_claro.py [prefijoPNG]
El director real elige al jefe. Solo se adelanta el reloj; el último golpe a un PV es un ensayo separado.
"""
from pathlib import Path
import json,os,subprocess,sys
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2];SCRIPT='02 - Código del juego/script.js';BASE='928321fd68034965eff549e9daa8f53904f40ee4'
def fila_previa_bills(nueva):
 # Solo se restauran las dos filas del director que cambiaron; nunca se ignoran diferencias residuales.
 anteriores={('bills',1,'vegetaSB'):['kame','KAME HOUSE','kamehouse'],('bills',5,'whisB'):['kaio','PLANETA DE KAIO','kaiohouse']}
 previa=anteriores[tuple(nueva[:3])]
 idx=nueva.index('PLANETA DE BILLS')-1;v=nueva[:]
 assert v[idx:idx+3]==['bills','PLANETA DE BILLS',None]
 sub='PLANETA DE BILLS · derrota al jefe y elige una mejora';assert v.count(sub)==1
 v[v.index(sub)]=previa[1]+' · derrota al jefe y elige una mejora'
 v[idx:idx+3]=previa;return v
def quitar_cambio_bills(cambios,etapas=(1,5)):
 # Las matrices de los hitos antiguos no contenían la marca nueva. Comprobar todos sus demás campos.
 for etapa in etapas:
  fila=next((x for x in cambios if x[0][:2]==['bills',etapa]),None)
  assert fila and fila_previa_bills(fila[1])==fila[0],fila
  cambios.remove(fila)
def fila_previa_mirador(v):
 # Reconstituir solo los campos observados de esta excepción; todas las otras columnas se cotejan con la referencia.
 assert v[:3]==['lookout',1,'garlicB'];v=v[:];i=v.index('PALACIO DE KAMI')-1
 assert v[i:i+3]==['lookout','PALACIO DE KAMI','kamipalace']
 sub='PALACIO DE KAMI · derrota al jefe y elige una mejora';assert v.count(sub)==1
 v[v.index(sub)]='KAME HOUSE · derrota al jefe y elige una mejora';v[i:i+3]=['kame','KAME HOUSE','kamehouse']
 if '¡GARLIC JR.!' in v:v[v.index('¡GARLIC JR.!')]='¡SUPER GARLIC JR.!'
 return v
def quitar_cambio_mirador(cambios):
 f=next((x for x in cambios if x[0][:3]==['lookout',1,'garlicB']),None)
 assert f and fila_previa_mirador(f[1])==f[0],f
 cambios.remove(f)
def fila_previa_kid(v):
 # Conservar nombre, IA, salud, hito y todas las columnas ajenas a este traslado.
 assert v[:3]==['budokai',5,'buu'];v=v[:];i=v.index('MUNDO KAIOSHIN')-1
 assert v[i:i+3]==['kaioshin','MUNDO KAIOSHIN',None]
 sub='MUNDO KAIOSHIN · derrota al jefe y elige una mejora';assert v.count(sub)==1
 v[v.index(sub)]='PLANETA DE KAIO · derrota al jefe y elige una mejora';v[i:i+3]=['kaio','PLANETA DE KAIO','kaiohouse'];return v
def quitar_cambio_kid(cambios):
 f=next((x for x in cambios if x[0][:3]==['budokai',5,'buu']),None)
 assert f and fila_previa_kid(f[1])==f[0],f
 cambios.remove(f)
def fila_previa_cell(v):
 # Contrato antiguo exacto para este único hito; los demás datos del combate no se normalizan.
 assert v[:3]==['arena',3,'cell'];v=v[:];i=v.index('JUEGOS DE CELL')-1
 assert v[i:i+3]==['arena','JUEGOS DE CELL',None]
 sub='JUEGOS DE CELL · derrota al jefe y elige una mejora';assert v.count(sub)==1
 v[v.index(sub)]='NAMEK · NAVE DE FREEZER · derrota al jefe y elige una mejora';v[i:i+3]=['namek','NAMEK · NAVE DE FREEZER','fship'];return v
def quitar_cambio_cell(cambios):
 f=next((x for x in cambios if x[0][:3]==['arena',3,'cell']),None)
 assert f and fila_previa_cell(f[1])==f[0],f
 cambios.remove(f)
def quitar_traslados_posteriores(cambios,etapas=(1,5)):
 quitar_cambio_bills(cambios,etapas);quitar_cambio_mirador(cambios);quitar_cambio_kid(cambios);quitar_cambio_cell(cambios)
def pagina(b,dims,anterior=False,sonda=None,mapa='bills',seguro=False):
 p=b.new_page(viewport=dict(width=dims[0],height=dims[1]),device_scale_factor=2,has_touch=True,is_mobile=True)
 if seguro:p.add_init_script("localStorage.setItem('animesurvivor-accessibility-v1',JSON.stringify({photosens:true}))")
 err=[];p.on('pageerror',lambda e:err.append(str(e)))
 p.add_init_script("""let sd=321;Math.random=()=>{sd=(Math.imul(sd,1664525)+1013904223)>>>0;return sd/4294967296};window.Q=[];window.requestAnimationFrame=f=>Q.push(f);window.t=1000;Object.defineProperty(performance,'now',{value:()=>t});window.framesN=n=>{for(let i=0;i<n;i++){t+=1000/60;Q.splice(0).forEach(f=>f(t))}}""")
 src=subprocess.check_output(['git','-C',str(ROOT),'show',(BASE if anterior is True else anterior)+':'+SCRIPT]).decode() if anterior else (ROOT/SCRIPT).read_text()
 src=src.replace('window.AS={auditKits','window.__cl={ctx,W:WORLD.bills,D:DECOR,h2,mojado:onWaterAt,cam,VW,VH};window.AS={auditKits')
 if sonda:src=sonda(src)
 p.route('**/script.js*',lambda q:q.fulfill(status=200,content_type='application/javascript',body=src))
 p.goto((ROOT/'index.html').as_uri());p.wait_for_function('!!window.AS&&!!Q.length',polling=20)
 p.evaluate("document.querySelector('#start').click();document.querySelector('[data-k=play]').click()")
 p.locator('[data-map="'+mapa+'"]').click();p.wait_for_function("m=>AS.S.map===m&&AS.scHero('vegeta',0)?.ok&&AS.scHero('goku',0)?.ok",arg=mapa,polling=20)
 return p,err
ENTRAR="""()=>{AS.start('goku','bills');AS.P.x=8;AS.P.y=16;AS.place(AS.P,5);const from=[AS.P.x,AS.P.y];AS.S.t=179.99;AS.S.spawnT=999;AS.tick(.08);return from}"""
FIS="""()=>{const A=AS,{W,D,h2,mojado}=__cl;
 for(const [map,id,k,end,arena] of [['bills','vegetaSB',1,true,'kame'],['bills','vegetaSB',2,false,'budokai'],['paoz','vegetaSB',1,false,'kame'],['bills','whisB',1,false,'kame'],['bills','whisB',5,false,'bills']]){A.start('goku',map);A.S.endless=end;A.S.bossIdx=k;A.spawnBoss(id,k===5);if(A.S.isl.billsVegeta||A.S.isl.map!==arena)throw Error('Excepción demasiado amplia')}
 function seco(x,y,r){if(A.solid(x,y,r)||mojado(x,y))return false;for(let i=0;i<8;i++){const a=i*Math.PI/4;if(mojado(x+r*Math.cos(a),y+r*Math.sin(a)))return false}return true}
 const sectores=new Set;for(let k=0;k<80;k++){entrar();let I=A.S.isl,B=A.S.boss;if(!seco(A.P.x,A.P.y,5)||!seco(B.x,B.y,B.r)||Math.hypot(B.x-I.x,B.y-I.y)>I.pistaRadio-B.r||Math.hypot(B.x-A.P.x,B.y-A.P.y)<B.r+5)throw Error('Aparición solapada o mojada '+k);sectores.add(Math.floor(((Math.atan2(B.y-A.P.y,B.x-A.P.x)+2*Math.PI)%(2*Math.PI))/(Math.PI/4)))}
 if(sectores.size!==8)throw Error('Direcciones de aparición incompletas');const origen=entrar(),I=A.S.isl,B=A.S.boss;A.P.need=1e7;A.P.iframe=1e4;
 const q=A.obstacle(I.x/16+3,I.y/16-1);if(!q||q.rx!==24||q.ry!==7||!A.solid(q.x,q.y,5))throw Error('No bloquea el zócalo de la pirámide');
 // Cuatro caras del pie; se detiene el actor, puede retroceder y puede cruzar por detrás del pináculo.
 for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){const o={x:q.x+(q.rx+13)*dx,y:q.y+(q.ry+13)*dy};if(A.solid(o.x,o.y,5))throw Error('Entrada de pirámide tapada');if(!A.move(o,-dx*24,-dy*24,5)||A.solid(o.x,o.y,5))throw Error('Atravesó pirámide');if(A.move(o,dx*16,dy*16,5))throw Error('No se puede retroceder')}
 const techo={x:q.x-12,y:q.y-24};if(A.move(techo,24,0,5)||techo.x!==q.x+12)throw Error('El tejado bloquea el suelo');
 let agua=0,comparadas=0;for(let y=-10;y<=10;y++)for(let x=-10;x<=10;x++){const wet=mojado(I.x+x*16+8,I.y+y*16+8);if(wet!==W.wet(-3+x,-6+y))throw Error('Agua distinta al terreno nativo');comparadas++;if(wet)agua++}
 const libre=(x,y)=>Math.hypot(x,y)<=160&&seco(I.x+x,I.y+y,5);
 function andar(fin){const ini=[0,40],ll=(v)=>v[0]+','+v[1],cola=[ini],ant=new Map([[ll(ini),null]]);
  for(let n=0;n<cola.length;n++){let p=cola[n],[x,y]=p;if(x===fin[0]&&y===fin[1]){let ruta=[p];while(p=ant.get(ll(ruta.at(-1))))ruta.push(p);ruta.reverse();let o={x:I.x,y:I.y+40},pasos=0;
   for(const [u,v] of [...ruta.slice(1),...ruta.slice(0,-1).reverse()]){const dx=I.x+u-o.x,dy=I.y+v-o.y;for(let j=0;j<4;j++){A.move(o,dx/4,dy/4,5);if(!seco(o.x,o.y,5))throw Error('Vía obstruida');pasos++}if(Math.hypot(o.x-I.x-u,o.y-I.y-v)>.05)throw Error('Desvío no planeado')}return pasos}
   for(const d of [[8,0],[-8,0],[0,8],[0,-8]]){const t=[x+d[0],y+d[1]];if(ant.has(ll(t))||!libre(...t)||!libre(x+d[0]/2,y+d[1]/2))continue;ant.set(ll(t),p);cola.push(t)}}
  throw Error('Sin vía seca hasta '+fin)}
 const accesos=[[0,-152],[0,152],[-152,0],[152,0]].map(andar);
 const radios=[3,4,5,B.r];for(const r of radios)for(let k=0;k<16;k++){const a=k*Math.PI/8,o={x:I.x+210*Math.cos(a),y:I.y+210*Math.sin(a)};A.place(o,r);if(A.solid(o.x,o.y,r)||Math.hypot(o.x-I.x,o.y-I.y)>I.pistaRadio-r+.02)throw Error('Objeto fuera del perímetro')}
 const premio=A.putPickup({k:'zeni',x:q.x,y:q.y});if(A.solid(premio.x,premio.y,4))throw Error('Botín atrapado');
 B.hp=1;B.x=A.P.x+44;B.y=A.P.y;A.place(B,B.r);A.addMove('kiblast');
 for(let i=0;i<180&&A.S.boss;i++)A.tick(.1);if(A.S.boss||!A.S.bossKills)throw Error('No cayó el jefe');
 const cofre=A.pickups().find(v=>v.bossReward),prev=!!A.S.mastery;if(!cofre&&!prev)throw Error('Falta cofre');
 for(let i=0;i<100&&A.S.isl;i++)if(A.state==='play')A.tick(.1);else A.pick(0);
 if(A.S.isl||A.S.map!=='bills'||Math.hypot(A.P.x-origen[0],A.P.y-origen[1])>1||A.solid(A.P.x,A.P.y,5))throw Error('Mal retorno');
 let regreso=[A.P.x,A.P.y],z=A.S.zeni;function recoge(v){for(let j=0;j<200&&!v.got;j++){if(A.state!=='play'){A.pick(0);continue}const dx=v.x-A.P.x,dy=v.y-A.P.y,d=Math.max(.1,Math.hypot(dx,dy));A.move(A.P,2*dx/d,2*dy/d,5);A.tick(.05)}if(!v.got)throw Error('Premio inaccesible')}
 recoge(premio);if(A.S.zeni-z!==10)throw Error('Recompensa incorrecta');if(cofre)recoge(cofre);
 return {apariciones:80,sectores:sectores.size,carasDePiramide:4,techoTransitable:true,accesos,comparadas,agua,radios,cofre:true,zeni:10,origen,regreso}}"""
def main():
 if __package__:from .dyspo_recinto import MATRIZ as plantilla
 else:from dyspo_recinto import MATRIZ as plantilla
 MATRIZ=plantilla.replace('s.banner.text,s.banner.sub','!!I.billsVegeta,s.banner.text,s.banner.sub')
 with sync_playwright() as pw:
  b=pw.chromium.launch(headless=True,executable_path=os.getenv('BROWSER_BIN') or None,args=['--no-sandbox','--allow-file-access-from-files'])
  p,e=pagina(b,(760,390),True);antes=p.evaluate(MATRIZ);assert not e;p.close()
  p,e=pagina(b,(760,390));ahora=p.evaluate(MATRIZ);cambios=[(a,v) for a,v in zip(antes,ahora) if a!=v];quitar_traslados_posteriores(cambios,(5,));assert len(antes)==len(ahora)==120 and len(cambios)==1,cambios
  a,v=cambios[0];assert a[:3]==['bills',1,'vegetaSB'] and a[:6]==v[:6] and a[6:9]==['kame','KAME HOUSE','kamehouse'] and v[6:9]==['bills','PLANETA DE BILLS',None] and a[9:15]==v[9:15] and not a[15] and v[15] and a[-2]==v[-2]=='¡VEGETA!'
  p.evaluate("window.entrar="+ENTRAR);print(json.dumps({'hitos_cotejados':120,'quinto_Whis_acotado':True,'prueba':p.evaluate(FIS)},ensure_ascii=False),flush=True);assert not e;p.close()
  for w,h in [(760,390),(320,568)]:
   p,e=pagina(b,(w,h));p.evaluate("window.entrar="+ENTRAR);p.evaluate("entrar();framesN(12)");c=p.context.new_cdp_session(p);cx=int(w*.19);cy=int(h*.58)
   # Joystick real; no recolocar ni inmovilizar a Vegeta para la foto.
   c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'id':1,'x':cx,'y':cy}]})
   c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'id':1,'x':cx-22,'y':cy-34}]})
   pos=p.evaluate('[AS.P.x,AS.P.y]');p.evaluate('framesN(11)');c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
   import math
   assert math.dist(pos,p.evaluate('[AS.P.x,AS.P.y]'))>3
   obs=p.evaluate("""()=>{const {ctx,D,cam,VW,VH}=__cl,K=AS.scHero('vegeta',0),f=new Set(Object.values(K).flatMap(a=>a?.R?[...a.R,...a.L]:[]));let viejo=ctx.drawImage,ar={v:0,p:0};
    ctx.drawImage=function(s,...d){if(s===D.bpyramid)ar.p++;if(f.has(s))ar.v++;return viejo.call(this,s,...d)};
    try{for(let n=0;n<300;n++){framesN(1);const b=AS.S.boss;if(!b)throw Error('Se perdió el combate');if(n>5&&b.spr.pk===K&&!AS.S.banner?.boss&&!AS.beamsN()&&AS.ebeamT()===null&&Math.hypot(b.x-AS.P.x,b.y-AS.P.y)>20&&Math.hypot(b.x-AS.P.x,b.y-AS.P.y)<95&&b.flash<=0)break}}
    finally{ctx.drawImage=viejo}return {v:ar.v,p:ar.p,atlas:AS.S.boss?.spr.pk===K?'as-vegeta-0':null,arena:AS.S.isl?.name}}""")
   assert obs['v']>0 and obs['p']>0 and obs['atlas']=='as-vegeta-0' and obs['arena']=='PLANETA DE BILLS' and not e,(obs,e)
   if len(sys.argv)>1:p.screenshot(path=sys.argv[1]+'-'+str(w)+'.png',scale='css')
   print(w,h,obs,flush=True);p.close()
  b.close()
if __name__=='__main__':main()
