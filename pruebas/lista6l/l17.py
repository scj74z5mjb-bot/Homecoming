"""l17 · CONTROL de D9 (v7.64: el monto y la línea de cuotas ya no van en Hoy, 6m.1 g; se prueba que no estén y que la cuenta siga) (spec 6l S y 6l A, Minicuotas D2): con una deuda con intereses, las compras a cuotas siguen fuera de las horas de Hoy.
Lo que te llega 750,000; una tarjeta de ₡300,000 al 36 % y las mismas compras a cuotas (₡720,000): Hoy dice 69 h y ₡300,000, con la línea
«Más ₡720,000 en compras a cuotas, sin intereses: no entran en estas horas.». Pasa con v7.55 y tiene que seguir pasando."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l16 import CUOTAS, horas_hoy, hoy_y_hoja_de_horas


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await inyectar(pg, estado(CUOTAS + [deuda('t1', 'Tarjeta BAC', 'card', 300000, 15000, 10, apr=36)], salary=750000, budget=140000, essentials=300000))
    t_, h = await horas_hoy(pg)
    R['tarjeta_horas'] = t_
    R['ok_69_horas'] = h == 69
    # v7.64 · spec 6m.1 g: «{monto} · a {hourly} la hora» (hours_sub) y la línea de las compras a cuotas (hours_cuo) se fueron de Hoy; las cuentas no cambian (8f 3). La cajita sigue en 69 h (sin las cuotas);
    # lo que se pierde es la explicación: la hoja que abre cuenta todo lo que debés (con las cuotas, 235 h), como Deudas (6l D2), y ya no hay línea que lo diga.
    hoy, hj = await hoy_y_hoja_de_horas(pg)
    R['info_hoja_de_horas'] = hj[:140]
    R['ok_sin_monto_en_hoy'] = '₡300,000' not in t_ and '₡' not in t_ and 'a la hora de trabajo' not in hoy   # el monto ya no va en la cajita ni en Hoy
    R['ok_sin_linea_de_cuotas'] = 'no entran en estas horas' not in hoy and 'en compras a cuotas' not in hoy   # la línea ya no está en Hoy
    R['ok_hoja_cuenta_las_cuotas'] = '₡1,020,000 Debés en total 235 h de trabajo' in hj or 'Debés en total ₡1,020,000 235 h de trabajo' in hj  # v8 (6v8.3): en el centro del anillo el rótulo va arriba del monto   # el control sigue: las cuotas sí cuentan en el total; solo la cajita de Hoy las deja fuera (69 h)
    R['errores'] = errs; await ctx.close(); return R

if __name__ == '__main__':
    correr('l17', caso)
