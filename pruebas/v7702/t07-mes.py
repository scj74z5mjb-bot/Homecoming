"""t07-mes · spec 6t.1 después de Revisión 1 (F2, Wilmer «Mes»): P = lo pagado en el MES DE CALENDARIO (del día 1 a hoy, pagos sin «extra»,
también los de deudas quitadas), no desde el último día de pago. Lo que te queda no cambia (con deudas con saldo resta D).

390 × 844, español. Tres deudas, D = ₡100,000. Los pagos se anotan a la Tarjeta BAC o al Préstamo (nunca alcanzan su parte entera, así que
ninguna «todas pagadas»).
  a) día de pago 15, hoy 14 oct: ₡7,000 el 20 set (después del día de pago de setiembre) y ₡10,000 el 10 oct → P = ₡10,000:
     «Pagado ✓» −₡10,000 y «Por pagar» −₡90,000 (desde el día de pago serían ₡17,000)                                    (falla)
  b) día de pago 15, hoy 20 oct: ₡10,000 el 10 oct (antes del día de pago) y ₡5,000 el 17 oct (después) → P = ₡15,000:
     −₡15,000 y −₡85,000 (desde el día de pago serían ₡5,000)                                                            (falla)
  c) día de pago 30, hoy 28 oct: ₡6,000 el 30 set (el día de pago, en setiembre) y ₡9,000 el 5 oct → P = ₡9,000: −₡9,000 y −₡91,000   (falla)
  d) día de pago 30, hoy 15 ene 2027: solo ₡6,000 el 31 dic 2026 → P = ₡0: una fila «Por pagar» −₡100,000, como hoy
     (el caso del informe de Revisión: desde el día de pago saldría «Pagado ✓ −₡6,000»)                                   (como hoy: pasa)
  e) d más ₡4,000 el 5 ene 2027 → P = ₡4,000: −₡4,000 y −₡96,000                                                         (falla)
  f) día de pago 30, hoy 28 oct: ₡10,000 el 12 oct a una deuda quitada («Celular», ya no está en la lista) → P = ₡10,000:
     −₡10,000 y −₡90,000                                                                                                  (falla)
  g) día de pago 15, hoy 20 oct: un pago «extra» de ₡20,000 el 18 oct y ₡10,000 normal el 10 → P = ₡10,000: −₡10,000 y −₡90,000   (falla)
En todos: filas = modelo, la pareja suma exacto D, suma exacta, lo que te queda, arriba y Hoy.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7702 import base, con_pagos, modelo_mes, leer_todo, textos, revisar_mes, fecha, solo_este, pago  # noqa: E402


def quitada():
    e = base()
    x = pago('pz', 'z', '2026-10-12', 10000, 0)
    x['name'] = 'Celular'
    e['payments'].append(x)
    return e


ESC = [   # (clave, reloj, estado, dos filas)
    ('a_dia15_antes', '2026-10-14T10:00:00-06:00', lambda: con_pagos(base(payday=15), ('a', '2026-09-20', 7000), ('a', '2026-10-10', 10000)), True),
    ('b_dia15_despues', '2026-10-20T10:00:00-06:00', lambda: con_pagos(base(payday=15), ('a', '2026-10-10', 10000), ('b', '2026-10-17', 5000)), True),
    ('c_dia30_setiembre', '2026-10-28T10:00:00-06:00', lambda: con_pagos(base(payday=30), ('a', '2026-09-30', 6000), ('b', '2026-10-05', 9000)), True),
    ('d_31dic_15ene', '2027-01-15T10:00:00-06:00', lambda: con_pagos(base(payday=30), ('a', '2026-12-31', 6000)), False),
    ('e_31dic_y_enero', '2027-01-15T10:00:00-06:00', lambda: con_pagos(base(payday=30), ('a', '2026-12-31', 6000), ('b', '2027-01-05', 4000)), True),
    ('f_deuda_quitada', '2026-10-28T10:00:00-06:00', quitada, True),
    ('g_dia15_con_extra', '2026-10-20T10:00:00-06:00', lambda: con_pagos(base(payday=15), ('a', '2026-10-10', 10000), ('c', '2026-10-18', 20000, True)), True),
]


async def caso(nueva):
    R = {}
    for k, reloj, mk, dos in ESC:
        est = mk()
        hoy = fecha(reloj)
        M = modelo_mes(est, hoy)
        R[f'info_{k}_P_mes_y_P_desde_el_dia_de_pago'] = [M['P'], M['P_ciclo']]
        ctx, pg, errs = await nueva(est=est, reloj=reloj)
        TX = await textos(pg)
        L = await leer_todo(pg)
        revisar_mes(R, k, L, M, TX)
        fd = [f for f in ((L['mes'] or {}).get('filas') or []) if f['titulo'] == TX['mn_o_debts']]
        R[f'ok_{k}_{"dos_filas" if dos else "una_fila"}'] = len(fd) == (2 if dos else 1)
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t07-mes', caso)
