"""Whis, quinto y último hito de Bills. BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/whis_claro.py
El reloj se adelanta y se ensaya el último golpe a un PV. No simula quince minutos de supervivencia.
"""
import json,os
from playwright.sync_api import sync_playwright
if __package__:
 from .bills_claro import pagina,quitar_cambio_mirador,quitar_cambio_kid,quitar_cambio_cell
 from .dyspo_recinto import MATRIZ
else:
 from bills_claro import pagina,quitar_cambio_mirador,quitar_cambio_kid,quitar_cambio_cell
 from dyspo_recinto import MATRIZ
BASE='6eec99de18af7aac0a19dad9f9966e84b003091b'
MATRIZ=MATRIZ.replace('s.banner.text,s.banner.sub','!!I.billsVegeta,!!I.billsWhis,!!b.final,b.hitoCampana,s.banner.text,s.banner.sub')
ENTRAR="""()=>{AS.start('goku','bills');AS.S.t=899.99;AS.S.bossIdx=4;AS.S.spawnT=999;AS.tick(.08);if(!AS.S.isl.billsWhis||AS.S.boss.type!=='whisB'||!AS.S.boss.final||AS.S.boss.hitoCampana!==5)throw Error('No es el Whis final del director')}"""
CONTROLES="""()=>{const A=AS,casos=[['bills','vegetaSB',1,false,'bills',true],['bills','whisB',5,true,'kaio',false],['kaio','frieza100',5,false,'kaio',false],['kaio','whisB',5,false,'kaio',false],['bills','whisB',4,false,'lookout',false],['bills','freezaF',5,false,'kaio',false]];
 for(const [m,id,k,end,arena,vegeta] of casos){A.start('goku',m);A.S.endless=end;A.S.bossIdx=k;A.spawnBoss(id,k===5&&!end);const I=A.S.isl;if(I.billsWhis||!!I.billsVegeta!==vegeta||I.map!==arena||(arena==='kaio'&&I.landmark!=='kaiohouse'))throw Error('Encuentro ajeno modificado: '+[m,id,k,end])}
 const sectores=new Set;for(let i=0;i<80;i++){entrar();const I=A.S.isl,B=A.S.boss;for(const [o,r] of [[A.P,5],[B,B.r]]){if(A.solid(o.x,o.y,r)||Math.hypot(o.x-I.x,o.y-I.y)>I.pistaRadio-r)throw Error('Aparición bloqueada');for(let j=0;j<8;j++){const a=j*Math.PI/4;if(__cl.mojado(o.x+r*Math.cos(a),o.y+r*Math.sin(a)))throw Error('Aparición mojada')}}const d=Math.hypot(B.x-A.P.x,B.y-A.P.y);if(d<=B.r+5)throw Error('Aparición encima del jugador');sectores.add(Math.floor(((Math.atan2(B.y-A.P.y,B.x-A.P.x)+2*Math.PI)%(2*Math.PI))/(Math.PI/4)))}
 if(sectores.size!==8)throw Error('Sectores sin ejercitar');return {negativos:casos.length,apariciones:80,sectores:sectores.size}}"""
DIBUJAR="""()=>{const K=AS.scHero('e_whis',0),f=new Set(Object.values(K).flatMap(a=>a?.R?[...a.R,...a.L]:[])),G=__cl.ctx,viejo=G.drawImage,n={whis:0,piramide:0};
 G.drawImage=function(s,...d){if(s===__cl.D.bpyramid)n.piramide++;if(f.has(s))n.whis++;return viejo.call(this,s,...d)};try{framesN(55)}finally{G.drawImage=viejo}
 if(!n.whis||!n.piramide||AS.S.boss.spr.pk!==K||AS.S.isl.billsVegeta||AS.S.banner?.text!=='¡WHIS!')throw Error('No se dibuja Whis en el claro '+JSON.stringify(n));return n}"""
ULTIMO="""()=>{const A=AS,B=A.S.boss,P=A.P;P.iframe=1e5;P.need=1e7;B.hp=1;B.x=P.x+38;B.y=P.y;A.place(B,B.r);A.addMove('kiblast');
 for(let i=0;i<300&&A.state==='play';i++)A.tick(.1);if(A.state!=='levelup'||!A.S.won||!A.S.victoryAfterReward||A.S.mastery!==1||A.S.boss||A.S.bossKills!==1||document.querySelector('#end').hidden!==true||document.querySelector('#luTitle').textContent!=='¡FUSIÓN Y LEGADO DEL JEFE!')throw Error('El cofre no abre la elección de jefe antes de la victoria');
 if(!window.__cofre||__cofre.solido||Math.hypot(__cofre.x-__cofre.px,__cofre.y-__cofre.py)>.1)throw Error('Cofre final inaccesible');
 return {cofre:__cofre,opciones:document.querySelectorAll('#ups button').length}}"""
