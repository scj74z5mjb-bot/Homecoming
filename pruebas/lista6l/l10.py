"""l10 · arreglo 4, la frase (spec 6l S): «Se quita «Tu primer sticker llega con tu primer pago»: contradice las dos cajitas que muestra, que se
ganan sin pagar.» Recién salida de la bienvenida (0 stickers), Progreso: la tarjeta de logros no tiene esa frase, ni en español ni en inglés
(«Your first sticker arrives with your first payment»). La tira que se desliza es de v7.57: aquí no se prueba."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *


async def logros(pg):
    await ir(pg, 'progress')
    return await pg.evaluate("""()=>{const c=document.getElementById('stkCard')||[...document.querySelectorAll('#view section')].find(s=>s.querySelector('.stk-tira,[data-action=album]'));
      return c?c.innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim():''}""")


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '100000', '50000', '900000')
    R['tarjeta_es'] = await logros(pg)
    R['ok_hay_tarjeta'] = bool(R['tarjeta_es'])
    R['ok_es_sin_la_frase'] = 'Tu primer sticker llega con tu primer pago' not in R['tarjeta_es'] and 'primer sticker' not in await txt(pg, '#view')
    R['errores'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True, locale='en-US')
    await bienvenida(pg, '100000', '50000', '900000', ingles=True)
    R['tarjeta_en'] = await logros(pg)
    R['ok_en_sin_la_frase'] = bool(R['tarjeta_en']) and 'Your first sticker arrives with your first payment' not in R['tarjeta_en'] and 'first sticker' not in await txt(pg, '#view')
    R['errores_en'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('l10', caso)
