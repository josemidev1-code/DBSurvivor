"""Chromium real: comprueba las arenas de los 120 hitos, las apariciones y el regreso desde el Yermo.
Usar BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/nappa_yermo_arena.py [muestra.gif]
"""
import hashlib,io,json,math,os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
if __package__:from .bills_claro import fila_previa_bills,fila_previa_mirador,fila_previa_kid,fila_previa_cell
else:from bills_claro import fila_previa_bills,fila_previa_mirador,fila_previa_kid,fila_previa_cell
BASE=Path(__file__).resolve().parents[2]
# SHA256 de las otras 119 filas de la matriz real de 304c0180 (mismo motor que 47327865): mapa, etapa, jefe, arena,
# rótulo, monumento, banderas de jardín/Namek y texto del director. Nunca se calcula a partir del candidato.
REFERENCIA='c02274665436102c37cb557ebae15dfbda7b4018067887300b0a2127c558777f'
def pagina(b,tactil=False,vertical=False,dpr=1):
    kw=dict(viewport={'width':320 if vertical else (760 if tactil else 960),'height':568 if vertical else (390 if tactil else 650)},device_scale_factor=dpr,has_touch=tactil,is_mobile=tactil)
    p=b.new_page(**kw);errors=[];p.on('pageerror',lambda e: errors.append(str(e)))
    p.add_init_script("""window.__q=[];window.requestAnimationFrame=f=>(__q.push(f),__q.length);window.__time=performance.now();window.__f=n=>{for(let i=0;i<n;++i){__time+=1000/60;__q.splice(0).forEach(f=>f(__time))}};""")
    p.goto((BASE/'index.html').as_uri());p.wait_for_function('!!window.AS&&!!__q.length')
    return p,errors
