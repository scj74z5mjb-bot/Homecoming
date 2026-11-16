import os, sys, json, asyncio
sys.dont_write_bytecode=True
sys.path.insert(0,'/tmp/claude-0/w799/pruebas/lista6l')
from playwright.async_api import async_playwright
from _comun import servir
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
S='/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad'
async def una(b,d):
    srv=servir(d); base=f'http://127.0.0.1:{srv.server_address[1]}'
    ctx=await b.new_context(service_workers='allow'); pg=await ctx.new_page()
    await pg.goto(base+'/index.html')
    st=await pg.evaluate("""async()=>{const t0=Date.now();while(Date.now()-t0<30000){const r=await navigator.serviceWorker.getRegistration();if(r&&r.active)break;await new Promise(x=>setTimeout(x,300))}
      const r=await navigator.serviceWorker.getRegistration();const ks=await caches.keys();const c=await caches.open(ks[0]);const k=(await c.keys()).map(x=>new URL(x.url).pathname);
      return {activo:!!(r&&r.active),caches:ks,noche:k.filter(x=>/carro.*-noche/.test(x)).sort(),n:k.length}}""")
    await ctx.close(); srv.shutdown(); return st
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH,args=['--no-sandbox'])
        print('completa',json.dumps(await una(b,S+'/app')))
        print('falta luz',json.dumps(await una(b,S+'/app_falta')))
        await b.close()
asyncio.run(main())
