"""b04 · Doble toque rápido (dos toques de dedo a 120 ms en el mismo punto) sobre lo que abre una hoja o una pantalla: ¿queda abierta una, se
cierra sola, se abren dos o el segundo toque hace algo adentro? Se compara con un solo toque. Lo que cambia en S (pagos, gastos) se cuenta."""
import asyncio
from _b import *  # noqa
from _v780 import deuda  # noqa

ABRIDORES = [
    ('savings', '#bgCard [data-g="casa"]', 'cajita Casa (hoja del grupo)'),
    ('savings', '#view [data-action="pf-paste"]', 'Pegar lo del banco'),
    ('savings', '#view [data-action="bg-split"]', 'Cambiar montos (pantalla)'),
    ('today', '#view [data-action="pay"]', 'Ya pagué (Hoy)'),
    ('debts', '#view [data-action="dhist"]', 'una deuda (pantalla)'),
]


def est():
    e = est_base(grp=grp_de(MAQUETA_A))
    e['debts'] = [deuda('d1', 'Tarjeta BAC', 'card', 300000, 25000, 15), deuda('d2', 'Préstamo', 'loan', 900000, 40000, 5)]
    e['budget'] = 80000
    return e


async def una(b, W, H, tabn, sel, n):
    nueva = hacer_nueva(b)
    ctx, pg, errs = await nueva(W=W, H=H, est=est())
    await pg.evaluate(f"()=>{{tab='{tabn}';render(true)}}"); await esperar(pg, 500)
    loc = pg.locator(sel).first
    if await loc.count() == 0:
        await ctx.close(); return {'falta': sel}
    await loc.scroll_into_view_if_needed(); await esperar(pg, 300)
    bb = await loc.bounding_box()
    x, y = bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2
    S0 = await pg.evaluate("()=>({p:S.payments.length,g:(S.pro&&S.pro.g||[]).length})")
    d = Dedo(pg)
    for i in range(n):
        await d.tocar(x, y)
        await asyncio.sleep(0.12)
    await esperar(pg, 1200)
    e = await ver(pg)
    S1 = await pg.evaluate("()=>({p:S.payments.length,g:(S.pro&&S.pro.g||[]).length})")
    await ctx.close()
    return {'abierta': e['abierta'], 'k': e['k'], 'pila': e['pila'], 'ask': e['ask'], 'cambio_S': S0 != S1, 'punto': [round(x), round(y)], 'errores': errs}


async def main():
    async with async_playwright() as p:
        b = await navegador(p)
        for W, H in ((440, 956), (390, 844), (320, 568)):
            for tabn, sel, nom in ABRIDORES:
                r1 = await una(b, W, H, tabn, sel, 1)
                r2 = await una(b, W, H, tabn, sel, 2)
                malo = ('falta' not in r1) and (r1.get('abierta') != r2.get('abierta') or r1.get('k') != r2.get('k') or r2.get('pila') or r2.get('cambio_S') or r2.get('ask'))
                imprimir('doble_' + nom, {'W': W, 'un_toque': r1, 'dos_toques': r2, 'MALO_distinto': bool(malo)})
        await b.close()

asyncio.run(main())
