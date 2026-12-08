"""Monte Paoz: comprueba la madera, no la copa, con el movimiento y el dibujo del juego.
BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/paoz_raices.py [--base REF] [--gif salida.gif]
La comparación lee el script público anterior; no hay red ni cambios en la partida guardada.
"""
import argparse, base64, io, json, os, subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[2]
SCRIPT="02 - Código del juego/script.js"
BASE="76e00eae9a6b2b6bb4d78b56c85af18ea5d1f61a"
INIT="""window.__q=[];window.requestAnimationFrame=f=>__q.push(f);let sem=1271;Math.random=()=>{sem=(Math.imul(sem,1664525)+1013904223)>>>0;return sem/4294967296};window.t=performance.now();window.frame=n=>{for(let k=0;k<n;k++){t+=1000/60;__q.splice(0).forEach(f=>f(t))}};"""
READ="""window.__paoz={WORLD,DECOR,h2,ctx,cam,view};window.AS={auditKits"""
def page(b,src,w,h,no_tree=False):
    p=b.new_page(viewport={"width":w,"height":h},device_scale_factor=1,has_touch=True,is_mobile=True)
    errs=[];p.on("pageerror",lambda e:errs.append(str(e)));p.add_init_script(INIT)
    # Conserva la imagen real en los dos juegos. En la tercera página falla solo ftree, para probar el dibujo de reserva.
    if no_tree:
        js=(ROOT/"02 - Código del juego/escenarios_tiles.js").read_text()+"\ndelete window.ESC_DECOR.ftree;"
        p.route("**/escenarios_tiles.js*",lambda q:q.fulfill(status=200,content_type="application/javascript",body=js))
    src=src.replace("window.AS={auditKits",READ);p.route("**/script.js*",lambda q:q.fulfill(status=200,content_type="application/javascript",body=src))
    p.goto((ROOT/"index.html").as_uri());p.wait_for_function("!!window.AS&&!!__q.length")
    p.evaluate("document.querySelector('#start').click();document.querySelector('[data-k=play]').click();document.querySelector('[data-map=paoz]').click()")
    p.wait_for_function("AS.S.map==='paoz'&&AS.scHero('goku',0)?.ok&&__paoz.DECOR.ftree.width==="+("22" if no_tree else "32"))
    return p,errs

# Testigo de mapa encontrado en el decor real y separado de otros props: no depende de la cámara.
LOCATE="""()=>{const {DECOR:D,WORLD:W,h2,ctx}=__paoz,w=W.paoz;let cand=[];
 for(let ty=-12;ty<=12;ty++)for(let tx=-12;tx<=12;tx++)if(!w.special(tx,ty)&&w.decor(tx,ty,h2(tx,ty,3))===D.ftree)cand.push([tx,ty]);
 for(const [tx,ty] of cand.sort((a,b)=>a[0]**2+a[1]**2-b[0]**2-b[1]**2)){
  const x=tx*16+8+(h2(tx,ty,4)*8|0),y=ty*16+8+(h2(tx,ty,6)*8|0)+(D.ftree.height/2)-4;
  let libre=true;for(let j=-2;j<=2;j++)for(let i=-2;i<=2;i++)if((i||j)&&AS.obstacle(tx+i,ty+j))libre=false;
  if(!libre)continue;window.testigo={tx,ty,x,y};AS.P.x=x+10.5;AS.P.y=y+22;AS.S.spawnT=999;AS.P.need=1e7;AS.P.sigT=999;
  let n=0,old=ctx.drawImage;ctx.drawImage=function(src,...args){if(src===D.ftree)n++;return old.call(this,src,...args)};try{frame(35)}finally{ctx.drawImage=old}
  if(!n)throw Error('Árbol no dibujado');return {tx,ty,x,y,dibujado:true,ancho:D.ftree.width}
 }throw Error('No hay árbol aislado')}"""
