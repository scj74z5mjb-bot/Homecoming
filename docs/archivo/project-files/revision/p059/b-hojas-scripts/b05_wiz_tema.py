"""b05 · Armá tu plan, paso de deudas con una deuda a medio escribir (nombre y saldo, sin «Guardar»):
 (a) Ajustes (el engranaje) › Tema › Oscuro › atrás, atrás;  (b) Ajustes › Idioma › English › atrás, atrás;  (c) el botón de tema del encabezado;
 (d) recargar.  ¿Sigue en Armá tu plan, en el mismo paso, con lo escrito?
CLAUDE.md: «Tocar el tema o recargar nunca saca al usuario de la bienvenida ni del armado del plan». Spec v7.12 (línea 4416): «tema dos veces en
cada pantalla (… cada paso de Armá tu plan) sin cambiar de pantalla ni perder datos»."""
import asyncio
from _b import *  # noqa

LEER = "()=>[...document.querySelectorAll('#view input')].filter(i=>i.offsetParent).map(i=>({id:i.id,v:i.value}))"


async def al_paso_deudas(pg):
    await pg.evaluate("()=>{S.planDone=false;S.debts=[];save(true);wizOpen();}"); await esperar(pg, 700)
    for _ in range(4):
        ins = await pg.evaluate(LEER)
        if any(('wName' in i['id'] or 'Name' in i['id']) for i in ins):
            return ins
        nx = pg.locator('#view [data-action="wiz-next"]:visible').first
        if await nx.count() == 0:
            break
        await nx.click(); await esperar(pg, 600)
    return await pg.evaluate(LEER)


async def main():
    async with async_playwright() as p:
        b = await navegador(p)
        nueva = hacer_nueva(b)
        for W, H in ((440, 956), (390, 844), (320, 568)):
            for via in ('boton_tema', 'boton_tema_dos_veces', 'recargar'):
                ctx, pg, errs = await nueva(W=W, H=H, est=est_base(grp=grp_de(MAQUETA_A)))
                ins = await al_paso_deudas(pg)
                e0 = await ver(pg)
                txt = [i for i in ins if i['id']]
                # llenar los dos primeros campos visibles: nombre y saldo
                escritos = {}
                for i in txt[:2]:
                    v = 'Tarjeta Prueba' if not escritos else '250000'
                    await pg.fill('#' + i['id'], v); escritos[i['id']] = v
                await esperar(pg, 100)
                if via == 'ajustes_tema':
                    await pg.click('header [data-action=settings]'); await esperar(pg, 700)
                    await pg.evaluate("()=>shSetField('theme')"); await esperar(pg, 500)
                    await pg.click('#sheetBody [data-action="theme-set"][data-t="dark"]'); await esperar(pg, 500)
                    await pg.evaluate("()=>history.back()"); await esperar(pg, 700)
                    await pg.evaluate("()=>history.back()"); await esperar(pg, 700)
                elif via == 'ajustes_idioma':
                    await pg.click('header [data-action=settings]'); await esperar(pg, 700)
                    await pg.evaluate("()=>shSetField('lang')"); await esperar(pg, 500)
                    await pg.click('#sheetBody [data-action="lang"][data-l="en"]'); await esperar(pg, 500)
                    await pg.evaluate("()=>history.back()"); await esperar(pg, 700)
                    await pg.evaluate("()=>history.back()"); await esperar(pg, 700)
                elif via.startswith('boton_tema'):
                    for _ in range(2 if via.endswith('veces') else 1):
                        await pg.locator('header [data-action=theme]').first.click(); await esperar(pg, 700)
                else:
                    await pg.reload(); await esperar(pg, 1200)
                e1 = await ver(pg)
                ahora = {i['id']: i['v'] for i in await pg.evaluate(LEER)}
                perdidos = {k: (v, ahora.get(k)) for k, v in escritos.items() if ahora.get(k) != v}
                imprimir('wiz_' + via, {'W': W, 'antes': e0['wiz'], 'despues': e1['wiz'], 'hoja': e1['k'], 'escritos': escritos, 'perdidos': perdidos,
                                        'MALO': bool(perdidos) or e1['wiz'] != e0['wiz'], 'errores': errs})
                await ctx.close()
        await b.close()

asyncio.run(main())
