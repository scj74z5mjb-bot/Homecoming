"""l26 · CONTROL del arreglo 11 (spec 6l S): «…cuando ESA tasa es supuesta»: la tasa máxima, la de arriba. Propuesta del crítico (c03).
Bienvenida 100,000 / 20,000; en Deudas, «+ Agregar una deuda»: Tarjeta 10,000 al 30 % que la persona dio. Queda «Faltan de anotar» 90,000 con el
20 % supuesto, que NO está arriba: lo de arriba (30 %, dado, sin empate) es claro. Deudas sigue con «…la más pequeña también es la más cara.
Elegí cualquiera.» y «La más cara primero» con «Primero Tarjeta, la más cara (30% al año)…». Pasa con v7.55; atrapa una versión que calla
«la que cobra más» apenas haya una tasa supuesta en cualquier deuda."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l08 import agregar_deuda


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta', '10000', '2000', '30', '10')
    R['filas'] = await filas_deudas(pg)
    R['ok_queda_faltan_de_anotar'] = any(n == 'Faltan de anotar' for n, s in R['filas'])
    pc = await plan_card(pg) or {'todo': '', 'parrafos': []}; R['tu_plan'] = pc['parrafos']
    # v7.61 (spec cierre de v7.60, punto 9): antes «Con tus deudas, los dos órdenes dan lo mismo: la más pequeña también es la más cara. Elegí cualquiera.» y «Primero Tarjeta, la más cara (30% al año)…»;
    # esas frases se fueron: los dos órdenes dan el mismo plan, no sale nada del orden, y Tu plan dice cuándo terminás (lo de más es ₡0: no sale «Lo de más va a»)
    R['ok_deudas_la_mas_cara'] = await orden_oculto(pg) and 'también es la más cara' not in pc['todo'] and await orden_dice(pg, None)
    await camino(pg, 'avalanche')
    pc = await plan_card(pg) or {'todo': '', 'parrafos': []}
    linea = await linea_orden(pg); R['linea_mas_cara_primero'] = linea
    R['ok_linea_la_mas_cara'] = await orden_dice(pg, None) and 'la más cara' not in linea and '30%' not in linea
    R['errores'] = errs; await ctx.close(); return R

if __name__ == '__main__':
    correr('l26', caso)
