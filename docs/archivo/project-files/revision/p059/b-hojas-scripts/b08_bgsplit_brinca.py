"""b08 · «Cuánto va a cada grupo» (pantalla): bajar hasta Gustitos (el 5.º), tocar su círculo, escoger un color y «Listo» (o atrás del navegador).
Al volver, ¿la pantalla queda donde estaba? Spec 6e8 (línea 314): «después de cambiar algo uno vuelve a donde estaba»; 6e8 punto 318: vuelve a la
hoja de donde vino. Se mide scrollTop de #sheet antes de tocar el círculo y 900 ms después de volver, y qué campo tiene el foco."""
import asyncio
from _b import *  # noqa


async def main():
    async with async_playwright() as p:
        b = await navegador(p)
        nueva = hacer_nueva(b)
        for W, H in ((440, 956), (390, 844), (320, 568), (440, 560)):
            for via in ('listo', 'atras_navegador'):
                ctx, pg, errs = await nueva(W=W, H=H, est=est_base(grp=grp_de(MAQUETA_A)))
                await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 500)
                await pg.locator('#view [data-action="bg-split"]').first.click(); await esperar(pg, 900)
                await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()")
                await pg.evaluate("()=>{const sh=document.getElementById('sheet');sh.scrollTop=sh.scrollHeight;}"); await esperar(pg, 300)
                y_antes = await pg.evaluate("()=>document.getElementById('sheet').scrollTop")
                pos_antes = await pg.evaluate("()=>Math.round(document.querySelector('[data-action=bg-color][data-g=gustos]').getBoundingClientRect().top)")
                await pg.click('#sheetBody [data-action="bg-color"][data-g="gustos"]'); await esperar(pg, 800)
                await pg.click('#sheetBody [data-action="bg-c"][data-c="verde"]'); await esperar(pg, 300)
                if via == 'listo':
                    await pg.click('#sheetBody [data-action="bg-c-ok"]')
                else:
                    await pg.evaluate("()=>history.back()")
                await esperar(pg, 1000)
                r = await pg.evaluate("""()=>({k:SHCUR&&SHCUR.k,y:document.getElementById('sheet').scrollTop,foco:document.activeElement&&document.activeElement.id,
                   pos:Math.round(document.querySelector('[data-action=bg-color][data-g=gustos]').getBoundingClientRect().top),max:document.getElementById('sheet').scrollHeight-document.getElementById('sheet').clientHeight})""")
                imprimir('bgsplit_volver_' + via, {'W': W, 'H': H, 'scroll_antes': y_antes, 'scroll_despues': r['y'], 'gustitos_top_antes': pos_antes, 'gustitos_top_despues': r['pos'],
                                                   'foco_despues': r['foco'], 'k': r['k'], 'MALO_brinco_px': abs(r['pos'] - pos_antes) if abs(r['pos'] - pos_antes) > 2 else 0, 'errores': errs})
                await ctx.close()
        await b.close()

asyncio.run(main())
