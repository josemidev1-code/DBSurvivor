"""Tercer combate de Juegos de Cell. BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/cell_cuadrilatero.py [prefijoPNG].
Campaña real con reloj adelantado; último PV preparado en prueba separada, no una partida de nueve minutos.
"""
import os,sys
from playwright.sync_api import sync_playwright
if __package__:
 from .bills_claro import pagina
 from .kid_buu_kaioshin import MATRIZ
 from .whis_claro import sonda
else:
 from bills_claro import pagina
 from kid_buu_kaioshin import MATRIZ
 from whis_claro import sonda
BASE='539e98e97807813c67c64e3296a04788d592bc0d'
# Añadir los restantes datos de combate directamente del enemigo, tanto al ejecutar la base como el candidato.
MATRIZ=MATRIZ.replace('s.banner.text,s.banner.sub','b.dmg,b.spd,b.r,!!I.ringCellPerfecto,s.banner.text,s.banner.sub')
ENTRAR="""()=>{AS.start('goku','arena');const p=AS.P;p.x=8;p.y=16;AS.place(p,5);const from=[p.x,p.y];AS.S.t=539.99;AS.S.bossIdx=2;AS.S.spawnT=999;AS.tick(.08);if(AS.S.boss?.type!=='cell'||AS.S.boss.hitoCampana!==3||AS.S.boss.final)throw Error('El director no seleccionó Cell tercero');return from}"""
def inspeccion(src):
 return sonda(src).replace('window.AS={auditKits','window.ringQA={W:WORLD.arena,spawn,seguro:ACC_CFG.photosens,isla:islandTick};window.AS={auditKits')
FISICA="""()=>{const A=AS,casos=[['arena','cell',3,true,'namek'],['lookout','cell',3,false,'namek'],['arena','cell',4,false,'lookout'],['arena','cellimpB',1,false,'kame'],['arena','cellsemiB',2,false,'budokai'],['arena','cellimpB',3,false,'namek'],['arena','cellsemiB',3,false,'namek'],['namek','ginyu',3,false,'namek'],['bills','whisB',5,false,'bills']];
 for(const [m,id,k,end,map] of casos){A.start('goku',m);A.S.endless=end;A.S.bossIdx=k;A.spawnBoss(id,k===5&&!end);if(A.S.isl.ringCellPerfecto||A.S.isl.map!==map)throw Error('Cambió otra arena '+[m,id,k,end])}
 A.start('goku','namek');const cui=ringQA.spawn('cuiE',40,16);if(!cui.fintaNamek)throw Error('Cui sin rutina de Namek');
 const sectores=new Set;for(let n=0;n<96;n++){entrar();const I=A.S.isl,P=A.P,B=A.S.boss;if(!I.ringCellPerfecto||A.solid(P.x,P.y,5)||A.solid(B.x,B.y,B.r)||Math.hypot(B.x-P.x,B.y-P.y)<=5+B.r)throw Error('Aparición solapada');sectores.add(Math.floor(((Math.atan2(B.y-P.y,B.x-P.x)+2*Math.PI)%(2*Math.PI))/(Math.PI/4)))}if(sectores.size!==8)throw Error('Faltan sectores de aparición');
 const I=A.S.isl,P=A.P,B=A.S.boss,W=ringQA.W;for(let n=0;n<360;n++){let a=n*Math.PI/180;if(A.solid(P.x+90*Math.cos(a),P.y+90*Math.sin(a),B.r))throw Error('Rumbo de aparición bloqueado '+n)}
 let casillas=0;for(let y=-13;y<=13;y++)for(let x=-13;x<=13;x++){const wx=I.x+16*x+8,wy=I.y+16*y+8;
  if(W.special(x,y)===A.solid(wx,wy,5)||__cl.mojado(wx,wy))throw Error('El suelo dibujado y el transitable discrepan '+[x,y]);casillas++}
 let pasos=0;const XY=[[-1,0],[1,0],[0,-1],[0,1],[-1,-1],[-1,1],[1,-1],[1,1]];
 for(const [dx,dy] of XY){P.x=I.x+8;P.y=I.y+8;const hp=P.hp;
  for(let n=0;n<105;n++){A.move(P,2*dx,2*dy,5);ringQA.isla();pasos++}
  const distX=P.x-I.x-8,distY=P.y-I.y-8;
  if(Math.abs(distX-179*dx)>2||Math.abs(distY-179*dy)>2||!A.solid(P.x+3*dx,P.y+3*dy,5)||A.solid(P.x,P.y,5)||P.hp!==hp)throw Error('Borde físico o daño '+[dx,dy,distX,distY]);
  for(let n=0;n<89;n++){if(A.move(P,-2*dx,-2*dy,5))throw Error('No se puede retroceder');ringQA.isla();pasos++}if(Math.hypot(P.x-I.x-8,P.y-I.y-8)>2)throw Error('Retorno bloqueado');
  for(const r of [3,4,5,B.r]){const o={x:I.x+8+400*dx,y:I.y+8+400*dy};A.place(o,r);if(A.solid(o.x,o.y,r)||Math.abs(o.x-I.x-8)>184-r||Math.abs(o.y-I.y-8)>184-r)throw Error('Objeto fuera');}
 }
 return {casillas,pasos,apariciones:96,sectores:sectores.size,rumbos:360,controles:casos.length+1}}"""
