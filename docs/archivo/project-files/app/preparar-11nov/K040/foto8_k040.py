"""foto8_k040.py · K040 (11 nov) · la foto 8 con la app que ya trae K023b (/tmp/claude-0/wk023b/app: el monto de la fila con ✓ en color normal).
Mismo caso y mismos toques que fotos_k040.py: «Ya pagué» de Hoy el 31 oct, reloj al 20 nov, pestaña Tu plata. No cambia la app."""
import asyncio, json, os, sys, importlib.util
DEST = os.path.dirname(os.path.abspath(__file__))
APPDIR = os.environ.get('APP', '/tmp/claude-0/wk023b/app')
sys.argv = [sys.argv[0], APPDIR]
sys.path.insert(0, os.path.join(APPDIR, '..', 'pruebas', 'v7114', 'p006'))
from _p006 import *  # noqa
_sp = importlib.util.spec_from_file_location('comun_prep', os.path.join(os.path.dirname(DEST), 'comun.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m); rotular = _m.rotular


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        e = est([deuda('v', 'Visa', 'card', 300000, 25000, 5, apr=0)], payday=30, budget=300000, pro={'on': False, 'g': [], 'q': {'on': True, 'a': 500000}}); e.update(salary=1000000)
        ctx, pg, errs = await nueva(W=440, H=956, est=e, reloj=reloj('2026-10-31'), device_scale_factor=2)
        await pg.locator('.tabs [data-tab="today"]').click(); await esperar(pg, 1500)
        await pg.locator('#view [data-action=pay]').first.click(); await esperar(pg, 800)
        await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 1200)
        await cerrar(pg); await esperar(pg, 4500)
        await mover(pg, '2026-11-20'); await pg.locator('.tabs [data-tab="savings"]').click(); await esperar(pg, 2600)
        f = pg.locator('#view').get_by_text('Pagadas este mes ✓').first
        await f.evaluate("e=>{let c=e;while(c&&!(c.classList&&c.classList.contains('card')))c=c.parentElement;(c||e).scrollIntoView({block:'start'});window.scrollBy(0,-24)}"); await esperar(pg, 600)
        fila = await f.evaluate("e=>{let r=e;while(r&&!(r.getAttribute&&r.getAttribute('data-action')))r=r.parentElement;const a=r&&r.querySelector('.amt,strong,b');return {texto:(r||e).innerText.replace(/\\s+/g,' ').trim(),color_monto:a?getComputedStyle(a).color:null,color_texto:getComputedStyle(document.body).color}}")
        p8 = os.path.join(DEST, '8-pagadas-este-mes-20nov.png'); await pg.screenshot(path=p8); rotular(p8, '8', '20 nov · el pago fue el 31 oct')
        R = {'app': APPDIR, 'sw': open(os.path.join(APPDIR, 'sw.js')).read().split('homecoming-')[1][:6], 'fila': fila, 'pagos': await pg.evaluate("()=>S.payments.map(x=>[x.debt,x.date,x.total])"), 'errores': sin_errores(errs)}
        json.dump(R, open(os.path.join(DEST, 'medidas-foto8.json'), 'w'), ensure_ascii=False, indent=1); print(json.dumps(R, ensure_ascii=False))
        await ctx.close(); await b.close()
asyncio.run(main())
