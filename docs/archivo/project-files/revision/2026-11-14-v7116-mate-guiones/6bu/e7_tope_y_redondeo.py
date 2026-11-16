"""E7 · 6bu.9 «Con el tope: más de ₡50,000,000 de más da num_big, antes que este aviso»: ₡60,000,000 en el paso 2 (el ejemplo de dos deudas).
E8 · 6bu.9 «redondear una sola vez» contra «manda simulate»: tres tarjetas de ₡1,000.30 al 0% con mínimo ₡5,000 (cada una en su último mes).
   La suma exacta es ₡3,000.90 → ₡3,001; simulate pide ₡3,003 (cada mínimo del mes se cobra hacia arriba). ¿Qué hace la app con ₡10,000 de más?
"""
import asyncio, json, sys
sys.path.insert(0, '<revisor>/v116/tree/pruebas/v7116')
import _c116 as C  # noqa
import _campos as K  # noqa
from playwright.async_api import async_playwright

R = '<revisor>/v116/'
APP = R + 'tree/app'


def dos():
    return C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 400000, 20000, 5, apr=36),
                     C.deuda('b', 'Préstamo del banco', 'loan', 720000, 36000, 20, apr=24, ins=5000)], budget=100000, salary=1500000, planDone=True)


def tres():
    return C.estado([C.deuda(x, f'Tarjeta {x}', 'card', 1000.30, 5000, 5, apr=0) for x in 'abc'], budget=3003, salary=1500000, planDone=True)


async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        ctx, pg, errs = await C.abrir(b, dos(), carpeta=APP)
        await K.wiz_al(pg, 2)
        await pg.fill('#wBudget', '60,000,000'); await C.esperar(pg, 300)
        r1 = C.norm(await pg.evaluate("()=>document.getElementById('wBudgetR').innerText"))
        await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
        out['E7_tope'] = {'wBudgetR_al_escribir': r1, 'wBudgetR_despues': C.norm(await pg.evaluate("()=>document.getElementById('wBudgetR').innerText")),
                          'wErr': await C.linea(pg, 'wErr'), 'paso': await pg.evaluate("()=>wiz.step")}
        await ctx.close()
        ctx, pg, errs2 = await C.abrir(b, tres(), carpeta=APP)
        sims = await pg.evaluate("()=>({m3001:simulate(S.debts,3001,S.method),m3003:simulate(S.debts,3003,S.method).months,mins:mins(),owed:owedAll(X=>simulate(S.debts,X,S.method).months===1,mins()+10000,S.debts)})")
        await K.wiz_al(pg, 2)
        await pg.fill('#wBudget', '10,000'); await C.esperar(pg, 300)
        r2 = C.norm(await pg.evaluate("()=>document.getElementById('wBudgetR').innerText"))
        await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
        out['E8_redondeo'] = {'simulate': {'3001_short': sims['m3001'].get('short'), '3001_months': sims['m3001'].get('months'), '3003_months': sims['m3003']},
                              'mins': sims['mins'], 'owedAll': sims['owed'], 'wBudgetR': r2, 'wiz_more': await pg.evaluate("()=>wiz.more")}
        out['errores'] = (errs + errs2)[:4]
        await ctx.close(); await b.close()
    print(json.dumps(out, ensure_ascii=False, indent=1, default=str))


asyncio.run(main())
