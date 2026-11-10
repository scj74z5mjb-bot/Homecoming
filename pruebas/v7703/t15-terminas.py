"""t15-terminas · spec 6t.7 Revisión 3 (b): «Terminás», monthEnd y «Lo de más va a» no cambian con 6t.7 (la fila ya estaba pagada).

390 × 844, español, reloj 2 oct 2026. En Deudas, «Tu plan»: «Terminás todo en unos {n} meses.» y «Lo de más va a {nombre}.».
Los números son los de la v7.70.2 (medidos en pantalla al escribir esta prueba) y los de Revisión 3 («planEndQ da 15 meses en X29, igual en
la app y en las tres copias con la regla»; salidas v0 y v2 de sonda_6t7.py: termina.m 15, 15 y 13):
  a) X29 → 15 meses, «Lo de más va a Tarjeta BAC»;
  b) X29 con el Préstamo sin pagar → 15 meses, Tarjeta BAC;
  c) «Sí, era todo» y después ₡0 (el estado de t13, escrito como en Revisión 3: Tarjeta BAC en ₡0 con ₡15,000 all: 1 y ₡15,000) → 13 meses
     (la v7.70.2 y la copia v2 dicen lo mismo), «Lo de más va a Visa» (la v7.70.2).
Pasa con la v7.70.2 (es lo que no debe cambiar).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (x29, sin_pago, con_deuda, base, pago, OCT1, RELOJ67, leer_plan, solo_este)  # noqa: E402


def si_y_cero():
    e = con_deuda(base(), 'a', balance=0)
    m = pago('q1', 'a', OCT1, 15000); m['all'] = 1
    e['payments'] += [m, pago('q1b', 'a', '2026-10-02', 15000), pago('q2', 'b', OCT1, 40000)]
    return e


# v7.113 · spec 6bl.3 (meses de calendario): «Terminás todo en unos {n} meses» dice los meses del plan − 1: 15 → 14 y 13 → 12 (el plan, planEndQ.m, sigue siendo de 15 y 13 meses)
ESP = [('a_x29', x29, 14, 'Tarjeta BAC'), ('b_prestamo', lambda: sin_pago(x29(), 'q2'), 14, 'Tarjeta BAC'), ('c_si_y_cero', si_y_cero, 12, 'Visa')]


async def caso(nueva):
    R = {}
    for k, mk, meses, mas in ESP:
        ctx, pg, errs = await nueva(est=mk(), reloj=RELOJ67)
        p = await leer_plan(pg)
        R[f'info_{k}_plan'] = p
        R[f'ok_{k}_terminas_{meses}_meses'] = p['meses'] == meses
        if mas:
            R[f'ok_{k}_lo_de_mas_va_a_{mas.replace(" ", "_")}'] = p['mas_a'] == mas
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t15-terminas', caso)
