"""b06 · Atrás del navegador por la pila del PRO: Tu plata › «Cambiar montos…» (pantalla) › círculo de Casa (hoja de color y emoji).
Spec 6v.2 e / 6v.5: «‹ Atrás» y el atrás del navegador cierran una pantalla; si se abrió desde otra, vuelve a la de abajo. 6e7 A: atrás desde otra
pestaña va a Hoy; nunca sale de la app mientras hay algo abierto. Se mide atrás uno por uno, y dos atrás seguidos sin esperar (botón de Android
tocado dos veces)."""
import asyncio
from _b import *  # noqa


async def montar(b, W, H):
    nueva = hacer_nueva(b)
    ctx, pg, errs = await nueva(W=W, H=H, est=est_base(grp=grp_de(MAQUETA_A)))
    await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 500)
    await pg.locator('#view [data-action="bg-split"]').first.click(); await esperar(pg, 700)
    await pg.fill('#bgA_casa', '310000'); await esperar(pg, 100)
    await pg.click('#sheetBody [data-action="bg-color"][data-g="casa"]'); await esperar(pg, 700)
    return ctx, pg, errs


async def main():
    async with async_playwright() as p:
        b = await navegador(p)
        for W, H in ((440, 956), (390, 844), (320, 568)):
            ctx, pg, errs = await montar(b, W, H)
            pasos = [await ver(pg)]
            url0 = pg.url
            for i in range(3):
                await pg.evaluate("()=>history.back()"); await esperar(pg, 900)
                e = await ver(pg); e['url_igual'] = pg.url == url0; pasos.append(e)
            v = [(x['k'], x['tab'], x['abierta']) for x in pasos]
            esperado = [('bgc:casa', 'savings', True), ('bgsplit', 'savings', True), (None, 'savings', False), (None, 'today', False)]
            imprimir('uno_por_uno', {'W': W, 'visto': v, 'esperado': esperado, 'MALO': v != esperado, 'errores': errs})
            await ctx.close()
            # dos atrás seguidos
            ctx, pg, errs = await montar(b, W, H)
            await pg.evaluate("()=>{history.back();history.back();}"); await esperar(pg, 1200)
            e = await ver(pg)
            val = await pg.evaluate("()=>bgDraft?bgDraft.find(g=>g.id==='casa').v:null")
            imprimir('dos_seguidos', {'W': W, 'k': e['k'], 'tab': e['tab'], 'abierta': e['abierta'], 'url': pg.url[-20:], 'hstate': e['hstate'], 'navLevels': e['navLevels'],
                                      'esperado': 'Tu plata sin hoja (bgsplit cerrado)', 'MALO': not (e['tab'] == 'savings' and not e['abierta']), 'errores': errs})
            await ctx.close()
            # «‹ Atrás» de la app y después el del navegador
            ctx, pg, errs = await montar(b, W, H)
            await pg.click('#sheetBody [data-action="bg-c-ok"]'); await esperar(pg, 800)
            e1 = await ver(pg)
            back = pg.locator('#sheet .scr-bar [data-action], #sheet .onb-back').first
            n = await back.count()
            if n:
                await back.click(); await esperar(pg, 900)
            e2 = await ver(pg)
            await pg.evaluate("()=>history.back()"); await esperar(pg, 900)
            e3 = await ver(pg)
            imprimir('listo_luego_atras_app_luego_navegador', {'W': W, 'tras_listo': e1['k'], 'boton_atras': n, 'tras_atras_app': (e2['k'], e2['tab']), 'tras_atras_nav': (e3['k'], e3['tab'], pg.url == url0),
                                                              'MALO': not (e1['k'] == 'bgsplit' and e2['k'] is None and e2['tab'] == 'savings' and e3['tab'] == 'today'), 'errores': errs})
            await ctx.close()
        await b.close()

asyncio.run(main())
