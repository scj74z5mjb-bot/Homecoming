"""l07 · arreglo 11 (spec 6l S), la tasa supuesta: «…o cuando esa tasa es supuesta («No la sé» …)».
Armá tu plan con la tarjeta más pequeña en «No la sé» (la app supone el tope legal) y un préstamo más grande al 14 % que la persona sí sabe.
Los dos órdenes coinciden (empiezan por la tarjeta), pero que sea «la que cobra más intereses» es un supuesto: el paso 4 dice «Da casi igual
por cuál empecés…» y no «cobra más intereses». Al terminar, Deudas dice «Con tus deudas, los dos órdenes cuestan casi lo mismo en intereses.»."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l06 import al_paso4

DEUDAS = [dict(tipo='card', nombre='Tarjeta Popular', saldo=230000, tasa=None, minimo=15000, dia=5),
          dict(tipo='loan', nombre='Préstamo Coopealianza', saldo=1400000, tasa=14, minimo=55000, dia=20)]


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '100000', '50000', '900000')
    R['ok_llego_al_paso_4'] = await al_paso4(pg, DEUDAS)
    p4 = await txt(pg, '.wiz')
    R['paso4'] = p4
    R['ok_paso4_da_casi_igual'] = 'Da casi igual por cuál empecés' in p4
    R['ok_paso4_sin_cobra_mas_intereses'] = 'cobra más intereses' not in p4
    R['ok_termino'] = await terminar_wiz(pg)
    pc = await plan_card(pg) or {'todo': '', 'parrafos': []}
    R['tu_plan'] = pc['parrafos']
    # v7.61 (spec cierre de v7.60, punto 9): los dos órdenes empiezan por la tarjeta y dan el mismo plan: no sale nada del orden; Tu plan dice cuándo terminás (lo de más es ₡0: no sale «Lo de más va a»)
    R['ok_deudas_cuestan_casi_lo_mismo'] = await orden_oculto(pg) and 'cuestan casi lo mismo' not in pc['todo'] and await orden_dice(pg, None)
    R['ok_deudas_sin_tambien_la_mas_cara'] = 'también es la más cara' not in pc['todo']
    R['errores'] = errs; await ctx.close(); return R

if __name__ == '__main__':
    correr('l07', caso)
