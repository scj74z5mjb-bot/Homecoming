# Área 4b: sin red de verdad (el servidor se apaga; set_offline de Playwright no corta lo que pide el service worker)
import asyncio,json,os,subprocess,time
from playwright.async_api import async_playwright
from h import W,CHROME
from pwa import VER,SWINFO,wait_ctrl,serve
PORT=8790; BASE=f'http://localhost:{PORT}/'
def start(): 
  pr=subprocess.Popen(['python3',os.path.join(W,'srv.py'),str(PORT)]); time.sleep(0.8); return pr
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    for label,first,second in (('solo_787','app787',None),('786_luego_787','app786','app787')):
      serve(first); pr=start()
      ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR',timezone_id='America/Costa_Rica')
      pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append('PAGEERROR '+str(e))); pg.on('console',lambda m:errs.append('CONSOLE '+m.text) if m.type=='error' else None)
      await pg.goto(BASE); await pg.wait_for_timeout(1500); await wait_ctrl(pg); await pg.wait_for_timeout(1500)
      await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbData.hw=48;onbStep=6;render()"); await pg.wait_for_timeout(300)
      await pg.click('[data-action=onb-finish]'); await pg.wait_for_timeout(900)
      if await pg.locator('#tourSkip:visible').count(): await pg.click('#tourSkip'); await pg.wait_for_timeout(400)
      if second:
        serve(second)
        for i in range(2): await pg.reload(); await pg.wait_for_timeout(3000)
      before=await pg.evaluate(SWINFO); ver0=await pg.evaluate(VER)
      pr.terminate(); pr.wait(); await asyncio.sleep(0.5)
      off={}
      for path in ('','index.html','?utm=x','guia.html','encuesta.html','no-existe'):
        t0=time.time()
        try:
          await pg.goto(BASE+path,timeout=20000); await pg.wait_for_timeout(1000)
          off[path or '/']={'s':round(time.time()-t0,1),'title':await pg.title(),'app':await pg.evaluate("typeof S!=='undefined'&&!!S.onboarded"),'ver':await pg.evaluate(VER)}
        except Exception as e: off[path or '/']='ERR '+str(e)[:160]
      try:
        await pg.goto(BASE); await pg.wait_for_timeout(1000)
        off['assets']=await pg.evaluate("Promise.all(['manifest.webmanifest','icons/icon-192-v2.png','icons/icon-180-v2.png','icons/icon-512-v2.png','stk/stk-01.webp'].map(u=>fetch(u).then(r=>u+':'+r.status).catch(e=>u+':ERR')))")
        off['tabs_ok']=await pg.evaluate("(async()=>{for(const t of ['debts','savings','progress','today']){document.querySelector('.tabs [data-tab='+t+']').click();await new Promise(r=>setTimeout(r,400));}return document.getElementById('view').innerText.length>50})()")
      except Exception as e: off['assets']='ERR '+str(e)[:160]
      R[label]={'before_kill':{'caches':before['caches'],'entries':before['entries'],'ver':ver0},'offline':off,'errs':errs[:8]}
      await ctx.close()
    await b.close()
  print(json.dumps(R,indent=1,ensure_ascii=False))
if __name__=='__main__': asyncio.run(main())