def ensayo(b):
    p,err=pagina(b)
    rows=p.evaluate("""()=>{const A=AS,out=[];for(const m of A.maps())for(let k=0;k<5;k++){A.start('goku',m);const s=A.S;s.t=[180,360,540,720,900][k]-.01;s.bossIdx=k;s.spawnT=999;A.tick(.08);const I=s.isl;
    if(Boolean(I.tierraNappa)!==(m==='tierra'&&k===1))throw Error('Marca fuera de su encuentro: '+m+' '+k);
    out.push([m,k+1,s.boss.type,I.map,I.name,I.landmark||null,!!I.jardinMurasaki,s.banner.sub,!!I.namekDodoria])}return out}""")
    antes=[r for r in rows if r[:2]!=['tierra',2]]
    # La prueba de Ma Junior ya verifica la identidad y los otros 119 hitos contra la base del port.
    pos=next(i for i,f in enumerate(antes) if f[:2]==['budokai',1])
    assert antes[pos]==['budokai',1,'piccoloB','budokai','23.º TENKAICHI BUDOKAI','budokai',False,'23.º TENKAICHI BUDOKAI · derrota al jefe y elige una mejora',False]
    antes[pos]=['budokai',1,'piccoloB','kame','KAME HOUSE','kamehouse',False,'KAME HOUSE · derrota al jefe y elige una mejora',False]
    pos=next(i for i,f in enumerate(antes) if f[:2]==['namek',2])
    assert antes[pos]==['namek',2,'zarbon','namek','NAMEK · ORILLA DEL LAGO',None,False,'NAMEK · ORILLA DEL LAGO · derrota al jefe y elige una mejora',False]
    antes[pos]=['namek',2,'zarbon','budokai','TORNEO DE ARTES MARCIALES','budokai',False,'TORNEO DE ARTES MARCIALES · derrota al jefe y elige una mejora',False]
    pos=next(i for i,f in enumerate(antes) if f[:2]==['poder',1])
    assert antes[pos]==['poder',1,'dyspoB','poder','TORNEO DEL PODER',None,False,'TORNEO DEL PODER · derrota al jefe y elige una mejora',False]
    antes[pos]=['poder',1,'dyspoB','kame','KAME HOUSE','kamehouse',False,'KAME HOUSE · derrota al jefe y elige una mejora',False]
    pos=next(i for i,f in enumerate(antes) if f[:2]==['lookout',1]);antes[pos]=fila_previa_mirador(antes[pos])
    pos=next(i for i,f in enumerate(antes) if f[:2]==['budokai',5]);antes[pos]=fila_previa_kid(antes[pos])
    pos=next(i for i,f in enumerate(antes) if f[:2]==['arena',3]);antes[pos]=fila_previa_cell(antes[pos])
    for etapa in (1,5):
     pos=next(i for i,f in enumerate(antes) if f[:2]==['bills',etapa]);antes[pos]=fila_previa_bills(antes[pos])
    assert len(antes)==119 and hashlib.sha256(json.dumps(antes,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==REFERENCIA
    fila=next(r for r in rows if r[:2]==['tierra',2])
    assert fila[2:7]==['nappa','tierra','TIERRA · YERMO','spire',False] and 'TORNEO' not in fila[7]
    fisica=p.evaluate("""()=>{const A=AS,todo=[];
    for(const [m,id,k,infinito,esperado] of [['tierra','raditz',2,false,'budokai'],['tierra','nappa',1,false,'kame'],['vegetasei','nappa',3,false,'namek'],['gizard','nappa',2,false,'budokai'],['tierra','nappa',2,true,'budokai']]){
      A.start('goku',m);A.S.endless=infinito;A.S.bossIdx=k;A.spawnBoss(id,false);if(A.S.isl.tierraNappa||A.S.isl.map!==esperado)throw Error('Se activa fuera de contexto')}
    function entrar(){A.start('goku','tierra');A.P.x=8;A.P.y=16;A.place(A.P,5);const from=[A.P.x,A.P.y];A.S.bossIdx=1;A.S.t=359.99;A.S.spawnT=999;A.P.iframe=1e5;A.P.need=1e7;A.tick(.08);return from}
    let seed=12717,rand=Math.random;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};const sectores=new Set;
    try{for(let j=0;j<40;j++){entrar();const I=A.S.isl,B=A.S.boss;
      if(A.solid(A.P.x,A.P.y,5)||A.solid(B.x,B.y,B.r)||Math.hypot(B.x-I.x,B.y-I.y)>166-B.r||Math.hypot(B.x-A.P.x,B.y-A.P.y)<B.r+5)throw Error('Aparición solapada');
      sectores.add(Math.floor((Math.atan2(B.y-A.P.y,B.x-A.P.x)+Math.PI)/(2*Math.PI)*8)%8)}}finally{Math.random=rand}
    if(sectores.size!==8)throw Error('Muestra angular insuficiente');const origen=entrar(),I=A.S.isl,B=A.S.boss;
    const solidos=[[0,-6],[-7,-4],[6,-3],[-5,4],[-8,1]];for(const [x,y] of solidos){const ob=A.obstacle(I.x/16+x,I.y/16+y);if(!ob||!A.solid(ob.x,ob.y,0))throw Error('Huella ausente '+x+','+y)}
    if(A.obstacle(I.x/16+6,I.y/16+5)||A.solid(I.x+104,I.y+88,5))throw Error('Cráter decorativo bloquea');
    const vias=[[[-22,40],[-50,24],[-47,-20],[-35,-43]],[[22,40],[50,24],[47,-20],[35,-43]]];let n=0;
    for(const ruta of vias){const p={x:I.x,y:I.y+40};for(const [x,y] of ruta){const ax=p.x,ay=p.y,dx=I.x+x-ax,dy=I.y+y-ay,nn=Math.ceil(Math.hypot(dx,dy)/2);
      for(let j=1;j<=nn;j++){const X=ax+dx*j/nn,Y=ay+dy*j/nn;A.move(p,X-p.x,Y-p.y,6);if(Math.hypot(X-p.x,Y-p.y)>.2)throw Error('Ruta recortada');n++}}}
    B.hp=1;B.x=A.P.x+44;B.y=A.P.y;A.place(B,B.r);A.addMove('kiblast');
    for(let i=0;i<180&&A.S.boss;i++)A.tick(.1);if(A.S.boss||!A.S.bossKills)throw Error('Jefe no derrotado');
    const cofre=A.pickups().find(v=>v.bossReward),yaCobrado=!!A.S.mastery;if(!cofre&&!yaCobrado)throw Error('No hubo cofre del jefe');
    const drop=A.putPickup({k:'zeni',x:I.x+28,y:I.y+19});for(let i=0;i<100&&A.S.isl;i++)if(A.state==='play')A.tick(.1);else A.pick(0);
    if(A.S.isl||A.S.map!=='tierra'||Math.hypot(A.P.x-origen[0],A.P.y-origen[1])>1||A.solid(A.P.x,A.P.y,5))throw Error('Mal retorno');
    if(cofre&&!cofre.got&&(!A.pickups().includes(cofre)||A.solid(cofre.x,cofre.y,4)))throw Error('Cofre perdido al volver');
    const regreso=[A.P.x,A.P.y];if(!drop.got&&!A.pickups().includes(drop))throw Error('Falta botín');const z=A.S.zeni;
    if(drop.got)throw Error('El testigo se recogió antes del regreso');
    for(let j=0;j<70&&!drop.got;j++){if(A.state!=='play'){A.pick(0);continue}const dx=drop.x-A.P.x,dy=drop.y-A.P.y,d=Math.max(.1,Math.hypot(dx,dy));A.move(A.P,2*dx/d,2*dy/d,5);A.tick(.05)}
    if(!drop.got||A.pickups().includes(drop)||A.S.zeni<z+10)throw Error('Botín inaccesible tras regresar');
    const zeni=A.S.zeni-z;
    if(cofre&&!cofre.got){for(let j=0;j<180&&!cofre.got;j++){if(A.state!=='play'){A.pick(0);continue}const dx=cofre.x-A.P.x,dy=cofre.y-A.P.y,d=Math.max(.1,Math.hypot(dx,dy));A.move(A.P,2*dx/d,2*dy/d,5);A.tick(.05)}}
    if(!(cofre?cofre.got:yaCobrado))throw Error('Cofre del jefe sin recoger');
    return {exclusiones:5,apariciones:40,sectores:sectores.size,rutas:vias.length,pasos:n,origen,regreso,huellas:solidos.length,craterTransitable:true,cofreJefeRecogido:true,zeniRecogidos:zeni}}""")
    assert not err,err;p.close();return {'base':'47327865','sin_cambios':len(antes),'excepcion':fila,**fisica,'errores_js':err}
def muestra(b,path,vertical=False,dpr=1):
    from PIL import Image
    p,err=pagina(b,True,vertical,dpr)
    p.evaluate("AS.start('goku','tierra');AS.S.bossIdx=1;AS.S.t=359.99;AS.S.spawnT=999;AS.tick(.1);__f(2)")
    c=p.context.new_cdp_session(p)
    def t(k,x=0,y=0):c.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':([] if k=='touchEnd' else [{'x':x,'y':y,'id':1,'radiusX':5,'radiusY':5}])})
    t('touchStart',135,224);frames=[]
    for i in range(52):
        if i==3:t('touchMove',135,182)
        if i==14:t('touchMove',116,184)
        if i==25:t('touchMove',157,188)
        if i==39:t('touchMove',173,228)
        p.evaluate('__f(6)')
        if path:frames.append(Image.open(io.BytesIO(p.screenshot())).convert('RGB'))
    t('touchEnd');assert p.evaluate('AS.S.boss?.type==="nappa" && AS.S.isl?.tierraNappa')
    if path:frames[0].save(path,save_all=True,append_images=frames[1:],duration=100,loop=0,optimize=True)
    assert not err,err;p.close()
with sync_playwright() as pw:
    args={'headless':True,'args':['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files']}
    if os.getenv('BROWSER_BIN'):args['executable_path']=os.environ['BROWSER_BIN']
    b=pw.chromium.launch(**args);print(json.dumps(ensayo(b),ensure_ascii=False),flush=True)
    for i,vertical in enumerate([False,True]):
        for dpr in (1,2):muestra(b,sys.argv[i+1] if dpr==2 and len(sys.argv)>i+1 else None,vertical,dpr)
    b.close()
