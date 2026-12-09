"""Chromium. Comparación del mismo director con el commit público: BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/zarbon_orilla.py [capturas]
El argumento es el prefijo (no directorio) de dos PNG opcionales.
"""
from pathlib import Path
import math,os,json,subprocess,sys
from playwright.sync_api import sync_playwright
if __package__:from .bills_claro import quitar_traslados_posteriores
else:from bills_claro import quitar_traslados_posteriores
ROOT=Path(__file__).resolve().parents[2]; SCRIPT='02 - Código del juego/script.js'; BASE='fea128745f2832e51bad1b814d2ac69f3df3d66f'
MATRIZ="""()=>{let out=[];for(const m of AS.maps())for(let k=0;k<5;k++){AS.start('goku',m);const s=AS.S;s.t=[180,360,540,720,900][k]-.01;s.bossIdx=k;s.spawnT=999;AS.tick(.08);const I=s.isl;out.push([m,k+1,s.boss.type,I.from,I.map,I.name,I.landmark||null,!!I.jardinMurasaki,!!I.namekDodoria,!!I.namekZarbon,s.banner.text,s.banner.sub])}return out}"""
INIT="""window.__q=[];window.requestAnimationFrame=f=>__q.push(f);window.t=performance.now();window.step=()=>{t+=1000/60;__q.splice(0).forEach(f=>f(t))};window.frame=n=>{for(let k=0;k<n;k++)step()};"""
def pagina(b,dims,dpr=1,old=False):
 p=b.new_page(viewport=dict(width=dims[0],height=dims[1]),device_scale_factor=dpr,has_touch=True,is_mobile=True)
 err=[];p.on('pageerror',lambda e:err.append(str(e)));p.add_init_script(INIT)
 # Son sondas de lectura; el director, las colisiones y los dibujos siguen siendo los originales.
 s=subprocess.check_output(['git','-C',str(ROOT),'show',BASE+':'+SCRIPT]).decode() if old else (ROOT/SCRIPT).read_text()
 s=s.replace('window.AS={auditKits','window.__z={mojado:onWaterAt,nativo:isWater};window.AS={auditKits')
 p.route('**/script.js*',lambda q:q.fulfill(status=200,content_type='application/javascript',body=s))
 p.goto((ROOT/'index.html').as_uri());p.wait_for_function('!!window.AS&&!!__q.length')
 p.evaluate("document.querySelector('#start').click();document.querySelector('[data-k=play]').click();document.querySelector('[data-map=namek]').click()");p.wait_for_function("AS.S.map==='namek'")
 return p,err
