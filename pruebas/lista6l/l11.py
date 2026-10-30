"""l11 · CONTROL del arreglo 4 (spec 6l S): «La tarjeta con 0 ganados queda con los dos que siguen y «Tu álbum ›»» (plan-final, 4a). Recién salida de
la bienvenida, Progreso muestra las dos cajitas que siguen («Tu plan armado» y «Tus gastos en orden», las de la imagen A4) y la puerta «Tu álbum»
con «0 de 26». Pasa con v7.55 y tiene que seguir pasando (con la tira de v7.57 «al abrir, se ve lo mismo que hoy»).
Desde la v7.82 (spec 6w.8, P054) no hay tira: queda la fila «Tus logros» con «0 de 26»."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l10 import logros


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '100000', '50000', '900000')
    R['tarjeta'] = await logros(pg)
    # v7.82 · spec 6w.8 (P054, Wilmer 30 oct 04:22:28Z): la tira con «los dos que siguen» se cambió por la fila «Tus logros · 0 de 26 ›»
    R['ok_fila_tus_logros_0_de_26'] = bool(re.search(r'Tus logros\s*0 de 26', R['tarjeta']))
    R['ok_sin_tira'] = await pg.evaluate("()=>!document.getElementById('stkTira')&&!document.querySelector('#view .stk-tira')")
    R['errores'] = errs; await ctx.close(); return R

if __name__ == '__main__':
    correr('l11', caso)
