"""Ensayo del director real en Chromium (pip: playwright). No modifica el juego ni necesita red.
Uso: BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/jardin_murasaki_navegador.py [entrada.png [recorrido.gif]]
"""
import json, os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

base=Path(__file__).resolve().parents[2]
with sync_playwright() as pw:
    args={'headless':True,'args':['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files']}
    if os.getenv('BROWSER_BIN'): args['executable_path']=os.environ['BROWSER_BIN']
    browser=pw.chromium.launch(**args)
    page=browser.new_page(viewport={'width':960,'height':650}, device_scale_factor=1)
    errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
    page.add_init_script("""window.__q=[];window.requestAnimationFrame=f=>(__q.push(f),__q.length);
    window.__frame=()=>{window.__clock=(window.__clock||performance.now())+1000/60;__q.splice(0).forEach(f=>f(__clock))};""")
    page.goto((base/'index.html').as_uri());page.wait_for_function('!!window.AS&&!!__q.length')
    result=page.evaluate("""()=>{const A=AS,J=JardinMurasaki,maps=A.maps(),fallback=['kame','budokai','namek','lookout','kaio'],t=[180,360,540,720,900];let iguales=0,cambios=0;
      for(const m of maps)for(let k=0;k<5;k++){A.start('goku',m);const s=A.S;s.spawnT=999;s.bossIdx=k;s.t=t[k]-.01;A.P.need=1e7;A.P.iframe=1e5;A.tick(.08);const I=s.isl;
       if(m==='musculo'&&k===0){if(s.boss.type!=='murasakiB'||I.map!=='musculo'||!I.jardinMurasaki||!s.banner.sub.includes('JARDÍN')||s.banner.sub.includes('KAME'))throw Error('Murasaki sin jardín');cambios++}
       else{const previsto=m==='arena'&&k===2&&s.boss.type==='cell'&&I.ringCellPerfecto&&I.name==='JUEGOS DE CELL'?m:m==='budokai'&&k===4&&s.boss.type==='buu'&&I.kaioshinKid&&I.name==='MUNDO KAIOSHIN'?'kaioshin':m==='lookout'&&k===0&&s.boss.type==='garlicB'&&I.miradorGarlic&&I.landmark==='kamipalace'&&s.banner.text==='¡GARLIC JR.!'?m:m==='bills'&&k===4&&s.boss.type==='whisB'&&I.billsWhis&&I.name==='PLANETA DE BILLS'?m:(m==='tierra'||m==='namek')&&k===1?m:k===0&&(m==='namek'||m==='budokai'||m==='poder'||(m==='bills'&&s.boss.type==='vegetaSB'&&I.billsVegeta&&I.name==='PLANETA DE BILLS'))?m:fallback[k];if(I.map!==previsto||I.jardinMurasaki||I.from!==m)throw Error('Se alteró el jefe de '+m+' '+k);iguales++}}
      A.start('goku','musculo');A.S.endless=true;A.S.bossIdx=1;A.spawnBoss('murasakiB',false);if(A.S.isl.map!=='kame'||A.S.isl.jardinMurasaki)throw Error('Infinito alterado');
      if(J.encuentro('musculo','blueB',1,false)||J.encuentro('musculo','murasakiB',2,false)||J.encuentro('redribbon','murasakiB',1,false))throw Error('Excepción demasiado amplia');
      A.start('goku','musculo');A.P.x=36;A.P.y=16;A.place(A.P,5);const origin=[A.P.x,A.P.y];A.P.need=1e7;A.P.iframe=1e5;A.S.spawnT=999;A.S.t=179.99;A.tick(.07);const I=A.S.isl;const combat=A.S.boss;
      if(A.solid(A.P.x,A.P.y,5)||A.solid(combat.x,combat.y,combat.r))throw Error('Aparición solapada');
      const props=[[-5,-6],[0,-8],[6,-6],[-8,-3],[6,-2],[-5,1],[6,4],[-5,6],[1,7]];
      for(const [x,y] of props){const q=A.obstacle(I.x/16+x,I.y/16+y);if(!q||!A.solid(q.x,q.y,0))throw Error('Sin huella '+x+','+y)}
      if(!J.mojado(-61,-4)||J.mojado(-54,16)||J.mojado(22,9))throw Error('Agua/paso seco discordantes');
      const o={x:I.x,y:I.y+40};let pasos=0;for(const [x,y] of [[48,42],[64,8],[56,-40],[0,-54],[-34,-39],[-45,-19],[-52,-5],[-31,27],[0,40]]){
        const sx=o.x,sy=o.y,tx=I.x+x,ty=I.y+y,n=Math.ceil(Math.hypot(tx-sx,ty-sy)/2);for(let z=1;z<=n;z++){const X=sx+(tx-sx)*z/n,Y=sy+(ty-sy)*z/n;A.move(o,X-o.x,Y-o.y,7);if(Math.hypot(X-o.x,Y-o.y)>.25)throw Error('Salida cortada '+x+','+y);pasos++}}
      const px=A.P.x,py=A.P.y;for(const [dx,dy] of [[1,0],[-1,0],[0,-1],[0,1]]){A.P.x=I.x+200*dx;A.P.y=I.y+200*dy;A.tick(.04);if(Math.abs(Math.hypot(A.P.x-I.x,A.P.y-I.y)-166)>1)throw Error('Perímetro físico/fondo desalineados')}
      A.P.x=px;A.P.y=py;window.__garde={origin,I};window.__clock=performance.now();A.P.iframe=0;for(let i=0;i<38;i++)__frame();return {iguales,cambios,props:props.length,pasos,bordes:4,origen:origin,nombre:I.name,enemigo:combat.type,infinito:'sin cambios'}}""")
    if len(sys.argv)>1:page.screenshot(path=sys.argv[1])
    if len(sys.argv)>2:
        from PIL import Image
        from io import BytesIO
        frames=[]
        for i in range(52):
            if i==0: page.keyboard.down('ArrowUp')
            if i==21: page.keyboard.down('ArrowRight')
            if i==30: page.keyboard.up('ArrowUp')
            if i==34: page.keyboard.up('ArrowRight')
            if i==38: page.keyboard.down('ArrowLeft')
            if i==49: page.keyboard.up('ArrowLeft')
            page.evaluate("()=>{for(let n=0;n<6;n++)__frame()}")
            frames.append(Image.open(BytesIO(page.screenshot())).convert('RGB').resize((720,488),Image.Resampling.NEAREST))
            if i==35: page.screenshot(path=str(Path(sys.argv[1]).with_name(Path(sys.argv[1]).stem+'-interior.png')))
        assert page.evaluate("AS.S.boss?.type==='murasakiB' && AS.S.isl?.jardinMurasaki"), "El jefe no siguió en el jardín durante la grabación"
        frames[0].save(sys.argv[2],save_all=True,append_images=frames[1:],loop=0,duration=100,optimize=True)
    final=page.evaluate("""()=>{const A=AS,I=A.S.isl,[ox,oy]=__garde.origin;A.P.iframe=1e5;A.P.need=1e7;A.S.spawnT=999;
      const b=A.S.boss;b.hp=1;b.dmg=0;b.x=A.P.x+35;b.y=A.P.y;A.place(b,b.r);A.addMove('kiblast');
      for(let i=0;i<120&&A.S.boss;i++)A.tick(.1);if(A.S.boss||!(A.S.bossKills>=1))throw Error('No cayó Murasaki con el ataque del jugador');
      const drop=A.putPickup({k:'zeni',x:I.x+72,y:I.y+60});
      for(let i=0;i<90&&A.S.isl;i++){if(A.state==='play')A.tick(.1);else A.pick(0)}
      if(A.S.isl||A.S.map!=='musculo'||Math.hypot(A.P.x-ox,A.P.y-oy)>1||A.solid(A.P.x,A.P.y,5))throw Error('Mal retorno');
      if(!A.pickups().includes(drop)||A.solid(drop.x,drop.y,4))throw Error('Botín perdido');
      const regreso=[A.P.x,A.P.y],antes=A.S.zeni;A.P.x=drop.x;A.P.y=drop.y;A.place(A.P,5);
      for(let j=0;j<20&&!drop.got;j++)if(A.state==='play')A.tick(.1);else A.pick(0);
      if(!drop.got||A.pickups().includes(drop)||A.S.zeni<antes+10)throw Error('El botín no se pudo recoger tras regresar');
      return {regreso,murasakiDerrotado:A.S.bossKills,botinRegresa:true,zeniRecogidos:A.S.zeni-antes}}""")
    browser.close();assert not errors,errors;assert result['iguales']==119 and result['cambios']==1
    print(json.dumps({**result,**final,'pageErrors':errors},ensure_ascii=False))