ENTRA="""()=>{AS.start('goku','namek');const A=AS;A.P.x=8;A.P.y=16;A.place(A.P,5);const from=[A.P.x,A.P.y];A.S.bossIdx=1;A.S.t=359.99;A.S.spawnT=999;A.tick(.08);return from}"""
FIS="""()=>{const A=AS;const seco=(x,y,r)=>{if(A.solid(x,y,r)||__z.mojado(x,y))return false;for(let i=0;i<8;i++){const a=i*Math.PI/4;if(__z.mojado(x+r*Math.cos(a),y+r*Math.sin(a)))return false}return true};
 for(const [m,id,k,end,map] of [['namek','zarbon',2,true,'budokai'],['yardrat','zarbon',1,false,'kame'],['namek','zarbon',1,false,'kame'],['namek','dodoria',1,false,'namek'],['namek','ginyu',3,false,'namek'],['namek','ginyu',2,false,'budokai']]){A.start('goku',m);A.S.endless=end;A.S.bossIdx=k;A.spawnBoss(id,false);const I=A.S.isl;if(I.namekZarbon||I.map!==map||Boolean(I.namekDodoria)!==(m==='namek'&&id==='dodoria'))throw Error('Guarda demasiado amplia '+m+' '+id)}
 let antes=Math.random,seed=27423;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};let dirs=new Set;
 try{for(let k=0;k<96;k++){entrar();let I=A.S.isl,B=A.S.boss;if(!seco(A.P.x,A.P.y,5)||!seco(B.x,B.y,B.r)||Math.hypot(B.x-I.x,B.y-I.y)>166-B.r||Math.hypot(B.x-A.P.x,B.y-A.P.y)<B.r+5)throw Error('Salida mojada o atrapada '+JSON.stringify([k,[A.P.x-I.x,A.P.y-I.y,seco(A.P.x,A.P.y,5)],[B.x-I.x,B.y-I.y,B.r,seco(B.x,B.y,B.r)],A.solid(B.x,B.y,B.r),Math.hypot(B.x-I.x,B.y-I.y)]));dirs.add(Math.floor(((Math.atan2(B.y-A.P.y,B.x-A.P.x)+2*Math.PI)%(2*Math.PI))/(Math.PI/4)))}}finally{Math.random=antes}
 const origen=entrar(),I=A.S.isl,B=A.S.boss;A.P.need=1e7;A.P.iframe=1e5;
 let nAgua=0;for(let y=-8;y<=0;y++)for(let x=-3;x<=5;x++)if(__z.mojado(I.x+x*16+8,I.y+y*16+8))nAgua++;if(nAgua!==45)throw Error('Lago distinto '+nAgua);
 for(let y=-10;y<=10;y++)for(let x=-10;x<=10;x++)if(__z.nativo(43+x,-69+y)!==__z.mojado(I.x+x*16+8,I.y+y*16+8))throw Error('No coincide el recorte');
 const libre=(x,y)=>Math.hypot(x,y)<=160&&seco(I.x+x,I.y+y,5);const viejo=[-56,-56],este=[104,-56];
 function camino(start,end,side){let k=(x,y)=>x+','+y,q=[start],came=new Map([[k(...start),null]]);
  for(let n=0;n<q.length;n++){const [x,y]=q[n];if(x===end[0]&&y===end[1]){let ruta=[[x,y]],cur;while(cur=came.get(k(...ruta[ruta.length-1])))ruta.push(cur);ruta.reverse();
    const o={x:I.x+start[0],y:I.y+start[1]};for(const [a,b] of ruta.slice(1)){const dx=I.x+a-o.x,dy=I.y+b-o.y;for(let j=0;j<4;j++){A.move(o,dx/4,dy/4,5);if(!seco(o.x,o.y,5))throw Error('Atajo por agua')}if(Math.hypot(o.x-I.x-a,o.y-I.y-b)>.1)throw Error('Colisión')}return ruta.length}
   for(const [a,b] of [[x-8,y],[x+8,y],[x,y-8],[x,y+8]]){if(came.has(k(a,b))||!libre(a,b)||!libre((x+a)/2,(y+b)/2))continue;if(a>=-32&&a<=80&&(side===1&&b>-96||side===2&&b<-16))continue;came.set(k(a,b),[x,y]);q.push([a,b])}}
  throw Error('Sin ruta seca '+start+' '+end+' lado '+side)}
 let norte=camino(viejo,este,1),sur=camino(viejo,este,2);const accesos=[[0,-144],[0,144],[-144,0],[144,0]].map(v=>camino(v,[0,40],0));for(const v of [[1,0],[-1,0],[0,1],[0,-1]]){A.P.x=I.x+200*v[0];A.P.y=I.y+200*v[1];A.tick(.04);if(Math.abs(Math.hypot(A.P.x-I.x,A.P.y-I.y)-166)>1)throw Error('Fuga')}
 A.P.x=I.x;A.P.y=I.y+40;B.hp=1;B.x=A.P.x+44;B.y=A.P.y;A.place(B,B.r);A.addMove('kiblast');
 for(let i=0;i<180&&A.S.boss;i++)A.tick(.1);if(A.S.boss||!A.S.bossKills)throw Error('Sigue jefe');
 const cofre=A.pickups().find(v=>v.bossReward),prev=!!A.S.mastery;if(!cofre&&!prev)throw Error('Falta cofre');
 const drop=A.putPickup({k:'zeni',x:I.x+28,y:I.y+19});for(let i=0;i<100&&A.S.isl;i++)if(A.state==='play')A.tick(.1);else A.pick(0);
 if(A.S.isl||A.S.map!=='namek'||Math.hypot(A.P.x-origen[0],A.P.y-origen[1])>1||A.solid(A.P.x,A.P.y,5))throw Error('Mal retorno');
 let regreso=[A.P.x,A.P.y],z=A.S.zeni;function recoge(v){for(let j=0;j<180&&!v.got;j++){if(A.state!=='play'){A.pick(0);continue}const dx=v.x-A.P.x,dy=v.y-A.P.y,d=Math.max(.1,Math.hypot(dx,dy));A.move(A.P,2*dx/d,2*dy/d,5);A.tick(.05)}if(!v.got)throw Error('Objeto inalcanzable')}
 recoge(drop);const zeni=A.S.zeni-z;if(zeni!==10)throw Error('Zeni');if(cofre)recoge(cofre);return {origen,regreso,apariciones:96,sectoresSecos:dirs.size,lago:nAgua,orillaOeste:viejo,orillaEste:este,pasosNorte:norte,pasosSur:sur,accesos,cofre:true,zeni}}"""
