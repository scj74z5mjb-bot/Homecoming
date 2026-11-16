"""«Al día» (onTimeStreak) cuenta por la fecha: un pago de noviembre hecho el 30 oct no cuenta para noviembre. Lee onTimeStreak() de la app."""
import asyncio, json, sys, os
src = open(os.path.join(os.path.dirname(__file__), 'dif6bn2.py')).read().split('async def main')[0]
exec(compile(src, 'dif6bn2', 'exec'))
from playwright.async_api import async_playwright
async def main():
    app = sys.argv[1]
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        base = servir(app)
        ctx = await br.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', service_workers='block', timezone_id='America/Costa_Rica', reduced_motion='reduce')
        pg = await ctx.new_page(); await pg.clock.install(time='2026-11-15T10:00:00-06:00')
        for nombre, nov in (('adelanto_30oct', '2026-10-30'), ('el_1nov', '2026-11-01')):
            pays = [pago('p1', 'v', '2026-09-10', 50000, 9000), pago('p2', 'v', '2026-10-10', 50000, 8800), pago('p3', 'v', nov, 50000, 8600)]
            est = estado([deuda('v', 'Visa', 'card', 600000 - 3 * 41200, 50000, 10, apr=18)], pays, budget=50000)
            for hoy in ('2026-11-15', '2026-12-03'):
                await pg.clock.set_system_time(hoy + 'T10:00:00-06:00')
                await pg.goto(base + '/manifest.webmanifest')
                await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
                await pg.goto(base + '/index.html'); await pg.wait_for_timeout(500)
                r = await pg.evaluate("()=>[onTimeStreak(), (S.earned||[]).filter(x=>x.startsWith('ontime'))]")
                print(json.dumps({'pago_de_noviembre_con_fecha': nov, 'hoy': hoy, 'onTimeStreak': r[0]}))
        await br.close()
asyncio.run(main())
