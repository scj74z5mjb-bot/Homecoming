# Piezas comunes de los guiones de la maqueta P (copia de o_comun.py de la O, sin cambios de lógica). Receta de siempre:
# reloj fijo 2026-10-05T15:00:00, loadDemo('base'), S.name='Wilmer', recorrido y consejos vistos, .toast oculto.
# 'P' es maq-P/app, 'O' es maq-O/app (la O cerrada), 'v757' es maq-v757/app. No lee ni imprime nunca la línea const WEBP=.
import os, asyncio
from playwright.async_api import async_playwright
SP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
def ruta(m): return 'file://' + f'{SP}/maq-{m}/app/index.html'
async def abrir(b, m, W, H, tema, lang='es', reducir=False, extra='', pildora=True, fuente=None):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, locale='es-CR' if lang == 'es' else 'en-US',
                              color_scheme=tema, reduced_motion='reduce' if reducir else 'no-preference')
    pg = await ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(f'{m} {W}/{tema}: {e}'))
    pg.on('console', lambda x: pg.errs.append(f'{m} {W}/{tema}: {x.text}') if x.type == 'error' else None)
    await pg.clock.set_fixed_time('2026-10-05T15:00:00')
    await pg.goto(ruta(m)); await pg.add_style_tag(content='.toast{display:none!important}' + ('' if pildora else '#moreCue{display:none!important}')); await pg.wait_for_timeout(400)
    await pg.evaluate("loadDemo('base');S.lang='%s';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='today';render()" % (lang, tema))
    if extra: await pg.evaluate(extra)
    await pg.wait_for_timeout(500)
    return ctx, pg
async def ir(pg, tab, espera=1800):
    await pg.evaluate("tab='%s';render();window.scrollTo(0,0)" % tab); await pg.wait_for_timeout(espera)
async def con_navegador(fn, motor='chromium'):
    async with async_playwright() as p:
        b = await (p.chromium.launch(executable_path=CHROME) if motor == 'chromium' else p.webkit.launch())
        try: return await fn(b)
        finally: await b.close()
