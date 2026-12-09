"""Final de Kid Buu: BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/kid_buu_kaioshin.py [prefijoPNG].
Adelanto de reloj y prueba separada del último golpe a un PV, sin alterar los guardados del jugador.
"""
import os,sys
from playwright.sync_api import sync_playwright
if __package__:
 from .garlic_mirador import MATRIZ
 from .whis_claro import verificar_final,sonda
 from .bills_claro import pagina,quitar_cambio_cell
else:
 from garlic_mirador import MATRIZ
 from whis_claro import verificar_final,sonda
 from bills_claro import pagina,quitar_cambio_cell
BASE='7d3f083e3c4cd09f2f0e128e445282c9356f9a84'
MATRIZ=MATRIZ.replace('s.banner.text,s.banner.sub','!!I.kaioshinKid,s.banner.text,s.banner.sub')
ENTRAR="""()=>{AS.start('goku','budokai');AS.S.t=899.99;AS.S.bossIdx=4;AS.S.spawnT=999;AS.tick(.08);if(AS.S.boss?.type!=='buu'||!AS.S.boss.final||AS.S.boss.hitoCampana!==5)throw Error('No es Kid Buu final');return AS.S.isl}"""
def inspeccion(src):
 return sonda(src).replace('window.AS={auditKits','window.kai={W:WORLD.kaioshin,tiles:TILES,seguro:ACC_CFG.photosens,decor:islandDecor};window.AS={auditKits')
FISICA="""()=>{const A=AS,casos=[['budokai','buu',5,true,'kaio'],['budokai','fatbuu',5,false,'kaio'],['budokai','buu',4,false,'lookout'],['kaioshin','buu',5,false,'kaio'],['kaio','buu',5,false,'kaio'],['budokai','piccoloB',1,false,'budokai'],['bills','whisB',5,false,'bills']];
 for(const [m,id,k,end,map] of casos){A.start('goku',m);A.S.endless=end;A.S.bossIdx=k;A.spawnBoss(id,k===5&&!end);if(A.S.isl.kaioshinKid||A.S.isl.map!==map)throw Error('Cambió otra arena '+[m,id,k,end])}
 const M=__cl.mojado;function seco(x,y,r){if(M(x,y)||A.solid(x,y,r))return false;for(let j=0;j<16;j++){let a=j*Math.PI/8;if(M(x+r*Math.cos(a),y+r*Math.sin(a)))return false}return true}
 const sectores=new Set;for(let j=0;j<128;j++){entrar();const B=A.S.boss,I=A.S.isl,P=A.P;if(!I.kaioshinKid||!seco(P.x,P.y,5)||!seco(B.x,B.y,B.r)||Math.hypot(B.x-P.x,B.y-P.y)<=5+B.r||Math.hypot(B.x-I.x,B.y-I.y)>I.pistaRadio-B.r)throw Error('Aparición solapada o mojada');sectores.add(Math.floor(((Math.atan2(B.y-P.y,B.x-P.x)+2*Math.PI)%(2*Math.PI))/(Math.PI/4)))}if(sectores.size!==8)throw Error('Faltan sectores');
 const I=entrar(),P=A.P,B=A.S.boss,W=kai.W;for(let j=0;j<360;j++){const a=j*Math.PI/180,o={x:P.x+90*Math.cos(a),y:P.y+90*Math.sin(a)};A.place(o,B.r);if(!seco(o.x,o.y,B.r)||!seco(o.x,o.y,0))throw Error('Rumbo de aparición no seguro '+j)}
 let agua=0,arboles=0;for(let y=-12;y<=12;y++)for(let x=-12;x<=12;x++){const wet=M(I.x+x*16+8,I.y+y*16+8);if(wet!==W.wet(x-15,y-8))throw Error('No coincide la orilla nativa');const n=kai.decor(I.x/16+x,I.y/16+y);if(n===__cl.D.zsword||n===__cl.D.kstemple||n===__cl.D.kaiohouse)throw Error('Hito de otro episodio');if(Math.hypot(x,y)<=9){if(wet)agua++;if(n===__cl.D.kstree)arboles++}}
 for(const [x,y] of [[6,2],[0,-6]])if(kai.decor(I.x/16+x+15,I.y/16+y+8))throw Error('Espada o edificio fuera del claro dibujados');if(!agua||!arboles)throw Error('Faltan lagunas o árboles');
 const libre=(x,y)=>Math.hypot(x,y)<161&&seco(I.x+x,I.y+y,5),ll=p=>p.join(','),inicio=[0,40],cola=[inicio],prev=new Map([[ll(inicio),null]]);
 for(let j=0;j<cola.length;j++){let [x,y]=cola[j];for(const [a,b] of [[8,0],[-8,0],[0,8],[0,-8]]){const pt=[x+a,y+b];if(!prev.has(ll(pt))&&libre(...pt)&&libre(x+a/2,y+b/2)){prev.set(ll(pt),[x,y]);cola.push(pt)}}}
 const rutas=[];for(const [hx,hy] of [[1,0],[-1,0],[0,1],[0,-1]]){const fin=[0,-8,8,-16,16,-24,24,-32,32].map(s=>[hx?hx*152:s,hy?hy*152:s]).find(v=>prev.has(ll(v)));if(!fin)throw Error('Sin salida seca '+[hx,hy]);const ruta=[];for(let q=fin;q;q=prev.get(ll(q)))ruta.push(q);ruta.reverse();
  const o={x:P.x,y:P.y};let pasos=0;for(const [x,y] of [...ruta.slice(1),...ruta.slice(0,-1).reverse()]){const dx=I.x+x-o.x,dy=I.y+y-o.y;for(let j=0;j<4;j++){A.move(o,dx/4,dy/4,5);if(!seco(o.x,o.y,5))throw Error('Pasillo bloqueado');pasos++}if(Math.hypot(o.x-I.x-x,o.y-I.y-y)>.1)throw Error('Desvío no planeado')}rutas.push({fin,pasos})}
 // Cualquier botín expulsado por el borde vuelve a una posición de suelo alcanzable.
 for(let k=0;k<8;k++){const a=k*Math.PI/4,o=A.putPickup({k:'zeni',x:I.x+240*Math.cos(a),y:I.y+240*Math.sin(a)});if(A.solid(o.x,o.y,4)||Math.hypot(o.x-I.x,o.y-I.y)>I.pistaRadio-4+.02)throw Error('Botín perdido fuera del campo')}
 return {negativos:casos.length,apariciones:128,rumbos:360,sectores:sectores.size,comparadas:625,lagunasCasillas:agua,arboles,rutas}}"""
