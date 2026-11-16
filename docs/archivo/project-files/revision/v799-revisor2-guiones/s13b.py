import os, sys, json, asyncio
sys.dont_write_bytecode=True
sys.path.insert(0,'/tmp/claude-0/w799/pruebas/lista6l')
from playwright.async_api import async_playwright
from _comun import servir
from s13_centro import M
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH,args=['--no-sandbox'])
        for nombre,d in [('v798','/tmp/claude-0/s799eb/v798/app'),('v799','/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/app')]:
            srv=servir(d); base=f'http://127.0.0.1:{srv.server_address[1]}'
            for W,H in [(440,956),(390,844),(375,812)]:
                ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,is_mobile=True,has_touch=True,reduced_motion='reduce',service_workers='block',locale='es-CR')
                pg=await ctx.new_page(); await pg.goto(base+'/index.html'); await pg.wait_for_timeout(1200)
                await pg.add_style_tag(content=".bz-texto .lead{padding-bottom:30px}"); await pg.wait_for_timeout(300)
                r=await pg.evaluate(M); print(nombre,W,H,'texto 30 px mas alto despues de medir',json.dumps(r,ensure_ascii=False)[:260])
                await pg.set_viewport_size({'width':W,'height':H-1}); await pg.wait_for_timeout(600)
                r=await pg.evaluate(M); print(nombre,W,H,'  y tras un resize',json.dumps(r,ensure_ascii=False)[:260])
                await ctx.close()
            srv.shutdown()
        await b.close()
asyncio.run(main())
