import asyncio, functools, json, os, re, socket, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
APPDIR=sys.argv[1]; CHROME=os.environ['CHROME']
KEY=re.search(r"const KEY='([^']+)'", open(os.path.join(APPDIR,'index.html'),encoding='utf8').read()).group(1)
s=socket.socket(); s.bind(('127.0.0.1',0)); port=s.getsockname()[1]; s.close()
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=ThreadingHTTPServer(('127.0.0.1',port),functools.partial(H,directory=APPDIR)); threading.Thread(target=srv.serve_forever,daemon=True).start()
def d(i,n,b,m,du): return {'id':i,'onb':False,'name':n,'type':'cuotas','balance':b,'apr':0,'min':m,'due':du,'ins':0}
est={'lang':'es','theme':'light','cur':'₡','onboarded':True,'name':'','nameAsked':True,'salary':900000,'hours':173,'essentials':400000,'payday':30,'budget':70000,'method':'snowball','planDone':True,
 'debts':[d('ropa','Ropa',60000,20000,5),d('tele','Tele',100000,50000,20)],'fund':{'balance':0,'monthly':0},'yearly':[],'aguinaldo':0,'payments':[],'toured':True,'tips':{'today':True,'debts':True,'money':True,'progress':True}}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR',timezone_id='America/Costa_Rica',service_workers='block',reduced_motion='reduce')
        pg=await ctx.new_page(); await pg.clock.install(time='2026-10-03T10:00:00-06:00')
        await pg.goto(f'http://127.0.0.1:{port}/manifest.webmanifest'); await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[KEY,json.dumps(est)])
        await pg.goto(f'http://127.0.0.1:{port}/index.html'); await pg.wait_for_function("()=>typeof S!=='undefined'&&!!S&&typeof render==='function'",timeout=40000); await pg.wait_for_timeout(900)
        await pg.click('[data-action=extra]'); await pg.wait_for_timeout(700)
        print('hint:', re.sub(r'\s+',' ',await pg.inner_text('#sheet p.hint:last-of-type'))[:200] if False else [re.sub(r'\s+',' ',x) for x in await pg.eval_on_selector_all('#sheet p.hint', 'els=>els.map(e=>e.innerText)')])
        print('seleccionada:', await pg.eval_on_selector('#xDebt','e=>e.options[e.selectedIndex].text'))
        print('targetDebt():', await pg.evaluate("()=>{const t=targetDebt();return t&&t.name}"), '| meta del motor:', await pg.evaluate("()=>{const R=simulate(S.debts,S.budget,S.method,{trace:true});return R.target}"))
        await b.close()
asyncio.run(main())