def sonda(src):
 # Observación del objeto REAL tras aplicar la colisión, antes de recogerlo en ese mismo tick; no cambia el recorrido.
 needle='function putPickup(o){solidPlace(o,4);'
 assert src.count(needle)==1
 return src.replace(needle,needle+"if(o.bossReward)window.__cofre={x:o.x,y:o.y,px:P.x,py:P.y,solido:solidHit(o.x,o.y,4)};")
def verificar_final(p,e,mapa,enemigo):
 # Dos guardados de otras campañas y otra clave de app nunca deben modificarse.
 p.evaluate("localStorage.setItem('test-ajeno','intacto');Object.assign(AS.loadSave().clear,{kaio:1,namek:2})")
 antes=p.evaluate('JSON.parse(JSON.stringify(AS.loadSave()))');u=p.evaluate(ULTIMO);assert u['opciones']>=2 and not e
 assert p.evaluate("m=>AS.loadSave().clear[m]===undefined && !AS.loadSave().st.wins",mapa)
 p.locator('#ups button').first.click()
 assert p.locator('#endTitle').inner_text()=='¡VICTORIA!' and p.evaluate("AS.state==='end'&&AS.S.won&&AS.S.bank.paid&&!AS.S.victoryAfterReward")
 guard=p.evaluate("JSON.parse(localStorage.getItem('animesurvivor-save'))")
 assert guard['clear']=={**antes['clear'],mapa:0} and guard['st']['wins']==1 and guard['st']['runs']==1 and guard['bes'][enemigo]==1 and guard['tickets']>antes['tickets'] and guard['zeni']>antes['zeni']
 assert p.evaluate("localStorage.getItem('test-ajeno')")== 'intacto'
 # Salir de la pantalla de victoria por la opción real de infinito: mismo mapa de origen y sin doble cobro.
 p.get_by_role('button',name='MODO INFINITO').click();p.evaluate("for(let i=0;i<120&&AS.S.isl;i++)AS.tick(.1)")
 assert p.evaluate("m=>AS.state==='play'&&AS.S.endless&&!AS.S.isl&&AS.S.map===m&&!AS.solid(AS.P.x,AS.P.y,5)",mapa)
 continuo=p.evaluate("JSON.parse(localStorage.getItem('animesurvivor-save'))")
 assert continuo=={**guard,'mprog':{**guard['mprog'],mapa:1}}
 p.reload();p.wait_for_function('!!window.AS');assert p.evaluate('AS.loadSave().clear')==guard['clear'] and not e
 return u
def main():
 with sync_playwright() as pw:
  b=pw.chromium.launch(headless=True,executable_path=os.getenv('BROWSER_BIN') or None,args=['--no-sandbox','--allow-file-access-from-files'])
  p,e=pagina(b,(760,390),BASE);old=p.evaluate(MATRIZ);assert not e;p.close()
  p,e=pagina(b,(760,390));new=p.evaluate(MATRIZ);assert len(old)==len(new)==120
  delta=[(a,v) for a,v in zip(old,new) if a!=v];quitar_cambio_mirador(delta);quitar_cambio_kid(delta);quitar_cambio_cell(delta);assert len(delta)==1,delta
  a,v=delta[0];assert a[:3]==['bills',5,'whisB'] and a[:6]==v[:6] and a[6:9]==['kaio','PLANETA DE KAIO','kaiohouse'] and v[6:9]==['bills','PLANETA DE BILLS',None]
  assert a[9:16]==v[9:16] and not a[16] and v[16] and a[17:20]==v[17:20]==[True,5,'¡WHIS!'] and a[-1]=='PLANETA DE KAIO · derrota al jefe y elige una mejora' and v[-1]=='PLANETA DE BILLS · derrota al jefe y elige una mejora'
  p.evaluate('window.entrar='+ENTRAR);print('120 cotejados con las excepciones posteriores comprobadas; ',p.evaluate(CONTROLES),flush=True);assert not e;p.close()
  for w,h in [(320,568),(760,390)]:
   p,e=pagina(b,(w,h),sonda=sonda);p.wait_for_function("AS.scHero('e_whis',0)?.ok",polling=20);p.evaluate(ENTRAR)
   dib=p.evaluate(DIBUJAR)
   u=verificar_final(p,e,'bills','whisB')
   print(w,h,dib,'cofre >',u['opciones'],'opciones > victoria > infinito; progreso verificado al recargar',flush=True);p.close()
  b.close()
if __name__=='__main__':main()
