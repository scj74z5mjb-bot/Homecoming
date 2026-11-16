"""b03 · Ajustes, hoja de un dato con un número cambiado: Esc y el atrás del navegador preguntan «¿Salir sin guardar?» (spec 6l T4b y cierre
de v7.57 punto 4); arrastrar la hoja hacia abajo y tocar afuera la cierran sin preguntar y lo escrito se pierde. El código dice en el
manejador de Escape: «Escape = atrás: cierra la hoja (igual que arrastrar)»."""
import asyncio
from _b import *  # noqa


async def main():
    async with async_playwright() as p:
        b = await navegador(p)
        nueva = hacer_nueva(b)
        for W, H in ((440, 956), (390, 844), (320, 568)):
            for via in ('esc', 'atras_navegador', 'arrastrar', 'afuera'):
                for k, campo, val in (('ess', 'sEss', '900000'), ('fund', 'sFund', '150000')):
                    ctx, pg, errs = await nueva(W=W, H=H, est=est_base(grp=grp_de(MAQUETA_A)))
                    await pg.click('header [data-action=settings]'); await esperar(pg, 600)
                    await pg.evaluate(f"()=>shSetField('{k}')"); await esperar(pg, 600)
                    e0 = await ver(pg)
                    await pg.fill('#' + campo, val); await esperar(pg, 100)
                    await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()"); await esperar(pg, 100)
                    if via == 'esc':
                        await pg.keyboard.press('Escape')
                    elif via == 'atras_navegador':
                        await pg.evaluate("()=>history.back()")
                    elif via == 'arrastrar':
                        r = await pg.evaluate("()=>{const r=document.querySelector('#sheetBody h3').getBoundingClientRect();return {x:r.left+20,y:r.top+5}}")
                        await Dedo(pg).arrastrar(r['x'], r['y'], r['x'], r['y'] + 160)
                    else:
                        await Dedo(pg).tocar(W / 2, 40)
                    await esperar(pg, 800)
                    e1 = await ver(pg)
                    guardado = await pg.evaluate(f"()=>({{ess:S.essentials,fund:S.fund&&S.fund.monthly}})['{k}']")
                    imprimir(f'ajustes_{k}_{via}', {'W': W, 'hoja': e0['k'], 'pregunta': e1['ask'], 'hoja_abierta': e1['abierta'], 'guardado': guardado,
                                                    'MALO_cerro_sin_preguntar': (not e1['ask']) and (not e1['abierta']), 'errores': errs})
                    await ctx.close()
        await b.close()

asyncio.run(main())
