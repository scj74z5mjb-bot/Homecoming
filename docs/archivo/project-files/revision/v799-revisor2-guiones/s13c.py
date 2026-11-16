import os, sys, json, asyncio
sys.dont_write_bytecode=True
sys.path.insert(0,'/tmp/claude-0/w799/pruebas/lista6l')
from playwright.async_api import async_playwright
from _comun import servir
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH,args=['--no-sandbox'])
        for nombre,d in [('v798','/tmp/claude-0/s799eb/v798/app'),('v799','/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/app')]:
            srv=servir(d); base=f'http://127.0.0.1:{srv.server_address[1]}'
            for fix in ('','.bz-calle{justify-content:flex-start}.bz-calle>.bz-texto{margin-block:auto}'):
                ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,reduced_motion='reduce',service_workers='block',locale='es-CR')
                pg=await ctx.new_page(); await pg.goto(base+'/index.html'); await pg.wait_for_timeout(1200)
                await pg.add_style_tag(content=".bz-texto .lead{padding-bottom:30px}"+fix); await pg.wait_for_timeout(300)
                await pg.screenshot(path=f'shots/corte_{nombre}{"_arreglo" if fix else ""}.png',clip={'x':0,'y':360,'width':390,'height':160})
                r=await pg.evaluate("()=>{const c=document.querySelector('.bz-calle').getBoundingClientRect(),f=document.querySelector('.bz-texto').firstElementChild.getBoundingClientRect(),e=document.querySelector('.bz-escena').getBoundingClientRect();return [Math.round(e.bottom),Math.round(c.top),Math.round(f.top)]}")
                print(nombre,'arreglo' if fix else '', 'escena_abajo, calle_arriba, primero_arriba =',r)
                await ctx.close()
            srv.shutdown()
        await b.close()
asyncio.run(main())
