"""E3 · 6bu.8 (c): la fila de Deudas, «Tus pagos» (mins), «Cuánto va a cada deuda» (monthPayments) y la fila de cuotas, en casos raros.
E5 · 6bu.22 (e): «Más al mes», «Va al plan» y «Para vos» en pantalla, ¿suman?
E6 · 6bu.4: 400 nueves pegados en la bienvenida (pasos 2, 3 y 4) y en el saldo del paso 1 de Armá tu plan: ¿qué aviso sale?
Corre en la v7.116 y en la v7.115.
"""
import asyncio, json, sys
sys.path.insert(0, '<revisor>/v116/tree/pruebas/v7116')
import _c116 as C  # noqa
import _campos as K  # noqa
from playwright.async_api import async_playwright

R = '<revisor>/v116/'
APPS = {'v116': R + 'tree/app', 'v115': R + 'v115/app'}

FILA = r"""(id)=>{const b=document.querySelector('#view [data-action=dhist][data-id="'+id+'"] small');return b?b.innerText.replace(/\s+/g,' '):null}"""
NUM = r"""(id)=>{const d=S.debts.find(x=>x.id===id),mp=monthPayments(),x=mp.find(r=>r.d.id===id);
  return {dueMin:dueMin(d),minUp:minUp(d),mins:mins(),cuanto_va:x?{amount:x.amount,part:x.part,paid:!!x.paid}:null,
   cuoGroup:(document.getElementById('cuoGroup')||{}).innerText||null}}"""


def casos_fila():
    return {
        # interés ya anotado mayor (8e.5): pagó solo intereses este mes
        'i1_mayor': (C.estado([C.deuda('x', 'Tarjeta Roja', 'card', 5000, 60000, 20, apr=20), C.deuda('o', 'Préstamo Grande', 'loan', 2000000, 80000, 25, apr=24)],
                              [C.pago('p1', 'x', '2026-11-03', 500, interest=500)], budget=200000, salary=1500000), 'x'),
        # préstamo con póliza y cuota mayor que lo que se debe
        'poliza': (C.estado([C.deuda('x', 'Préstamo Chico', 'loan', 5000, 60000, 20, apr=20, ins=2000), C.deuda('o', 'Préstamo Grande', 'loan', 2000000, 80000, 25, apr=24)],
                            budget=200000, salary=1500000), 'x'),
        # compra a cuotas en su última cuota, con saldo menor que la cuota (y otra compra para que salga «Tus cuotas»)
        'cuotas': (C.estado([C.deuda('x', 'Compra Tele', 'cuotas', 3000, 5000, 20), C.deuda('y', 'Compra Refri', 'cuotas', 50000, 10000, 12),
                             C.deuda('o', 'Préstamo Grande', 'loan', 2000000, 80000, 25, apr=24)], budget=200000, salary=1500000), 'x'),
    }


async def filas(b, app):
    out = {}
    for k, (e, did) in casos_fila().items():
        ctx, pg, errs = await C.abrir(b, e, carpeta=app)
        await C.ir(pg, 'debts')
        out[k] = {'fila_deudas': await pg.evaluate(FILA, did), **(await pg.evaluate(NUM, did)), 'errores': errs[:2]}
        await ctx.close()
    return out


async def raise_(b, app):
    out = {}
    for sal, pct in ((1450000, '12,125'), (1000010, '10'), (1450000, '12,5')):
        e = C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 400000, 20000, 5, apr=36)], budget=60000, salary=sal)
        ctx, pg, errs = await C.abrir(b, e, carpeta=app)
        await K.ev(pg, "()=>{closeSheet(true);shWhatIf('raise')}", 600)
        if not await pg.locator('#wAmt').count():
            out[f'{sal}_{pct}'] = 'sin hoja'; await ctx.close(); continue
        await pg.fill('#wAmt', pct); await pg.dispatch_event('#wAmt', 'input'); await C.esperar(pg, 400)
        out[f'{sal}_{pct}'] = C.norm(await pg.evaluate("()=>document.getElementById('wRes').innerText"))
        await ctx.close()
    return out


async def nueves(b, app):
    out = {}
    big = '9' * 400
    for paso in (2, 3, 4):
        ctx, pg, errs = await C.abrir(b, None, carpeta=app)
        try:
            await K.onb_hasta(pg, paso)
            await C.pegar(pg, '#onbIn', big, antes='', todo=True)
            await K.onb_siguiente(pg, paso)
            out[f'onb_paso{paso}'] = {'onbErr': await C.linea(pg, 'onbErr'), 'campo_largo': len(await C.valor(pg, '#onbIn') or '')}
        except Exception as ex:
            out[f'onb_paso{paso}'] = 'exc ' + str(ex)[:150]
        await ctx.close()
    ctx, pg, errs = await C.abrir(b, C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 400000, 20000, 5, apr=36)], budget=60000), carpeta=app)
    try:
        await K.wiz_paso1(pg, 'card')
        await C.pegar(pg, '#wBal', big, antes='', todo=True)
        await K.clic(pg, '.wiz [data-action=wiz-add]')
        out['wiz_wBal'] = {'wErr': await C.linea(pg, 'wErr'), 'campo_largo': len(await C.valor(pg, '#wBal') or '')}
    except Exception as ex:
        out['wiz_wBal'] = 'exc ' + str(ex)[:200]
    await ctx.close()
    return out


async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for k, app in APPS.items():
            out[k] = {'filas': await filas(b, app), 'raise': await raise_(b, app), 'nueves': await nueves(b, app)}
        await b.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))


asyncio.run(main())