def manual(p,x,y):
 p.evaluate("([x,y])=>{entrar();let I=AS.S.isl;AS.P.x=I.x+x;AS.P.y=I.y+y;AS.P.iframe=1e5;AS.P.need=1e6;AS.P.cast=null;AS.S.boss.x=I.x+115;AS.S.boss.y=I.y+48;AS.S.boss.stun=8}",[x,y]);before=p.evaluate('[AS.P.x,AS.P.y,__z.mojado(AS.P.x,AS.P.y)]')
 p.keyboard.down('ArrowRight');p.evaluate('AS.tick(.065)');p.keyboard.up('ArrowRight');after=p.evaluate('[AS.P.x,AS.P.y,__z.mojado(AS.P.x,AS.P.y)]')
 assert before[2]==after[2] and abs(after[1]-before[1])<.1;return after[0]-before[0]
def main():
 with sync_playwright() as pw:
  b=pw.chromium.launch(headless=True,executable_path=os.getenv('BROWSER_BIN') or None,args=['--no-sandbox','--allow-file-access-from-files'])
  original,e=pagina(b,(760,390),2,True);base=original.evaluate(MATRIZ);assert not e;original.close();p,e=pagina(b,(760,390),2);rows=p.evaluate(MATRIZ);diff=[(a,v) for a,v in zip(base,rows) if a!=v];quitar_traslados_posteriores(diff);assert len(base)==len(rows)==120 and len(diff)==2,diff
  torneo=next((a,v) for a,v in diff if a[:2]==['poder',1]);a,v=torneo
  assert a[2:7]==['dyspoB','poder','kame','KAME HOUSE','kamehouse'] and v[2:7]==['dyspoB','poder','poder','TORNEO DEL PODER',None] and a[7:-1]==v[7:-1] and v[-1]=='TORNEO DEL PODER · derrota al jefe y elige una mejora';diff.remove(torneo)
  ant,nue=diff[0];assert ant[:6]==['namek',2,'zarbon','namek','budokai','TORNEO DE ARTES MARCIALES'] and nue[:10]==['namek',2,'zarbon','namek','namek','NAMEK · ORILLA DEL LAGO',None,False,False,True];p.evaluate('window.entrar='+ENTRA);print(json.dumps({'sinCambios':117,'anterior':ant,'actual':nue,'prueba':p.evaluate(FIS)},ensure_ascii=False),flush=True)
  seco=manual(p,-56,-56);agua=manual(p,24,-56);assert seco>0 and abs(agua/seco-.85)<.003,(seco,agua);print('Velocidad relativa en agua:',round(agua/seco,3));assert not e;p.close()
  for w,h in [(760,390),(320,568)]:
   p,e=pagina(b,(w,h),2);p.evaluate('window.entrar='+ENTRA);p.evaluate("let seed=5832;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};entrar();frame(15)");c=p.context.new_cdp_session(p);cx=int(w*.19);cy=int(h*.58)
   def touch(k,x=0,y=0):c.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':([] if k=='touchEnd' else [{'id':1,'x':x,'y':y}])})
   antes=p.evaluate('[AS.P.x,AS.P.y]');touch('touchStart',cx,cy);touch('touchMove',cx-25,cy-41);p.evaluate('frame(75)');touch('touchMove',cx,cy-41);p.evaluate('frame(60)');touch('touchEnd');p.evaluate('frame(10)')
   final=p.evaluate('[AS.P.x,AS.P.y,AS.S.isl?.namekZarbon,AS.S.boss?.type]');assert final[2:]==[True,'zarbon'] and math.dist(antes,final[:2])>30 and not e,(antes,final,e)
   if len(sys.argv)>1:
    p.evaluate("()=>{for(let n=0;n<360;n++){frame(1);const b=AS.S.boss;if(!b)throw Error('Falta Zarbon');if(!AS.S.banner?.boss&&!AS.beamsN()&&AS.ebeamT()===null&&Math.abs(b.x-AS.P.x)<64&&b.y-AS.P.y<32&&b.y-AS.P.y>-42&&b.flash<=0&&Math.hypot(b.x-AS.P.x,b.y-AS.P.y)>20)return}throw Error('No hay cuadro despejado')}")
    p.screenshot(path=sys.argv[1]+'-'+str(w)+'.png',scale='css')
   p.close()
  b.close()
if __name__=='__main__':main()
