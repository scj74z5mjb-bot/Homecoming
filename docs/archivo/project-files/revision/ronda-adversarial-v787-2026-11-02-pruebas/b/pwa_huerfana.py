# Área 4d: con red lenta (9 s) la caché vieja homecoming-v7.86 queda viva junto a la nueva; se mira cada segundo si se borra y vuelve a aparecer
import asyncio,json,os,subprocess,time
from playwright.async_api import async_playwright
from h import W,CHROME
from pwa import VER,SWINFO,wait_ctrl,serve
PORT=8792; BASE=f'http://localhost:{PORT}/'
def delay(x): open(os.path.join(W,'srv_delay'),'w').write(str(x))
async def main():
  R={'timeline':[]}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    delay(0); serve('app786'); pr=subprocess.Popen(['python3',os.path.join(W,'srv.py'),str(PORT)],stderr=subprocess.DEVNULL); time.sleep(0.8)
    ctx=await b.new_context(viewport={'width':390,'height':844})
    pg=await ctx.new_page()
    await pg.goto(BASE); await pg.wait_for_timeout(1500); await wait_ctrl(pg); await pg.wait_for_timeout(1500)
    serve('app787'); delay(9)
    t0=time.time()
    async def poll(tag,n):
      for i in range(n):
        try:
          ks=await pg.evaluate("(async()=>{const r=await navigator.serviceWorker.getRegistration();const sc=s=>s?s.state:null;return {k:await caches.keys(),active:sc(r&&r.active),inst:sc(r&&r.installing),wait:sc(r&&r.waiting),ctrl:!!navigator.serviceWorker.controller}})()")
          R['timeline'].append([tag,round(time.time()-t0,1),ks])
        except Exception as e: R['timeline'].append([tag,round(time.time()-t0,1),'nav'])
        await asyncio.sleep(1)
    await pg.reload(timeout=60000); await poll('apertura1',int(os.environ.get('P1','18')))
    await pg.reload(timeout=60000); await poll('apertura2',14)
    await pg.reload(timeout=60000); await poll('apertura3',14)
    delay(0); await pg.reload(); await poll('rapida',4)
    # ¿qué copia sale con caches.match global?
    R['match_global']=await pg.evaluate("(async()=>{const ks=await caches.keys();const o={};for(const k of ks){const h=await (await caches.open(k)).match('./index.html');o[k]=h?h.headers.get('date')+' '+h.headers.get('etag'):null;}const g=await caches.match('./index.html');o.global=g?g.headers.get('date')+' '+g.headers.get('etag'):null;return o;})()")
    pr.terminate(); pr.wait(); await ctx.close(); await b.close()
  print(json.dumps(R,indent=0,ensure_ascii=False))
asyncio.run(main())