DIBUJAR="""()=>{const g=__cl.ctx,W=ringQA.W,old=g.drawImage,oldTile=W.tile,K=AS.scHero('cell',2),f=new Set(Object.values(K).flatMap(a=>a?.R?[...a.R,...a.L]:[])),n={cell:0,piedra:0,estepa:0,nave:0,pilares:0};
 g.drawImage=function(s,...d){if(f.has(s))n.cell++;if(s===__cl.D.fship)n.nave++;if(s===__cl.D.pillar)n.pilares++;return old.call(this,s,...d)};
 W.tile=function(tx,ty,x,y,...d){if(x<__cl.VW&&x+16>0&&y<__cl.VH&&y+16>0)n[this.special(tx,ty)?'piedra':'estepa']++;return oldTile.call(this,tx,ty,x,y,...d)};
 try{framesN(45)}finally{g.drawImage=old;W.tile=oldTile}if(AS.S.boss.spr.pk!==K||AS.SCPACK.h.cell[2]!=='as-cell-2'||!n.cell||!n.piedra||!n.estepa||n.nave||n.pilares)throw Error('Atlas o terreno '+JSON.stringify(n));return n}"""
BOTIN="""()=>{const A=AS,from=entrar(),I=A.S.isl,P=A.P,B=A.S.boss;P.iframe=1e5;P.need=1e7;
 // Último golpe preparado, cerca de la esquina NE: el botín sale, se traslada y se recoge en el mapa abierto.
 P.x=I.x+70;P.y=I.y-153;B.x=I.x+174;B.y=P.y;A.place(B,B.r);B.hp=1;B.stun=12;A.addMove('kiblast');
 const mon=A.putPickup({k:'zeni',x:I.x+203,y:I.y-180});if(A.solid(mon.x,mon.y,4))throw Error('Premio inaccesible');
 for(let i=0;i<240&&A.S.boss;i++)A.tick(.1);if(A.S.boss||A.S.bossKills!==1||A.S.won||!window.__cofre||__cofre.solido)throw Error('No cayó Cell o el cofre no está en el suelo');
 const caja=A.pickups().find(v=>v.bossReward);if(!caja)throw Error('Falta el cofre para el regreso');
 for(let i=0;i<100&&A.S.isl;i++)A.tick(.1);if(A.S.isl||A.S.map!=='arena'||Math.hypot(P.x-from[0],P.y-from[1])>1||A.solid(P.x,P.y,5))throw Error('Regreso incorrecto');
 const z=A.S.zeni;function recoge(v){for(let i=0;i<360&&!v.got&&A.state==='play';i++){const dx=v.x-P.x,dy=v.y-P.y,d=Math.max(.1,Math.hypot(dx,dy));A.move(P,dx*2/d,dy*2/d,5);A.tick(.025)}}
 recoge(caja);if(A.state!=='levelup'||!A.S.mastery||!caja.got||A.S.zeni<z+60)throw Error('El cofre no abre sus cartas');
 ringQA.moneda=mon;ringQA.saldo=z;return {opciones:document.querySelectorAll('#ups button').length,from,cofre:[caja.x,caja.y],moneda:[mon.x,mon.y],prueba:'último PV preparado'}}"""
