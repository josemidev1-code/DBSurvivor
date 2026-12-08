"""Compara el haz con su padre Git en un navegador desechable file://. Sin guardar cuentas."""
from pathlib import Path
import base64,os,subprocess
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[2]; path='02 - Código del juego/script.js'; parent='d69a78a50ae897e81f57b0c91cb099f84675db1c'
hook="""window.probe={begin(d,r,form,mode){AS.start('vegeta','kame');P.form=P.startForm=form;P.sigT=99;P.sigU=6;P.sigs=['bigbang'];P.sel=0;P.iframe=0;S.spawnT=100;this.dist=r;this.d=d;this.pack=ANIM_SET.h.vegeta[form].pack;this.mode=mode;},shot(){let d=this.d,r=this.dist;enemies.length=0;beams.length=0;P.cast=null;P.pend=null;P.atkT=0;P.sigT=0;P.sigTimers={};ACC_CFG.soloTecnica=true;let pos=[[d*r,-7],[d*(r+4),15],[-d*(this.mode==='portada'?80:8),-7]];this.pts=[];for(let i=0;i<3;i++){AS.spawnAt('soldier',...pos[i]);let t=enemies.at(-1);t.hp=t.maxhp=1e7;t.spd=t.atk=0;this.pts.push(t)}this.pts[1].dead=this.pts[2].dead=true;sigUpdate(1/60,stats());this.pts[1].dead=this.pts[2].dead=false;P.sigT=99;},tick(i){let d=this.d,r=this.dist;if(this.mode==='plano'){const xs=i===-1?null:[14,2,-2];if(xs)this.pts.forEach((v,j)=>{v.x=P.x+d*xs[j];v.y=P.y-7})}if(i===2&&this.mode==='esquiva')this.pts[0].y=P.y+95;for(const e of this.pts){e.kx=e.ky=0;e.spd=0}return {hp:this.pts.map(e=>e.hp),pend:P.pend?.t??null,proj:projs.filter(p=>p.k==='big').map(q=>[q.x-P.x,q.y-P.y]),xy:[P.x,P.y]}},natural(){AS.start('vegeta','kame');P.form=P.startForm=1;P.sigU=6;let i=sigOpen().indexOf('bigbang');if(i<0)throw Error('bigbang no equipable');sigSelect(i);ACC_CFG.soloTecnica=true},card(){const b=document.querySelector('#ups button');if(state==='levelup'&&b)b.click()},snap(){return [S.t,S.kills,P.lvl,P.hp,state]}};"""
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('BROWSER_BIN') or None,args=['--no-sandbox','--disable-dev-shm-usage']);results={}
 for candidate in (False,True):
  for width in (320,760):
   c=b.new_context(viewport={'width':width,'height':568 if width==320 else 390});p=c.new_page();cdp=c.new_cdp_session(p)
   s=(root/path).read_text() if candidate else subprocess.check_output(['git','show',parent+':'+path],cwd=root).decode()
   s=s.replace('window.AS={',hook+'\nwindow.AS={');body=base64.b64encode(s.encode()).decode()
   cdp.on('Fetch.requestPaused',lambda event:cdp.send('Fetch.fulfillRequest',{'requestId':event['requestId'],'responseCode':200,'responseHeaders':[{'name':'Content-Type','value':'text/javascript'}],'body':body}));cdp.send('Fetch.enable',{'patterns':[{'urlPattern':'*/script.js?*'}]})
   p.add_init_script("""let k=83;window.seed=()=>{k=83;Math.random=()=>((k=(Math.imul(k,1664525)+1013904223)>>>0)/4294967296)};seed();let time=1000;Object.defineProperty(performance,'now',{value:()=>time});window.q=[];requestAnimationFrame=f=>q.push(f);window.tick=()=>{time+=1000/30;q.splice(0).forEach(f=>f(time))}""");p.goto((root/'index.html').as_uri());p.wait_for_function('!!window.probe');errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
   for safe in (False,True):
    p.emulate_media(reduced_motion='reduce' if safe else 'no-preference')
    for form in (0,1):
     for face in (-1,1):
      p.evaluate("([f,d])=>{seed();probe.begin(d,14,f,'plano')}",[form,face]);p.wait_for_function("!!AS.scHero('vegeta',AS.P.form)?.Cast",polling=80)
      r=p.evaluate("""()=>{Math.random=()=>.61;probe.shot();let frames=[];for(let i=0;i<80;i++){probe.tick(i);tick();frames.push(probe.tick(-1).hp)}return [probe.pack,frames]}""");pack,hp=r;key=(width,safe,form,face);assert ("/237_" in pack)==(form==1);assert hp[-1][0]<1e7,(key,hp[-1])
      if not candidate:results[key]=hp
      elif form==0:assert hp==results[key],key
      else:assert hp[-1][1]<1e7 and hp[-1][2]==1e7,(key,hp[-1])
   if width==760:
    p.evaluate("""()=>{seed();probe.natural();window.results=[]}""");p.wait_for_function("!!AS.scHero('vegeta',1)",polling=50)
    for n in range(24):
     r=p.evaluate("""n=>{const keys=['KeyD','KeyS','KeyA','KeyW'];dispatchEvent(new KeyboardEvent('keyup',{code:keys[(n+3)%4],bubbles:true}));dispatchEvent(new KeyboardEvent('keydown',{code:keys[n%4],bubbles:true}));for(let i=0;i<90;i++){tick();probe.card()}return probe.snap()}""",n)
     if r[4]=='end':break
    print('Director natural desde forma/ranuras preparadas, sin spawns o daño asistido:',candidate,r,flush=True)
   assert not errors,errors;c.close()
 print('Cast #237: impacto delante, sin daño detrás en ambas direcciones; forma base idéntica, 320/760 normal/reducido.');b.close()