FEET="""()=>{const {x,y,tx,ty}=testigo,q=AS.obstacle(tx,ty),d=__paoz.DECOR.ftree;
 const rows=[],datos=d.getContext('2d').getImageData(0,0,d.width,d.height).data;
 for(const i of [6,25]){const n=(27*d.width+i)*4;rows.push([...datos.slice(n,n+4)])}
 const pasada=[];for(const dx of [-10.5,-9.5,9.5,10.5])for(const dy of [-1,1]){
  const o={x:x+dx,y:y+dy*22};if(AS.solid(o.x,o.y,5))throw Error('Entrada ya sólida');let hit=0;
  for(let k=0;k<44;k++)hit|=AS.move(o,0,-dy,5);
  pasada.push([dx,dy,hit,Math.round((o.y-y)*dy)]);}
 // Contorno desde ambos flancos: presionar diagonal contra la raíz, salir al lateral y dar la vuelta sin teletransportes.
 let vueltas=0,pasos=0;for(const side of [-1,1]){const o={x:x+side*10.5,y:y+22};
  const move=(dx,dy,n)=>{for(let i=0;i<n;i++){AS.move(o,dx,dy,5);if(AS.solid(o.x,o.y,5))throw Error('Solape al andar');pasos++}};
  move(0,-1,22);move(side*.7,-.7,14);move(0,-1,22);move(-side,0,20);
  if(o.y>y-8||Math.abs(o.x-x)>5)throw Error('Atasco diagonal');move(0,-1,1);vueltas++}
 // Copa sólida en la imagen, pero el pie pasa por detrás a r=5, por ambos lados.
 let cielo=0;for(const cx of [x-10,x+10]){let o={x:cx-4,y:y-14};for(let k=0;k<8;k++){if(AS.move(o,1,0,5))throw Error('Copa convertida en pared');cielo++}}
 return {q,raices:rows,pasada,vueltas,pasos,copa:cielo}}"""
MATRIX="""()=>{const {DECOR:D,WORLD:W,h2}=__paoz,keys=new Map(Object.entries(D).map(([k,v])=>[v,k])),out={};for(const id of ['kame','paoz','budokai','redribbon']){AS.start('goku',id);const w=W[id];for(let y=-26;y<=26;y++)for(let x=-26;x<=26;x++){let q=AS.obstacle(x,y);if(q)out[[id,x,y].join('/')]=[keys.get(w.decor(x,y,h2(x,y,3)))||'grada',q]}}return out}"""
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--base",default=BASE);ap.add_argument("--gif",type=Path);args=ap.parse_args()
    base=subprocess.check_output(["git","-C",str(ROOT),"show",args.base+":"+SCRIPT]).decode();src=(ROOT/SCRIPT).read_text()
    with sync_playwright() as pw:
        b=pw.chromium.launch(headless=True,executable_path=os.getenv("BROWSER_BIN") or None,args=["--no-sandbox","--allow-file-access-from-files"])
        results=[];matrices=[]; clips=[]
        for fixed,script in [(False,base),(True,src)]:
            p,errs=page(b,script,320,568);loc=p.evaluate(LOCATE);data=p.evaluate(FEET)
            assert all(a[3]==255 and max(a[:3])-min(a[:3])>30 for a in data["raices"]),data
            assert all((h!=0 and rem>=4) if fixed else (h==0 and rem==-22) for _,_,h,rem in data["pasada"]),data
            matrices.append(p.evaluate(MATRIX));assert not errs; p.close()
            results.append([loc,data])
            if args.gif:clips.append(film(b,script,fixed))
        a,c=matrices;assert a.keys()==c.keys()
        dif=[k for k in a if a[k]!=c[k]]
        assert dif and all(k.startswith("paoz/") and a[k][0]==c[k][0]=="ftree" and a[k][1]["rx"]==4 and c[k][1]["rx"]==10 and {**a[k][1],"rx":10}==c[k][1] for k in dif)
        p,errs=page(b,src,760,390);p.evaluate(LOCATE)
        ruta=p.evaluate("""()=>{const {x,y}=testigo;const coin=AS.putPickup({k:'zeni',x,y});AS.dropGem(x,y,2);const gem=AS.gems().at(-1);
        for(const [obj,r] of [[coin,4],[gem,3]]){if(AS.solid(obj.x,obj.y,r))throw Error('Botín atrapado');AS.P.x=obj.x;AS.P.y=obj.y;AS.place(AS.P,5);AS.tick(.32)}
        if(AS.pickups().includes(coin)||AS.gems().includes(gem))throw Error('No se puede recoger el botín');
        const w=__paoz.WORLD.paoz,tr=[[-10,-1.7],[-6,-3.15],[2,-1.15],[10,1.1],[10,21],[3.5,21.6],[-7.7,13],[-10,8],[-10,-1.7]],o={x:tr[0][0]*16,y:tr[0][1]*16};let pasos=0;
        for(let i=1;i<tr.length;i++){let [a,b]=tr[i-1],[c,d]=tr[i],n=Math.ceil(Math.hypot(c-a,d-b)*8);for(let j=1;j<=n;j++){let x=(a+(c-a)*j/n)*16,y=(b+(d-b)*j/n)*16;AS.move(o,x-o.x,y-o.y,5);if(Math.hypot(o.x-x,o.y-y)>1||w.wet(Math.floor(x/16),Math.floor(y/16)))throw Error('Vuelta bloqueada o mojada');pasos++}}return {pasos,premios:2}}""")
        assert ruta["pasos"]==617 and not errs;p.close()
        p,errs=page(b,src,760,390,True);loc=p.evaluate(LOCATE);q=p.evaluate("AS.obstacle(testigo.tx,testigo.ty)");assert loc["ancho"]==22 and (q["rx"],q["ry"])==(4,3) and not errs;p.close()
        if clips:
            from PIL import Image,ImageDraw,ImageFont
            pairs=[]
            for antes,despues in zip(*clips):
                out=Image.new("RGB",(496,248),"#151923");out.paste(antes,(0,28));out.paste(despues,(250,28));g=ImageDraw.Draw(out);f=ImageFont.load_default(size=16);g.text((8,5),"ANTES / cruza el tronco",font=f,fill="white");g.text((258,5),"AHORA / lo rodea",font=f,fill="white");pairs.append(out)
            pairs[0].save(args.gif,save_all=True,append_images=pairs[1:],duration=100,loop=0,optimize=False,disposal=2)
        print(json.dumps({"base":args.base,"muestra":results,"huellasSinCambios":len(a)-len(dif),"arbolesCorregidos":len(dif),"reserva":q,"ruta":ruta},ensure_ascii=False));b.close()
