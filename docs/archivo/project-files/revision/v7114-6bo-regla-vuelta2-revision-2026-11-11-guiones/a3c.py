"""6bo.7.8 c: el ejemplo A/B del 1 de noviembre. Lee las filas del mes (monthPayments) de la app de hoy, sin pagos de noviembre,
con B pagada en octubre (₡93,000) o sin pagar (₡103,000), y el pago al mes en ₡15,000 (sin lo de más) o ₡16,000 (₡1,000 de más)."""
import asyncio, json, sys, os
src = open(os.path.join(os.path.dirname(__file__), 'dif6bn2.py')).read().split('async def main')[0]
exec(compile(src, 'dif6bn2', 'exec'))
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        base = servir(sys.argv[1])
        ctx = await br.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', service_workers='block', timezone_id='America/Costa_Rica', reduced_motion='reduce')
        pg = await ctx.new_page(); await pg.clock.install(time='2026-11-01T10:00:00-06:00')
        for bud in (15000, 16000):
            for bB, nom in ((93000, 'B_pago_oct'), (103000, 'B_sin_pagar_oct')):
                est = estado([deuda('a', 'A', 'card', 95000, 5000, 10, apr=0), deuda('b', 'B', 'card', bB, 10000, 10, apr=0)], [], budget=bud, method='snowball')
                await pg.goto(base + '/manifest.webmanifest')
                await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
                await pg.goto(base + '/index.html'); await pg.wait_for_timeout(500)
                o = await pg.evaluate("()=>monthPayments().map(x=>[x.d.name,x.amount])")
                print(json.dumps({'pago_al_mes': bud, 'caso': nom, 'filas_nov': o}, ensure_ascii=False))
        await ctx.close(); await br.close()
asyncio.run(main())
