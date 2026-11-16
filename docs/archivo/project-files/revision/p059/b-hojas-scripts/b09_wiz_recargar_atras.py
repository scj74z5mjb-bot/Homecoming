"""b09 · Armá tu plan: llegar al paso 3 (una deuda anotada), recargar, y después atrás del navegador 5 veces. Se compara con lo mismo sin recargar.
Spec 6e7 A (línea 233): atrás hace lo mismo que el botón visible de cada pantalla; CLAUDE.md: recargar no saca del armado del plan."""
import asyncio
from _b import *  # noqa


async def al_paso3(pg):
    await pg.evaluate("()=>{S.planDone=false;S.debts=[];save(true);wizOpen();}"); await esperar(pg, 700)
    await pg.locator('#view [data-action="wiz-next"]').first.click(); await esperar(pg, 700)
    await pg.fill('#wName', 'Tarjeta Prueba'); await pg.fill('#wBal', '250000'); await pg.fill('#wMin', '20000'); await pg.fill('#wDue', '15')
    try:
        await pg.fill('#wApr', '36', timeout=1500)
    except Exception:
        pass
    await pg.locator('#view [data-action="wiz-next"]').first.click(); await esperar(pg, 800)
    for _ in range(3):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if st is not None and st >= 3:
            break
        f = pg.locator('#view input:visible').first
        if await f.count():
            await f.fill('30000')
        await pg.locator('#view [data-action="wiz-next"]').first.click(); await esperar(pg, 800)
    return await ver(pg)


async def main():
    async with async_playwright() as p:
        b = await navegador(p)
        nueva = hacer_nueva(b)
        for W, H in ((440, 956), (390, 844), (320, 568)):
            res = {}
            for recargar in (False, True):
                ctx, pg, errs = await nueva(W=W, H=H, est=est_base(grp=grp_de(MAQUETA_A)))
                e0 = await al_paso3(pg)
                url0 = pg.url
                if recargar:
                    await pg.reload(); await esperar(pg, 1500)
                seq = [(await ver(pg))['wiz']]
                for i in range(5):
                    try:
                        await pg.evaluate("()=>history.back()")
                    except Exception:
                        pass
                    await asyncio.sleep(1.8)
                    try:
                        nav = await pg.evaluate("()=>{const n=performance.getEntriesByType('navigation');return n.length?n[0].type:'?'}")
                        e = await ver(pg); seq.append({'wiz': e['wiz'], 'tab': e['tab'], 'url_app': pg.url == url0, 'carga': nav})
                    except Exception as ex:
                        seq.append({'error': str(ex)[:80], 'url': pg.url[-30:]})
                res['recargando' if recargar else 'sin_recargar'] = {'paso_inicial': e0['wiz'], 'seq': seq, 'errores': errs}
                await ctx.close()
            imprimir('wiz_recargar_atras', {'W': W, **res, 'MALO_distinto': res['recargando']['seq'] != res['sin_recargar']['seq']})
        await b.close()

asyncio.run(main())
