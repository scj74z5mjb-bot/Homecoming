"""l17 · CONTROL de D9 (spec 6l S y 6l A, Minicuotas D2): con una deuda con intereses, las compras a cuotas siguen fuera de las horas de Hoy.
Lo que te llega 750,000; una tarjeta de ₡300,000 al 36 % y las mismas compras a cuotas (₡720,000): Hoy dice 69 h y ₡300,000, con la línea
«Más ₡720,000 en compras a cuotas, sin intereses: no entran en estas horas.». Pasa con v7.55 y tiene que seguir pasando."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l16 import CUOTAS, horas_hoy


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await inyectar(pg, estado(CUOTAS + [deuda('t1', 'Tarjeta BAC', 'card', 300000, 15000, 10, apr=36)], salary=750000, budget=140000, essentials=300000))
    t_, h = await horas_hoy(pg)
    R['tarjeta_horas'] = t_
    R['ok_69_horas'] = h == 69
    R['ok_300000'] = '₡300,000 ·' in t_
    R['ok_linea_de_cuotas'] = 'Más ₡720,000 en compras a cuotas, sin intereses: no entran en estas horas.' in t_
    R['errores'] = errs; await ctx.close(); return R

if __name__ == '__main__':
    correr('l17', caso)
