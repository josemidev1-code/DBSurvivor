"""Escenario de Garlic Jr.: BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/garlic_mirador.py [prefijoPNG].
No simula una partida completa: avances del reloj y un último golpe preparado se prueban aparte.
"""
import json,os,subprocess,sys
from playwright.sync_api import sync_playwright
if __package__:
 from .majunior_torneo_arena import ROOT,pagina
 from .whis_claro import MATRIZ,quitar_cambio_kid,quitar_cambio_cell
else:
 from majunior_torneo_arena import ROOT,pagina
 from whis_claro import MATRIZ,quitar_cambio_kid,quitar_cambio_cell
BASE='7e17efad901d7daad07634849f3ca8e676590492';SCRIPT='02 - Código del juego/script.js'
MATRIZ=MATRIZ.replace('s.banner.text,s.banner.sub','!!I.miradorGarlic,s.banner.text,s.banner.sub')
ENTRAR="""()=>{AS.start('goku','lookout');const P=AS.P;P.x=8;P.y=16;AS.place(P,5);const ini=[P.x,P.y];AS.S.t=179.99;AS.S.spawnT=999;AS.tick(.08);return ini}"""
FIS="""()=>{const A=AS,casos=[['lookout','garlicB',1,true,'kame'],['infierno','garlicB',3,false,'namek'],['lookout','turles',1,false,'kame'],['lookout','garlicB',2,false,'budokai'],['paoz','garlicB',1,false,'kame'],['lookout','cell',4,false,'lookout']];
 for(const [m,id,k,end,map] of casos){A.start('goku',m);A.S.endless=end;A.S.bossIdx=k;A.spawnBoss(id,false);if(A.S.isl.miradorGarlic||A.S.isl.map!==map||id==='garlicB'&&A.S.banner.text!=='¡SUPER GARLIC JR.!')throw Error('Cambió otra aparición')}
 const sectores=new Set;for(let i=0;i<64;i++){entrar();const I=A.S.isl,B=A.S.boss;if(!I.miradorGarlic||A.solid(A.P.x,A.P.y,5)||A.solid(B.x,B.y,B.r)||Math.hypot(B.x-I.x,B.y-I.y)>166-B.r||Math.hypot(B.x-A.P.x,B.y-A.P.y)<B.r+5)throw Error('Aparición solapada');sectores.add(Math.floor(((Math.atan2(B.y-A.P.y,B.x-A.P.x)+2*Math.PI)%(2*Math.PI))/(Math.PI/4)))}if(sectores.size!==8)throw Error('Sectores sin aparición');
 const ini=entrar(),I=A.S.isl,B=A.S.boss,P=A.P;P.iframe=1e5;P.need=1e7;const q=A.obstacle(I.x/16,I.y/16-6);
 if(!q||q.rx!==29||q.ry!==7)throw Error('Palacio sin zócalo');
 for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){const o={x:q.x+(q.rx+13)*dx,y:q.y+(q.ry+13)*dy};
  if(A.solid(o.x,o.y,5)||!A.move(o,-dx*24,-dy*24,5)||A.solid(o.x,o.y,5)||A.move(o,dx*16,dy*16,5))throw Error('Base infranqueable o hueca')}
 const techo={x:q.x-12,y:q.y-24};if(A.move(techo,24,0,5)||techo.x!==q.x+12)throw Error('Tejado bloqueante');
 // Tres vías rectas y dos variantes de la norte que bordean los lados de la columna central.
 let pasos=0;for(const ruta of [[[0,130]],[[125,40]],[[-125,40]],[[-52,10],[-52,-105],[0,-132]],[[52,10],[52,-105],[0,-132]]]){
  const o={x:I.x,y:I.y+40};let rr=[[0,40],...ruta];for(const [x,y] of [...ruta,...rr.slice(0,-1).reverse()]){
   const X=I.x+x,Y=I.y+y,n=Math.ceil(Math.hypot(X-o.x,Y-o.y)/2),dx=(X-o.x)/n,dy=(Y-o.y)/n;
   for(let j=0;j<n;j++){A.move(o,dx,dy,5);if(A.solid(o.x,o.y,5)||Math.hypot(o.x-I.x,o.y-I.y)>166)throw Error('Ruta se sale');pasos++}
   if(Math.hypot(o.x-X,o.y-Y)>.1)throw Error('Paso bloqueado: '+x+','+y+' en '+[o.x-I.x,o.y-I.y])}}
 const moneda=A.putPickup({k:'zeni',x:q.x,y:q.y});if(A.solid(moneda.x,moneda.y,4))throw Error('Botín en piedra');
 B.hp=1;B.x=P.x+38;B.y=P.y;A.place(B,B.r);A.addMove('kiblast');for(let i=0;i<220&&A.S.boss;i++)A.tick(.1);
 const cofre=A.pickups().find(v=>v.bossReward);if(A.S.boss||A.S.bossKills!==1||!cofre&&!A.S.mastery)throw Error('Cofre ausente');
 for(let i=0;i<120&&A.S.isl;i++)if(A.state==='play')A.tick(.1);else A.pick(0);
 if(A.S.isl||A.S.map!=='lookout'||Math.hypot(P.x-ini[0],P.y-ini[1])>1||A.solid(P.x,P.y,5))throw Error('Retorno bloqueado');const pos=[P.x,P.y];
 function recoge(v){for(let j=0;j<220&&!v.got;j++){if(A.state!=='play'){A.pick(0);continue}const dx=v.x-P.x,dy=v.y-P.y,d=Math.max(.1,Math.hypot(dx,dy));A.move(P,dx*2/d,dy*2/d,5);A.tick(.05)}if(!v.got)throw Error('No se puede recoger el premio')}
 const z=A.S.zeni;recoge(moneda);if(A.S.zeni!==z+10)throw Error('Moneda no cobrada');if(cofre)recoge(cofre);
 return {negativos:casos.length,apariciones:64,sectores:sectores.size,caras:4,techoTransitable:true,rutas:5,pasos,cofre:true,moneda:10,origen:ini,regreso:pos}}"""
