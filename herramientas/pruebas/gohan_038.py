"""Compara el haz con su padre Git en un navegador desechable file://. Sin guardar cuentas."""
from pathlib import Path
import base64,os,subprocess
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[2]; path='02 - Código del juego/script.js'; parent='f208b9da376b76787775808ba5cf856efe54ca43'
hook="""window.probe={start(form,id){beams.length=0;AS.start('gohan','kame');P.form=P.startForm=form;P.sigU=6;this.idx=sigOpen().indexOf(id);if(this.idx<0)throw Error(id);sigSelect(this.idx);ACC_CFG.soloTecnica=true},fire(d){enemies.length=0;AS.spawnAt('soldier',60*d,-7);let e=enemies.at(-1);e.hp=e.maxhp=1e5;e.spd=0;P.sigT=0;P.sigTimers={};sigUpdate(.017,stats());this.e=e;AS.spawnAt('soldier',210*d,-7);this.f=enemies.at(-1);this.f.spd=0;this.f.hp=this.f.maxhp=1e5},row(){let b=beams.find(b=>b.hero);return b&&[b.t,b.len,b.wid,!!b.empuje038,!!b.suave038,this.e.hp,this.f.hp]},kit(){return [P.sigs,ANIM_SET.h.gohan[P.form].pack]},snap(){return [S.t,S.kills,P.lvl,P.hp,state,S.bossIdx]},card(){let b=document.querySelector('#ups button');if(state==='levelup'&&b)b.click()}};"""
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
    for form,id in [(2,'fskame'),(1,'fskame'),(2,'kame')]:
     p.evaluate('([f,id])=>{seed();probe.start(f,id)}',[form,id]);p.wait_for_function("AS.scHero('gohan',AS.P.form)!==null",polling=50)
     r=p.evaluate("""()=>{Math.random=()=>.61;probe.fire(1);const rows=[];for(let i=0;i<80;i++){tick();const a=probe.row();if(a&&a[0]>=0)rows.push(a)}return rows}""");assert r,(width,form,id);key=(width,safe,form,id);mod=candidate and form==2 and id=='fskame'
     assert all(x[3]==mod and x[4]==(mod and safe) for x in r);assert r[-1][5]<1e5 and r[-1][6]<1e5
     if mod:assert r[-1][1]>r[0][1]*2
     if not candidate:results[key]=r
     elif not mod:assert r==results[key],(key,r[0],results[key][0],r[-1],results[key][-1])
   if width==760:
    p.evaluate("""()=>{seed();probe.start(2,'fskame');window.results=[]}""");p.wait_for_function("!!AS.scHero('gohan',2)",polling=50)
    for n in range(62):
     r=p.evaluate("""n=>{const keys=['KeyD','KeyS','KeyA','KeyW'];dispatchEvent(new KeyboardEvent('keyup',{code:keys[(n+3)%4],bubbles:true}));dispatchEvent(new KeyboardEvent('keydown',{code:keys[n%4],bubbles:true}));for(let i=0;i<90;i++){tick();probe.card()}return probe.snap()}""",n)
     if r[4]=='end':break
    print('Director natural desde forma/ranuras preparadas, sin spawns o daño asistido:',candidate,r,flush=True)
   assert not errors,errors;c.close()
 print('Controles por forma y técnica idénticos, 320/760 normal/reducido.');b.close()