def main():
 with sync_playwright() as pw:
  b=pw.chromium.launch(headless=True,executable_path=os.getenv('BROWSER_BIN') or None,args=['--no-sandbox','--allow-file-access-from-files'])
  p,e=pagina(b,(760,390),BASE,mapa='arena');antes=p.evaluate(MATRIZ);assert not e;p.close()
  p,e=pagina(b,(760,390),sonda=inspeccion,mapa='arena');ahora=p.evaluate(MATRIZ)
  diff=[(a,v) for a,v in zip(antes,ahora) if a!=v];assert len(antes)==len(ahora)==120 and len(diff)==1,diff
  a,v=diff[0];assert a[:3]==['arena',3,'cell'] and a[:6]==v[:6] and a[6:9]==['namek','NAMEK · NAVE DE FREEZER','fship'] and v[6:9]==['arena','JUEGOS DE CELL',None] and a[9:-3]==v[9:-3] and a[-3:]==[False,'¡CELL PERFECTO!','NAMEK · NAVE DE FREEZER · derrota al jefe y elige una mejora'] and v[-3:]==[True,'¡CELL PERFECTO!','JUEGOS DE CELL · derrota al jefe y elige una mejora']
  p.evaluate('window.entrar='+ENTRAR);print('119/120 hitos idénticos;',p.evaluate(FISICA),flush=True);assert not e;p.close()
  for w,h in [(320,568),(760,390)]:
   for seguro in [False,True]:
    p,e=pagina(b,(w,h),mapa='arena',sonda=inspeccion,seguro=seguro);p.wait_for_function("AS.scHero('cell',2)?.ok",polling=20);p.evaluate('window.entrar='+ENTRAR);p.evaluate('entrar()');assert p.evaluate('ringQA.seguro')==seguro
    c=p.context.new_cdp_session(p);x=int(w*.19);y=int(h*.58);pos=p.evaluate('[AS.P.x,AS.P.y]')
    c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'id':1,'x':x,'y':y}]});c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'id':1,'x':x+33,'y':y+32}]})
    p.evaluate('framesN(63)');c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});assert p.evaluate('AS.P.x')>pos[0]+18 and p.evaluate('AS.P.y')>pos[1]+18
    n=p.evaluate(DIBUJAR)
    if len(sys.argv)>1:
     # Tras la entrada, correr por la cuerda lateral para separar las dos siluetas sin recolocarlas.
     c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'id':1,'x':x,'y':y}]});c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'id':1,'x':x-48,'y':y}]})
     separacion=p.evaluate("""()=>{for(let i=0;i<110;i++){framesN(1);const b=AS.S.boss,p=AS.P,d=Math.hypot(b.x-p.x,b.y-p.y);if(!AS.S.banner?.boss&&d>36&&d<75&&b.flash<=0&&!AS.beamsN()&&AS.ebeamT()===null)return d}return 0}""")
     c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});assert separacion and p.evaluate("AS.state==='play'&&AS.S.boss.type==='cell'"),separacion;p.screenshot(path=sys.argv[1]+'-'+str(w)+('-seguro' if seguro else '')+'.png',scale='css')
    u=p.evaluate(BOTIN);assert u['opciones']==3 and not e,(u,e);p.locator('#ups button').first.click();assert p.evaluate("AS.state==='play'&&AS.S.map==='arena'&&!AS.S.isl&&!AS.S.mastery&&!AS.S.won") and not e
    assert p.evaluate("""()=>{for(let j=0;j<180&&!ringQA.moneda.got;j++){let v=ringQA.moneda,q=AS.P,dx=v.x-q.x,dy=v.y-q.y,d=Math.max(.1,Math.hypot(dx,dy));AS.move(q,dx*2/d,dy*2/d,5);AS.tick(.025)}return !!ringQA.moneda.got&&AS.S.zeni>=ringQA.saldo+70}""")
    print(w,h,'seguro' if seguro else 'normal',n,u,flush=True);p.close()
  b.close()
if __name__=='__main__':main()
