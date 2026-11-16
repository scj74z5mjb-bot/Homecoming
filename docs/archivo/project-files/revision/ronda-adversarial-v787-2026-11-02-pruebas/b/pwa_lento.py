# Área 4c: actualización con red lenta (index.html tarda 5 s, como 4G con 5–8 MB): ¿cuántas aperturas hasta la v7.87? ¿queda una caché vieja?
import asyncio,json,os,subprocess,time
from playwright.async_api import async_playwright
from h import W,CHROME
from pwa import VER,SWINFO,wait_ctrl,serve
PORT=8791; BASE=f'http://localhost:{PORT}/'
def delay(x): open(os.path.join(W,'srv_delay'),'w').write(str(x))
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    for DL in (5,9):
      delay(0); serve('app786'); pr=subprocess.Popen(['python3',os.path.join(W,'srv.py'),str(PORT)]); time.sleep(0.8)
      ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR',timezone_id='America/Costa_Rica')
      pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append('PAGEERROR '+str(e)))
      await pg.goto(BASE); await pg.wait_for_timeout(1500); await wait_ctrl(pg); await pg.wait_for_timeout(1500)
      await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbData.hw=48;onbStep=6;render()"); await pg.wait_for_timeout(300)
      await pg.click('[data-action=onb-finish]'); await pg.wait_for_timeout(900)
      if await pg.locator('#tourSkip:visible').count(): await pg.click('#tourSkip'); await pg.wait_for_timeout(400)
      ls0=await pg.evaluate("localStorage.getItem(KEY)")
      serve('app787'); delay(DL)
      steps=[]
      t0=time.time()
      await pg.reload(timeout=60000)
      for i in range(10):
        await pg.wait_for_timeout(2000)
        try:
          v=await pg.evaluate(VER); info=await pg.evaluate(SWINFO)
          steps.append({'t':round(time.time()-t0,1),'page':v,'caches':info['caches'],'idx':{k:v2['v787'] for k,v2 in info.items() if k.startswith('idx_')},'waiting':info['waiting'],'installing':info['installing']})
        except Exception as e: steps.append({'t':round(time.time()-t0,1),'err':str(e)[:80]})
      # una segunda apertura más tarde
      await pg.reload(timeout=60000); await pg.wait_for_timeout(DL*1000+3000)
      info=await pg.evaluate(SWINFO)
      R[f'retraso_{DL}s']={'steps':steps,'second_open':{'page':await pg.evaluate(VER),'caches':info['caches'],'idx':{k:v2 for k,v2 in info.items() if k.startswith('idx_')}},'ls_same':ls0==await pg.evaluate("localStorage.getItem(KEY)"),'errs':errs[:4]}
      await ctx.close(); pr.terminate(); pr.wait()
    delay(0)
    await b.close()
  print(json.dumps(R,indent=1,ensure_ascii=False))
asyncio.run(main())
