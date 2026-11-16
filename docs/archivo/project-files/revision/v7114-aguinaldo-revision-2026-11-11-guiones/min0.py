"""H6 sin fila: ¿se puede dejar una tarjeta con mínimo ₡0 desde la hoja «Cambiar» de Deudas? Escribe 0 en el campo del pago del mes,
toca Guardar y lee S.debts y la fila del mes. Luego mira si la deuda en céntimos queda sin fila (x null)."""
import asyncio, json, sys, os
src = open(os.path.join(os.path.dirname(__file__), 'dif6bn2.py')).read().split('async def main')[0]
exec(compile(src, 'dif6bn2', 'exec'))
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        for app in sys.argv[1:]:
            base = servir(app)
            ctx = await br.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', service_workers='block', timezone_id='America/Costa_Rica', reduced_motion='reduce')
            pg = await ctx.new_page(); await pg.clock.install(time='2026-12-05T10:00:00-06:00')
            est = estado([deuda('a', 'Cara', 'card', 500000, 25000, 10, apr=48), deuda('b', 'Centimos', 'card', 0.4, 500, 20, apr=10)], [], budget=40000, method='avalanche', aguinaldo=800000, aguiYear=2026)
            await pg.goto(base + '/manifest.webmanifest')
            await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
            await pg.goto(base + '/index.html'); await pg.wait_for_timeout(600)
            antes = await pg.evaluate("()=>{const pl={};monthPayments().forEach(x=>{pl[x.d.id]=x;});return {min:S.debts[1].min,fila:pl.b?pl.b.amount:null}}")
            await pg.evaluate("()=>shDebt('b')"); await pg.wait_for_timeout(400)
            await pg.fill('#dMin', '0'); await pg.dispatch_event('#dMin', 'input')
            await pg.click('[data-action="debt-save"]'); await pg.wait_for_timeout(500)
            o = await pg.evaluate("()=>{const pl={};monthPayments().forEach(x=>{pl[x.d.id]=x;});const d=S.debts[1];return {min:d.min,bal:d.balance,fila:pl.b?pl.b.amount:null,wiNeed:wiNeed(d,pl),extraTarget:(extraTarget()||{}).name||null,err:($('dErr')||{}).textContent||null,hojaAbierta:!!document.querySelector('#dMin')}}")
            print(json.dumps({'app': app.split('/')[-2], 'antes': antes, 'despues_de_guardar_min_0': o}, ensure_ascii=False))
            await ctx.close()
        await br.close()
asyncio.run(main())