def film(b,script,fixed):
    from PIL import Image
    p,err=page(b,script,320,568);loc=p.evaluate(LOCATE);c=p.context.new_cdp_session(p);cx,cy=65,360
    def touch(k,dx=0,dy=0):
        c.send("Input.dispatchTouchEvent",{"type":k,"touchPoints":[] if k=="touchEnd" else [{"id":1,"x":cx+dx,"y":cy+dy}]})
    p.evaluate("window.ultMov=null;document.addEventListener('pointermove',e=>{window.ultMov=[e.clientX,e.clientY]},true)")
    imgs=[];tr=[];activo=False
    # Soltar al parar y confirmar la entrega de cada contacto antes del avance fijo del reloj.
    for dx,dy,n in [(0,0,4),(0,-40,4),(0,0,6),(26,-31,3),(0,-40,2),(-35,0,2),(0,0,6)]:
        if dx or dy:
            if not activo:touch("touchStart");activo=True
            p.evaluate("window.ultMov=null");touch("touchMove",dx,dy)
            p.wait_for_function("a=>ultMov&&Math.abs(ultMov[0]-a[0])<2&&Math.abs(ultMov[1]-a[1])<2",arg=[cx+dx,cy+dy],polling=20,timeout=3000)
        elif activo:touch("touchEnd");activo=False
        for _ in range(n):
            data=p.evaluate("""()=>{frame(6);const {view,cam}=__paoz,c=document.createElement('canvas');c.width=246;c.height=220;
            // Solo recorte de los píxeles ya pintados: cámara fija editorial sobre la primera raíz.
            c.getContext('2d').drawImage(view,2*(testigo.x-Math.floor(cam.x))-123,2*(testigo.y-Math.floor(cam.y))-145,246,220,0,0,246,220);return c.toDataURL()}""")
            imgs.append(Image.open(io.BytesIO(base64.b64decode(data.split(",")[1]))).convert("RGB"))
        tr.append(p.evaluate("[+(AS.P.x-testigo.x).toFixed(1),+(AS.P.y-testigo.y).toFixed(1)]"))
    assert not err;print("joystick",tr,flush=True);assert (tr[1][1]>4 and tr[-1][1]<-8) if fixed else tr[1][1]<-10;p.close();return imgs
if __name__=="__main__":main()
