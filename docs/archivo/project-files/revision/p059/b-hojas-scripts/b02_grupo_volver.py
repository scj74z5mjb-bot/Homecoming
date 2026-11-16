"""b02 · Hoja de un grupo del PRO: escribir «¿Cuánto gastaste?», tocar un gasto de «Lo último» (o «Ver los N gastos»), volver con «Listo»,
con «‹ Atrás» o con el atrás del navegador: ¿sigue el monto escrito? Spec 6e8 (línea 318): «una hoja que se abre desde otra hoja, al guardar,
al cerrar con la X, al arrastrarla hacia abajo o con «atrás», vuelve a la hoja de donde vino». Control: «Cuánto va a cada grupo» sí guarda lo
escrito al ir al color y volver (bgDraft)."""
import asyncio
from _b import *  # noqa


async def abrir_grupo(b, W, H):
    nueva = hacer_nueva(b)
    gs = gastos_de({'casa': 50000}, '2026-10-25', 1) + gastos_de({'casa': 20000}, '2026-10-26', 2) + gastos_de({'casa': 9000}, '2026-10-27', 3)
    ctx, pg, errs = await nueva(W=W, H=H, est=est_base(grp=grp_de(MAQUETA_A), gastos=gs))
    await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 500)
    await pg.click('#bgCard [data-g="casa"]'); await esperar(pg, 600)
    return ctx, pg, errs


async def main():
    async with async_playwright() as p:
        b = await navegador(p)
        for W, H in ((440, 956), (390, 844), (320, 568)):
            for via in ('listo', 'atras_navegador', 'ver_todos_atras'):
                ctx, pg, errs = await abrir_grupo(b, W, H)
                e0 = await ver(pg)
                await pg.fill('#bgAmt', '15000'); await esperar(pg, 100)
                if via == 'ver_todos_atras':
                    await pg.click('#sheetBody [data-action="bg-list"]'); await esperar(pg, 700)
                    e1 = await ver(pg)
                    await pg.evaluate("()=>history.back()"); await esperar(pg, 900)
                else:
                    await pg.click('#sheetBody [data-action="pf-g"] >> nth=0'); await esperar(pg, 700)
                    e1 = await ver(pg)
                    if via == 'listo':
                        await pg.click('#sheetBody [data-action="sheet-back"]')
                    else:
                        await pg.evaluate("()=>history.back()")
                    await esperar(pg, 900)
                e2 = await ver(pg)
                v = await pg.evaluate("()=>{const f=document.getElementById('bgAmt');return f?f.value:null}")
                imprimir('grupo_' + via, {'W': W, 'antes': e0['k'], 'encima': e1['k'], 'volvio_a': e2['k'], 'pila': e2['pila'], 'monto_escrito': '15000',
                                          'monto_al_volver': v, 'MALO_se_perdio': e2['k'] == 'bg:casa' and v != '15000', 'errores': errs})
                await ctx.close()
        # control: Cuánto va a cada grupo → color → Listo
        ctx, pg, errs = await abrir_grupo(b, 440, 956)
        await pg.evaluate("()=>{closeSheet(true);shBgSplit()}"); await esperar(pg, 700)
        await pg.fill('#bgA_casa', '310000'); await esperar(pg, 100)
        await pg.click('#sheetBody [data-action="bg-color"][data-g="casa"]'); await esperar(pg, 700)
        await pg.click('#sheetBody [data-action="bg-c-ok"]'); await esperar(pg, 900)
        v = await pg.evaluate("()=>{const f=document.getElementById('bgA_casa');return f?f.value:null}")
        imprimir('control_bgsplit', {'valor': v, 'k': (await ver(pg))['k'], 'errores': errs})
        await ctx.close()
        await b.close()

asyncio.run(main())
