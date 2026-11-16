"""b11 · Doble toque rápido (2 toques de dedo a 90 ms) en el botón que guarda: «Anotar en Casa» (hoja del grupo), «Anotar» (Anotar a mano),
«Ya pagué» › botón de confirmar. ¿Se anota una vez? Lo que se mira: S.pro.g y S.payments antes y después, y qué quedó abierto."""
import asyncio
from _b import *  # noqa
from _v780 import deuda  # noqa


def est():
    e = est_base(grp=grp_de(MAQUETA_A))
    e['debts'] = [deuda('d1', 'Tarjeta BAC', 'card', 300000, 25000, 15)]
    e['budget'] = 50000
    return e


async def toque2(pg, sel):
    bb = await pg.locator(sel).first.bounding_box()
    x, y = bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2
    d = Dedo(pg)
    await d.tocar(x, y); await asyncio.sleep(0.09); await d.tocar(x, y)
    return [round(x), round(y)]


async def main():
    async with async_playwright() as p:
        b = await navegador(p)
        nueva = hacer_nueva(b)
        for W, H in ((440, 956), (390, 844), (320, 568)):
            for caso in ('grupo', 'mano', 'yapague'):
                ctx, pg, errs = await nueva(W=W, H=H, est=est())
                if caso == 'grupo':
                    await pg.evaluate("()=>{tab='savings';render(true);shBgGroup('casa')}"); await esperar(pg, 700)
                    await pg.fill('#bgAmt', '5000'); await pg.evaluate("()=>document.activeElement.blur()")
                    sel = '#sheetBody [data-action="bg-log"]'
                elif caso == 'mano':
                    await pg.evaluate("()=>{tab='savings';render(true);shHand()}"); await esperar(pg, 700)
                    await pg.fill('#pfAmt', '5000'); await pg.evaluate("()=>document.activeElement.blur()")
                    sel = '#sheetBody [data-action="pf-hand-add"]'
                else:
                    await pg.evaluate("()=>{tab='today';render(true);shPay('d1',25000)}"); await esperar(pg, 700)
                    sel = '#sheetBody [data-action="pay-confirm"]'
                if await pg.locator(sel).count() == 0:
                    imprimir('doble_guardar_' + caso, {'W': W, 'falta': sel}); await ctx.close(); continue
                S0 = await pg.evaluate("()=>({g:(S.pro.g||[]).length,p:S.payments.length})")
                pt = await toque2(pg, sel)
                await esperar(pg, 1500)
                S1 = await pg.evaluate("()=>({g:(S.pro.g||[]).length,p:S.payments.length})")
                e = await ver(pg)
                n = (S1['g'] - S0['g']) + (S1['p'] - S0['p'])
                imprimir('doble_guardar_' + caso, {'W': W, 'punto': pt, 'antes': S0, 'despues': S1, 'hoja': e['k'], 'abierta': e['abierta'], 'ask': e['ask'],
                                                   'MALO_anoto_dos': n > 1, 'errores': errs})
                await ctx.close()
        await b.close()

asyncio.run(main())
