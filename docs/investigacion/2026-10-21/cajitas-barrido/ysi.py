import asyncio, functools, json, os, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
APPDIR,TAG=sys.argv[1],sys.argv[2]
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fotos',TAG);os.makedirs(OUT,exist_ok=True)
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=APPDIR));threading.Thread(target=srv.serve_forever,daemon=True).start()
B=f'http://127.0.0.1:{srv.server_address[1]}'
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path=os.environ['CHROME'])
    for th in ('light','dark'):
      ctx=await br.new_context(viewport={'width':440,'height':956},locale='es-CR',service_workers='block',timezone_id='America/Costa_Rica',reduced_motion='reduce',color_scheme=th)
      pg=await ctx.new_page();await pg.clock.install(time='2026-10-21T10:00:00-06:00')
      await pg.goto(B+'/manifest.webmanifest');await pg.evaluate("(k)=>{localStorage.clear();localStorage.setItem(k,JSON.stringify({lang:'es',onboarded:true,planDone:true,debts:[],payments:[],salary:900000,essentials:400000,payday:30,budget:0,hours:173,fund:{balance:0,monthly:0},yearly:[],cur:'₡',toured:true,nameAsked:true}))}",'homecoming.v7.proto')
      await pg.goto(B+'/index.html');await pg.wait_for_timeout(500)
      await pg.evaluate(f"()=>{{loadDemo('base');S.theme='{th}';S.toured=true;S.tips={{today:true,debts:true,money:true,savings:true,progress:true}};S.nudge={{inst:'2026-10-20',bk:'2026-10-20'}};S.bkAt='2026-10-20';save(true)}}")
      await pg.goto(B+'/index.html');await pg.wait_for_timeout(600)
      await pg.click('.tabs [data-tab=savings]');await pg.wait_for_timeout(400)
      await pg.evaluate("()=>shWhatIf('extra')");await pg.wait_for_timeout(600)
      await pg.fill('#wAmt','700,000');await pg.wait_for_timeout(600)
      await pg.evaluate("()=>{const s=document.getElementById('sheet');s.scrollTop=s.scrollHeight;const t=document.getElementById('toast');if(t)t.style.visibility='hidden'}");await pg.wait_for_timeout(300)
      await pg.screenshot(path=os.path.join(OUT,f'base__h_ysi_extra_paga1_{th}.png'))
      print(th,await pg.evaluate("()=>document.getElementById('wRes').innerText.replace(/\\s+/g,' ')"))
      await ctx.close()
    await br.close()
asyncio.run(main())
