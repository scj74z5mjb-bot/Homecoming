"""t08-bordes · los bordes que pidió Revisión 1 (6t.3): menos de 0,5 (F3), el redondeo de monto ÷ 12 (m3) y el pago el último día del mes de
cobro (m4). Con la hoja del gasto (F6).

390 × 844, español.
  a) F3 en colones: ₡0.30 apartados de ₡20,000 → round(a) = 0: una fila «Por apartar» −₡20,000                          (como hoy: pasa)
  b) F3 en dólares (el ejemplo del informe): $0.30 de $50 → una fila «Por apartar» −$50                                (como hoy: pasa)
  c) en dólares, $0.60 de $50 → round(a) = 1: dos filas «Apartado ✓» −$1 y «Por apartar» −$49                         (falla)
  d) F3 en deudas: un pago de ₡0.40 a la Tarjeta → P = round(0.40) = 0: una fila «Por pagar» −₡100,000                  (como hoy: pasa)
  e) m3: Seguro ₡95,001 (marzo, sin pagar) y Marchamo ₡210,000 → round(7,916.75) + 17,500 = ₡25,417 al mes (con Math.floor: ₡25,416)
                                                                                                                         (como hoy: pasa)
  f) m4: Regalos de diciembre (₡120,000) pagado el 31 dic 2026, reloj 31 dic 2026 → pagado en este ciclo: ₡0 (solo Marchamo, −₡17,500);
     la hoja dice «Apartá al mes» ₡0                                                                                    (falla)
  g) m4: lo mismo, reloj 1 ene 2027 → el pago del 31 dic era del ciclo que terminó: vuelve, −₡27,500; la hoja ₡10,000     (como hoy: pasa)
  h) m4: Seguro (₡60,000, marzo) pagado el 31 mar 2027, reloj 31 mar 2027 → ₡0 (−₡17,500)                               (falla)
  i) m4: lo mismo, reloj 1 abr 2027 → vuelve, −₡22,500                                                                   (como hoy: pasa)
  j) m3 con un gasto pagado: Seguro ₡95,001 y Regalos pagado el 28 oct 2026 → −₡25,417 (Regalos no resta)                (falla)
Los que pasan con la v7.70.1 son los que tienen que seguir pasando y tumban a un constructor con Math.floor (e) o que cuenta el pago del
último día para el ciclo siguiente (g, i).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7702 import (base, con_ahorro, con_pagos, deuda, estado, modelo_mes, leer_todo, textos, revisar_mes, fecha, solo_este, RELOJ,  # noqa: E402
                    abrir_gasto, hoja_apartar, cerrar_hoja, money, jsround, anual_pagado)
import importlib.util  # noqa: E402
_s = importlib.util.spec_from_file_location('t03', os.path.join(os.path.dirname(os.path.abspath(__file__)), 't03-anio.py'))
t03 = importlib.util.module_from_spec(_s); _s.loader.exec_module(t03)

MARCHAMO = {'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}


def dolares(A):
    e = estado([deuda('a', 'Tarjeta', 'card', 3000, 60, 5, apr=36), deuda('b', 'Préstamo', 'loan', 9000, 150, 15, apr=20)],
               cur='$', salary=2000, essentials=900, budget=300, fund={'balance': 100, 'monthly': 50, 'log': [{'id': 'f1', 'date': '2026-09-10', 'amount': 100}]},
               yearly=[], name='Ana', nameAsked=True)
    e['swHint'] = True
    return con_ahorro(e, ('2026-10-15', A))


def anual(*ys):
    return base(yearly=[dict(MARCHAMO)] + [dict(y) for y in ys])


R1 = {'id': 'r1', 'name': 'Regalos de diciembre', 'amount': 120000, 'month': 12}
S1 = {'id': 's1', 'name': 'Seguro', 'amount': 60000, 'month': 3}
S95 = {'id': 's9', 'name': 'Seguro', 'amount': 95001, 'month': 3}

ESC = [   # (clave, reloj, estado)
    ('a_f3_colones', RELOJ, lambda: con_ahorro(base(), ('2026-10-15', 0.3))),
    ('b_f3_dolares', RELOJ, lambda: dolares(0.3)),
    ('c_dolares_un_dolar', RELOJ, lambda: dolares(0.6)),
    ('d_f3_deudas', RELOJ, lambda: con_pagos(base(), ('a', '2026-10-05', 0.4))),
    ('e_m3_redondeo', RELOJ, lambda: anual(S95)),
    ('f_m4_31dic', '2026-12-31T10:00:00-06:00', lambda: anual(dict(R1, paid='2026-12-31'))),
    ('g_m4_1ene', '2027-01-01T10:00:00-06:00', lambda: anual(dict(R1, paid='2026-12-31'))),
    ('h_m4_31mar', '2027-03-31T10:00:00-06:00', lambda: anual(dict(S1, paid='2027-03-31'))),
    ('i_m4_1abr', '2027-04-01T10:00:00-06:00', lambda: anual(dict(S1, paid='2027-03-31'))),
    ('j_m3_con_pagado', RELOJ, lambda: anual(S95, dict(R1, paid='2026-10-28'))),
]
ESPERADO_YR = {'e_m3_redondeo': 25417, 'f_m4_31dic': 17500, 'g_m4_1ene': 27500, 'h_m4_31mar': 17500, 'i_m4_1abr': 22500, 'j_m3_con_pagado': 25417}


async def caso(nueva):
    R = {}
    for k, reloj, mk in ESC:
        est = mk()
        hoy = fecha(reloj)
        t03.HOY = hoy
        M = modelo_mes(est, hoy)
        if k in ESPERADO_YR:
            R[f'ok_control_{k}_modelo'] = M['yr'] == ESPERADO_YR[k]   # el modelo contra la cuenta escrita a mano en este archivo
        ctx, pg, errs = await nueva(est=est, reloj=reloj)
        TX = await textos(pg)
        L = await leer_todo(pg)
        revisar_mes(R, k, L, M, TX)
        if est.get('yearly'):
            await t03.revisar_filas_anio(R, k, pg, L, est, TX)
            for y in est['yearly']:
                if y.get('paid'):
                    await abrir_gasto(pg, y['id'])
                    v = await hoja_apartar(pg)
                    R[f'info_{k}_hoja_apartar_{y["id"]}'] = v
                    R[f'ok_{k}_hoja_apartar_{y["id"]}'] = v == money(0 if anual_pagado(y, hoy) else jsround(y['amount'] / 12))
                    await cerrar_hoja(pg)
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t08-bordes', caso)
