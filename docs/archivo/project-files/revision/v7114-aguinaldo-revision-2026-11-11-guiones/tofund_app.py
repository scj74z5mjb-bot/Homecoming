"""«A tu ahorro» con lo básico y el ahorro con céntimos (empate en ,5 de 3 × lo básico − ahorro). Lee la hoja «Lo que te llega al mes» de la app.
Uso: python3 tofund_app.py <app> ..."""
import asyncio, json, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from fractions import Fraction as F
import math
import importlib.util
spec = importlib.util.spec_from_file_location('d', __import__('os').path.join(__import__('os').path.dirname(__file__), 'dif6bn2.py'))
src = open(spec.origin).read().split('async def main')[0]
exec(compile(src, 'dif6bn2', 'exec'))
from playwright.async_api import async_playwright

def ref(agu, ess, fund, saldo):
    rnd = lambda x: math.floor(F(x) + F(1, 2))
    A = rnd(F(agu)); ah = rnd(min(max(F(0), 3 * F(ess) - F(fund)), F(rnd(F(A) / 2)))); resto = A - ah
    de = min(rnd(F(saldo)), rnd(F(resto) * F(7, 10))); return ah, de, resto - de

CASOS = [('colones', '₡', '95624.45', '127554.85', '400000', '900000'), ('dolares', '$', '1527.80', '2069.90', '6000', '9000'),
         ('control_colones', '₡', '95624.45', '127554.84', '400000', '900000')]

async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        for app in sys.argv[1:]:
            base = servir(app)
            ctx = await br.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', service_workers='block', timezone_id='America/Costa_Rica', reduced_motion='reduce')
            pg = await ctx.new_page(); await pg.clock.install(time='2026-12-05T10:00:00-06:00')
            for nm, cur, ess, fund, agu, sal in CASOS:
                est = estado([deuda('t', 'Tarjeta', 'card', float(sal), 30000 if cur == '₡' else 60, 10, apr=36)], [], cur=cur, essentials=float(ess),
                             fund={'balance': float(fund), 'monthly': 0}, aguinaldo=float(agu), aguiYear=2026, budget=200000 if cur == '₡' else 400)
                c = {'hoy': '2026-12-05', 'est': est}
                await pg.clock.set_system_time('2026-12-05T10:00:00-06:00')
                await pg.goto(base + '/manifest.webmanifest')
                await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
                await pg.goto(base + '/index.html'); await pg.wait_for_timeout(500)
                await pg.evaluate("()=>shIng(false)"); await pg.wait_for_timeout(200)
                vis = await pg.evaluate(TXT, '#ingSug')
                js = await pg.evaluate("()=>[S.essentials*3-S.fund.balance, aguiParts().toFund]")
                print(json.dumps({'app': app.split('/')[-2], 'caso': nm, 'visto': vis, 'js_3ess_menos_ahorro': js[0], 'toFund_app': js[1],
                                  'spec_C15': ref(agu, ess, fund, sal)}, ensure_ascii=False))
            await ctx.close()
        await br.close()
asyncio.run(main())