def instrumenta(src):
 q='window.AS={auditKits';assert src.count(q)==1
 return "(()=>{let n=321;Math.random=()=>{n=(Math.imul(n,1664525)+1013904223)>>>0;return n/4294967296}})();"+src.replace(q,'window.kz={ctx,DECOR};'+q)
PINTA="""()=>{const A=AS,K=A.scHero('e_garlic',0),f=new Set(Object.values(K).flatMap(a=>a?.R?[...a.R,...a.L]:[])),g=kz.ctx,im=g.drawImage,te=g.fillText,n={garlic:0,palacio:0,casa:0,titulo:null};
 g.drawImage=function(s,...d){if(s===kz.DECOR.kamipalace)n.palacio++;if(s===kz.DECOR.kamehouse)n.casa++;if(f.has(s))n.garlic++;return im.call(this,s,...d)};
 g.fillText=function(s,x,y,...d){if(this.fillStyle==='#fecaca'&&s.includes('GARLIC'))n.titulo=s;return te.call(this,s,x,y,...d)};
 try{frame(65)}finally{g.drawImage=im;g.fillText=te}
 if(A.S.boss.spr.pk!==K||A.S.boss.type!=='garlicB'||A.ET.garlicB.n!=='SUPER GARLIC JR.')throw Error('Identidad o ficha global alterada');return n}"""
def main():
 old=subprocess.check_output(['git','-C',str(ROOT),'show',BASE+':'+SCRIPT]).decode();new=(ROOT/SCRIPT).read_text()
 with sync_playwright() as pw:
  b=pw.chromium.launch(headless=True,executable_path=os.getenv('BROWSER_BIN') or None,args=['--no-sandbox','--allow-file-access-from-files'])
  for tag,src in [('antes',old),('ahora',new)]:
   p,e,cartas=pagina(b,(760,390),2,instrumenta(src),'lookout','e_garlic');rows=p.evaluate(MATRIZ);p.evaluate('window.entrar='+ENTRAR);p.evaluate('entrar()');d=p.evaluate(PINTA)
   if tag=='antes':
    base=rows;menu=cartas;assert d['titulo']=='★ SUPER GARLIC JR. ★' and d['casa'] and not d['palacio'] and d['garlic'],d
   else:
    cambios=[(a,v) for a,v in zip(base,rows) if a!=v];quitar_cambio_kid(cambios);quitar_cambio_cell(cambios);assert len(base)==len(rows)==120 and len(cambios)==1,cambios
    a,v=cambios[0];assert a[:3]==['lookout',1,'garlicB'] and a[:6]==v[:6] and a[6:9]==['kame','KAME HOUSE','kamehouse'] and v[6:9]==['lookout','PALACIO DE KAMI','kamipalace'] and a[9:-3]==v[9:-3] and a[-3:]==[False,'¡SUPER GARLIC JR.!','KAME HOUSE · derrota al jefe y elige una mejora'] and v[-3:]==[True,'¡GARLIC JR.!','PALACIO DE KAMI · derrota al jefe y elige una mejora']
    assert [k for k in menu if menu[k]!=cartas[k]]==['lookout'] and menu['lookout'].startswith('SUPER GARLIC JR. · ') and cartas['lookout']==menu['lookout'].removeprefix('SUPER ')
    print('120 cotejados; excepciones posteriores de Kid Buu y Cell comprobadas;',p.evaluate(FIS),flush=True)
   print(tag,d,flush=True);assert not e;p.close()
  for w,h in [(320,568),(760,390)]:
   for dp in [1,2]:
    p,e,_=pagina(b,(w,h),dp,instrumenta(new),'lookout','e_garlic');p.evaluate(ENTRAR);d=p.evaluate(PINTA)
    assert d['titulo']=='★ GARLIC JR. ★' and d['garlic'] and d['palacio'] and not d['casa'] and not e,(w,dp,d,e)
    # Avanzar con el joystick hacia la fachada tras el cartel, no recolocar a los actores para la toma.
    c=p.context.new_cdp_session(p);cx=int(w*.19);cy=int(h*.58);pos=p.evaluate('[AS.P.x,AS.P.y]')
    c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'id':1,'x':cx,'y':cy}]})
    c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'id':1,'x':cx-7,'y':cy-48}]})
    p.evaluate('frame(69)');c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});p.evaluate('frame(110);for(let n=0;n<8&&AS.S.banner?.boss;n++)frame(1)')
    assert p.evaluate('AS.P.y')<pos[1]-24 and p.evaluate('AS.state==="play"&&!AS.S.banner?.boss'),(w,dp,pos,p.evaluate('[AS.P.x,AS.P.y,AS.state,AS.S.banner?.t,AS.P.hp,AS.S.t]'))
    if len(sys.argv)>1 and dp==2:
     p.screenshot(path=sys.argv[1]+'-'+str(w)+'.png',scale='css')
    print(w,h,dp,d,flush=True);p.close()
  b.close()
if __name__=='__main__':main()
