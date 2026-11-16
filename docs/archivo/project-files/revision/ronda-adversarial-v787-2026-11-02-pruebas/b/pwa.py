# Área 4: caché del service worker, sin red, y actualización v7.86 → v7.87 (servidor local que imita Netlify)
import asyncio,json,os
from playwright.async_api import async_playwright
from h import W,CHROME
BASE='http://localhost:8787/'
def serve(d): open(os.path.join(W,'srv_current'),'w').write(os.path.join(W,d))
VER="(()=>{const t=[...document.scripts].map(s=>s.text).join('');return t.includes('v7.87 · 6ad')?'7.87':(t.length?'7.86-o-anterior':'?')})()"
SWINFO="""(async()=>{const r=await navigator.serviceWorker.getRegistration();const ks=await caches.keys();const out={ctrl:!!navigator.serviceWorker.controller,ctrlUrl:navigator.serviceWorker.controller&&navigator.serviceWorker.controller.scriptURL,active:r&&r.active&&r.active.state,waiting:!!(r&&r.waiting),installing:!!(r&&r.installing),caches:ks,entries:{}};
 for(const k of ks){const c=await caches.open(k);const req=await c.keys();out.entries[k]=req.map(x=>new URL(x.url).pathname);const h=await c.match('./index.html');if(h){const t=await h.text();out['idx_'+k]={len:t.length,v787:t.includes('v7.87 · 6ad')};}}
 const sw=await fetch('./sw.js',{cache:'no-store'}).then(r=>r.text()).catch(()=>'');out.swServed=(sw.match(/homecoming-v[\\d.]+/)||[''])[0];return out;})()"""
async def wait_ctrl(pg,ms=8000):
  try: await pg.wait_for_function("!!navigator.serviceWorker.controller",timeout=ms); return True
  except Exception: return False
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    # A · primera visita v7.87 y sin red
    serve('app787')
    ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR',timezone_id='America/Costa_Rica')
    pg=await ctx.new_page(); errs=[]; ext=[]
    pg.on('pageerror',lambda e:errs.append('PAGEERROR '+str(e))); pg.on('console',lambda m:errs.append('CONSOLE '+m.text) if m.type=='error' else None)
    ctx.on('request',lambda r: ext.append(r.url) if not r.url.startswith(BASE) and not r.url.startswith('data:') and not r.url.startswith('blob:') else None)
    await pg.goto(BASE); await pg.wait_for_timeout(1500)
    c=await wait_ctrl(pg)
    await pg.evaluate("navigator.serviceWorker.ready"); await pg.wait_for_timeout(1500)
    first=await pg.evaluate(SWINFO)
    # datos
    await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbData.hw=48;onbStep=6;render()"); await pg.wait_for_timeout(300)
    await pg.click('[data-action=onb-finish]'); await pg.wait_for_timeout(900)
    await ctx.set_offline(True)
    off={}
    for path in ('','index.html','?utm=x','guia.html','encuesta.html','no-existe'):
      try:
        await pg.goto(BASE+path,timeout=15000); await pg.wait_for_timeout(1200)
        off[path or '/']={'title':await pg.title(),'app':await pg.evaluate("typeof S!=='undefined'&&!!S.onboarded"),'ver':await pg.evaluate(VER)}
      except Exception as e: off[path or '/']='ERR '+str(e)[:120]
    await pg.goto(BASE); await pg.wait_for_timeout(1200)
    # iconos y manifiesto sin red
    off['assets']=await pg.evaluate("Promise.all(['manifest.webmanifest','icons/icon-192-v2.png','icons/icon-180-v2.png','stk/stk-01.webp'].map(u=>fetch(u).then(r=>u+':'+r.status).catch(e=>u+':ERR')))")
    await ctx.set_offline(False)
    R['A_primera_visita']={'controlled':c,'sw':first,'offline':off,'errs':errs[:6],'externos':ext[:5]}
    await ctx.close()
    # B · actualización v7.86 → v7.87
    serve('app786')
    ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR',timezone_id='America/Costa_Rica')
    pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append('PAGEERROR '+str(e))); pg.on('console',lambda m:errs.append('CONSOLE '+m.text) if m.type=='error' else None)
    await pg.goto(BASE); await pg.wait_for_timeout(1500); await wait_ctrl(pg); await pg.wait_for_timeout(1500)
    old=await pg.evaluate(SWINFO); oldver=await pg.evaluate(VER)
    await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbData.hw=48;onbStep=6;render()"); await pg.wait_for_timeout(300)
    await pg.click('[data-action=onb-finish]'); await pg.wait_for_timeout(900)
    if await pg.locator('#tourSkip:visible').count(): await pg.click('#tourSkip'); await pg.wait_for_timeout(400)
    await pg.evaluate("(()=>{const D=demoData('cards');S.debts=D.debts;S.payments=D.payments;S.budget=D.budget;save();render();})()"); await pg.wait_for_timeout(300)
    ls0=await pg.evaluate("localStorage.getItem(KEY)")
    serve('app787')
    steps=[]
    for i in range(5):
      await pg.reload(); await pg.wait_for_timeout(3500)
      info=await pg.evaluate(SWINFO); v=await pg.evaluate(VER)
      steps.append({'reload':i+1,'page':v,'ctrl':info['ctrlUrl'] and info['ctrlUrl'][-6:],'caches':info['caches'],'idx':{k:v2 for k,v2 in info.items() if k.startswith('idx_')},'waiting':info['waiting'],'url':pg.url})
    ls1=await pg.evaluate("localStorage.getItem(KEY)")
    R['B_actualizacion']={'old_sw':old['caches'],'old_page':oldver,'steps':steps,'localStorage_same':ls0==ls1,'errs':errs[:6]}
    # C · visibilitychange (volver a la app) sin recargar: ¿se recarga sola?
    await ctx.close()
    serve('app786')
    ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR',timezone_id='America/Costa_Rica')
    pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append('PAGEERROR '+str(e)))
    await pg.goto(BASE); await pg.wait_for_timeout(1500); await wait_ctrl(pg); await pg.wait_for_timeout(1500)
    await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbData.hw=48;onbStep=6;render()"); await pg.wait_for_timeout(300)
    await pg.click('[data-action=onb-finish]'); await pg.wait_for_timeout(900)
    if await pg.locator('#tourSkip:visible').count(): await pg.click('#tourSkip'); await pg.wait_for_timeout(400)
    await pg.evaluate("window.__marca=1")
    serve('app787')
    await pg.evaluate("navigator.serviceWorker.getRegistration().then(r=>r&&r.update())"); await pg.wait_for_timeout(5000)
    c1={'reloaded_alone':await pg.evaluate("typeof window.__marca==='undefined'"),'page':await pg.evaluate(VER),'sw':(await pg.evaluate(SWINFO))['caches']}
    R['C_volver_sin_recargar']={'res':c1,'errs':errs[:4]}
    # D · sin red justo después de actualizar: la v7.87 sale de la caché
    await ctx.set_offline(True); await pg.reload(); await pg.wait_for_timeout(2000)
    R['D_offline_tras_actualizar']={'page':await pg.evaluate(VER),'app':await pg.evaluate("typeof S!=='undefined'&&!!S.onboarded")}
    await ctx.close(); await b.close()
  print(json.dumps(R,indent=1,ensure_ascii=False))
if __name__=="__main__": asyncio.run(main())
