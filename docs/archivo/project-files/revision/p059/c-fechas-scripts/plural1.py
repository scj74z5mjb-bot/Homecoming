"""Plurales con n = 1 en Armá tu plan, Deudas y Hoy: una deuda que queda en cero en 1 mes."""
import json, re, sys
sys.path.insert(0, '/tmp/claude-0/p059/c')
from _base import *
from _comun import deuda, estado
MAL = re.compile(r'\b1 (meses|pagos|días|deudas|gastos|months|payments|days|debts|expenses)\b')
async def recorrer(pg):
    out = {}
    for tab in ['today', 'debts', 'money', 'progress']:
        try:
            await V.ir(pg, tab)
        except Exception as e:
            out[tab] = 'ERR ' + str(e)[:80]; continue
        out[tab] = V.norm(await pg.evaluate("document.getElementById('view').innerText"))
    await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(500)
    for i in range(9):
        out[f'wiz{i}'] = V.norm(await pg.evaluate("document.getElementById('view').innerText"))
        nx = pg.locator('[data-action=wiz-next]')
        if not await nx.count() or not await nx.first.is_visible(): break
        await nx.first.click(); await pg.wait_for_timeout(500)
    return out
async def main(b):
    res = {}
    for lang in ['es', 'en']:
        for nombre, debts, budget in [('una', [deuda('d1', 'Tarjeta', 'tarjeta', 50000, 10000, 20)], 60000),
                                      ('dos', [deuda('d1', 'Tarjeta', 'tarjeta', 50000, 10000, 20), deuda('d2', 'Banco', 'prestamo', 900000, 40000, 10, apr=20)], 110000)]:
            est = estado(debts, budget=budget, lang=lang, payday=30)
            ctx, pg, errs = await pagina(b, est)
            out = await recorrer(pg)
            hall = {k: sorted(set(m.group(0) for m in MAL.finditer(v))) for k, v in out.items()}
            ctxs = {k: [v[max(0, m.start()-90):m.end()+40] for m in MAL.finditer(v)][:3] for k, v in out.items() if MAL.search(v)}
            res[f'{lang}-{nombre}'] = {'hallado': {k: v for k, v in hall.items() if v}, 'contexto': ctxs, 'errores': errs[:3]}
            await ctx.close()
    print(json.dumps(res, ensure_ascii=False, indent=1))
correr(main)
