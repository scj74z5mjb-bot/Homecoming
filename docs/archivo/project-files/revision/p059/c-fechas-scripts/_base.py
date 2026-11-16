"""Ayuda de la ronda P059 C (fechas, calendario, idioma). Sirve la app del worktree y abre páginas con reloj y zona fijos."""
import asyncio, json, os, sys
sys.path.insert(0, '/tmp/claude-0/w059c/pruebas/v780')
os.environ.setdefault('APP', '/tmp/claude-0/w059c/app')
import _v780 as V  # noqa
from playwright.async_api import async_playwright  # noqa
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')

async def pagina(b, est=None, reloj='2026-10-28T10:00:00-06:00', tz='America/Costa_Rica', W=390, H=844, lang=None, tema='light'):
    lang = lang or (est or {}).get('lang', 'es')
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
                              locale='en-US' if lang == 'en' else 'es-CR', timezone_id=tz, service_workers='block',
                              reduced_motion='reduce', color_scheme=tema, accept_downloads=True)
    ctx.set_default_timeout(10000)
    pg = await ctx.new_page(); errs = []; V.vigilar(pg, errs)
    await pg.clock.set_fixed_time(reloj)
    if est is not None:
        await V.poner(pg, est)
    return ctx, pg, errs

async def con_browser(fn):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        try:
            return await fn(b)
        finally:
            await b.close()

def correr(fn):
    return asyncio.run(con_browser(fn))