DIBUJAR="""()=>{const A=AS,K=A.scHero('buu',4),F=new Set(Object.values(K).flatMap(a=>a?.R?[...a.R,...a.L]:[])),g=__cl.ctx,D=__cl.D,old=g.drawImage,aguas=new Set(kai.tiles.kspond);let n={buu:0,arbol:0,agua:0,espada:0,casa:0,templo:0};
 g.drawImage=function(s,...d){if(F.has(s))n.buu++;if(s===D.kstree)n.arbol++;if(aguas.has(s))n.agua++;if(s===D.zsword)n.espada++;if(s===D.kaiohouse)n.casa++;if(s===D.kstemple)n.templo++;return old.call(this,s,...d)};try{framesN(42)}finally{g.drawImage=old}
 if(A.S.boss.spr.pk!==K||A.SCPACK.h.buu[4]!=='as-buu-4'||!n.buu||!n.arbol||n.espada||n.casa||n.templo)throw Error('Atlas o terreno inesperado '+JSON.stringify(n));return n}"""
def main():
 with sync_playwright() as pw:
  b=pw.chromium.launch(headless=True,executable_path=os.getenv('BROWSER_BIN') or None,args=['--no-sandbox','--allow-file-access-from-files'])
  p,e=pagina(b,(760,390),BASE,mapa='budokai');old=p.evaluate(MATRIZ);assert not e;p.close()
  p,e=pagina(b,(760,390),sonda=inspeccion,mapa='budokai');new=p.evaluate(MATRIZ);diff=[(a,v) for a,v in zip(old,new) if a!=v];quitar_cambio_cell(diff);assert len(old)==len(new)==120 and len(diff)==1,diff
  a,v=diff[0];assert a[:3]==['budokai',5,'buu'] and a[:6]==v[:6] and a[6:9]==['kaio','PLANETA DE KAIO','kaiohouse'] and v[6:9]==['kaioshin','MUNDO KAIOSHIN',None] and a[9:-3]==v[9:-3] and a[-3:]==[False,'¡KID BUU!','PLANETA DE KAIO · derrota al jefe y elige una mejora'] and v[-3:]==[True,'¡KID BUU!','MUNDO KAIOSHIN · derrota al jefe y elige una mejora']
  p.evaluate('window.entrar='+ENTRAR);print('120 cotejados; excepción posterior de Cell comprobada;',p.evaluate(FISICA),flush=True);assert not e;p.close()
  for w,h in [(320,568),(760,390)]:
   for seguro in [False,True]:
    p,e=pagina(b,(w,h),mapa='budokai',sonda=inspeccion,seguro=seguro);p.wait_for_function("AS.scHero('buu',4)?.ok",polling=20);p.evaluate(ENTRAR);assert p.evaluate('kai.seguro')==seguro
    n=p.evaluate(DIBUJAR);assert n['agua']>0,n
    c=p.context.new_cdp_session(p);cx=int(w*.19);cy=int(h*.58);pos=p.evaluate('[AS.P.x,AS.P.y]')
    c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'id':1,'x':cx,'y':cy}]})
    c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'id':1,'x':cx-40,'y':cy-29}]});p.evaluate('framesN(36)');c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    assert p.evaluate('AS.P.x')<pos[0]-8
    if len(sys.argv)>1:
     p.evaluate("for(let i=0;i<220&&AS.S.banner?.boss;i++)framesN(1)");assert p.evaluate("AS.state==='play'&&AS.S.boss.type==='buu'");p.screenshot(path=sys.argv[1]+'-'+str(w)+('-seguro' if seguro else '')+'.png',scale='css')
    u=verificar_final(p,e,'budokai','buu');print(w,h,'seguro' if seguro else 'normal',n,'cofre >',u['opciones'],'cartas > victoria > infinito, sin doble pago',flush=True);p.close()
  b.close()
if __name__=='__main__':main()
