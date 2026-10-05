"""l11 · CONTROL del arreglo 4 (spec 6l S): «La tarjeta con 0 ganados queda con los dos que siguen y «Tu álbum ›»» (plan-final, 4a). Recién salida de
la bienvenida, Progreso muestra las dos cajitas que siguen («Tu plan armado» y «Tus gastos en orden», las de la imagen A4) y la puerta «Tu álbum»
con «0 de 26». Pasa con v7.55 y tiene que seguir pasando (con la tira de v7.57 «al abrir, se ve lo mismo que hoy»)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l10 import logros


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '100000', '50000', '900000')
    R['tarjeta'] = await logros(pg)
    R['ok_las_dos_que_siguen'] = 'Tu plan armado' in R['tarjeta'] and 'Tus gastos en orden' in R['tarjeta']
    R['ok_album_0_de_26'] = bool(re.search(r'Tu álbum\s*0 de 26', R['tarjeta']))
    R['errores'] = errs; await ctx.close(); return R

if __name__ == '__main__':
    correr('l11', caso)
