"""E4 · 6bu.9 (b): después del recorte, la persona vuelve a cambiar una deuda en Armá tu plan.
El ejemplo de dos deudas de 6bu.9 (Tarjeta Roja ₡400,000 al 36% mín. ₡20,000; Préstamo del banco ₡720,000 al 24%, póliza ₡5,000, cuota ₡36,000).
Paso 2: ₡5,000,000 de más → paso 5 → «Cambiar» el préstamo → saldo ₡1,720,000 → «Guardar cambios» → paso 5 otra vez → terminar.
Se lee lo de más, «Terminás» del paso 5 y S.budget, en la v7.116 y en la v7.115.
"""
import asyncio, json, sys
sys.path.insert(0, '<revisor>/v116/tree/pruebas/v7116')
import _c116 as C  # noqa
import _campos as K  # noqa
from playwright.async_api import async_playwright

R = '<revisor>/v116/'
APPS = {'v116': R + 'tree/app', 'v115': R + 'v115/app'}


def dos():
    return C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 400000, 20000, 5, apr=36),
                     C.deuda('b', 'Préstamo del banco', 'loan', 720000, 36000, 20, apr=24, ins=5000)],
                    budget=100000, salary=1500000, essentials=400000, planDone=True)


async def al5(pg):
    for _ in range(6):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if st is None or st == 5:
            return
        if st == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
            await pg.locator('.wiz [data-action=wiz-choose]').first.click(); await C.esperar(pg, 400); continue
        await K.clic(pg, '.wiz [data-action=wiz-next]', 450)


async def p5(pg):
    t = C.norm(await pg.evaluate("()=>document.querySelector('.wiz')?document.querySelector('.wiz').innerText:''"))
    i = t.find('Termin')
    w = await pg.evaluate("()=>({step:wiz.step,more:wiz.more,mins:wizMins(),owed:typeof wizOwed==='function'?wizOwed(5e7):null})")
    return {'terminas': t[max(0, i - 30):i + 40], **w}


async def uno(b, app):
    ctx, pg, errs = await C.abrir(b, dos(), carpeta=app)
    await K.wiz_al(pg, 2)
    await pg.fill('#wBudget', '5,000,000'); await C.esperar(pg, 250)
    await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
    await al5(pg)
    a = await p5(pg)
    await K.clic(pg, '.wiz [data-action=wiz-edit5][data-id=b]', 500)
    await pg.fill('#wBal', '1,720,000')
    await K.clic(pg, '.wiz [data-action=wiz-add]', 600)
    await al5(pg)
    d = await p5(pg)
    await K.clic(pg, '.wiz [data-action=wiz-finish]', 900)
    fin = await pg.evaluate("()=>({budget:S.budget,mins:mins(),months:plan().months})")
    await ctx.close()
    return {'paso5_antes_de_cambiar': a, 'paso5_despues_de_cambiar': d, 'al_terminar': fin, 'errores': errs[:3]}


async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for k, app in APPS.items():
            try:
                out[k] = await uno(b, app)
            except Exception as ex:
                out[k] = 'exc ' + str(ex)[:300]
        await b.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))


asyncio.run(main())
