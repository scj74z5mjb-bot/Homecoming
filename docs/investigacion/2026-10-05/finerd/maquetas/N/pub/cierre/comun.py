# Piezas comunes de mis guiones de revisión (no uso los del constructor). Reloj fijo 2026-10-05T15:00:00, loadDemo('base').
import os, asyncio, json
from playwright.async_api import async_playwright
SP=os.environ['SP']  # carpeta scratchpad de la sesión
CHROME='/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
def ruta(m): return f'file://{SP}/maq-{m}/app/index.html'
async def abrir(b,m,W,H,tema='light',lang='es',extra='',nombre='Wilmer',dpr=2):
    ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=dpr,locale='es-CR' if lang=='es' else 'en-US',color_scheme=tema)
    pg=await ctx.new_page(); pg.errs=[]
    pg.on('pageerror',lambda e:pg.errs.append(f'pageerror {m} {W}/{tema}: {e}'))
    pg.on('console',lambda x:pg.errs.append(f'console {m} {W}/{tema}: {x.text}') if x.type=='error' else None)
    await pg.clock.set_fixed_time('2026-10-05T15:00:00')
    await pg.goto(ruta(m)); await pg.add_style_tag(content='.toast{display:none!important}'); await pg.wait_for_timeout(400)
    await pg.evaluate("loadDemo('base');S.lang='%s';S.name='%s';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='today';render()"%(lang,nombre,tema))
    if extra: await pg.evaluate(extra)
    await pg.wait_for_timeout(500)
    return ctx,pg
async def ir(pg,tab,espera=1500):
    await pg.evaluate("tab='%s';render();window.scrollTo(0,0)"%tab); await pg.wait_for_timeout(espera)
async def con(fn,motor='chromium'):
    async with async_playwright() as p:
        b=await (p.chromium.launch(executable_path=CHROME) if motor=='chromium' else p.webkit.launch())
        try: return await fn(b)
        finally: await b.close()
