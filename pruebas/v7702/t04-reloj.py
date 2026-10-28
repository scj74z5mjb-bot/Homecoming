"""t04-reloj · spec 6t.2: el gasto de cada año pagado vuelve a restar el 1 del mes siguiente a su mes de cobro (reloj fijo en el último día y el primero).

390 × 844, español. Gastos del año: Regalos de diciembre ₡120,000 (diciembre) y Seguro ₡60,000 (marzo), cada año. Reloj a las 10:00 de Costa Rica.
  a) Regalos pagado el 28 oct 2026, reloj 28 oct 2026  → resta ₡0: «Gastos del año» −₡5,000 (solo Seguro)                    (falla)
  b) Regalos pagado el 28 oct 2026, reloj 31 dic 2026  → todavía ₡0: −₡5,000; la fila de Regalos «Pagado ✓», sin «al mes»    (falla)
  c) Regalos pagado el 28 oct 2026, reloj 1 ene 2027   → vuelve: −₡15,000; la fila de Regalos con «diciembre» y «₡10,000 al mes»  (como hoy)
  d) Seguro pagado el 20 feb 2027, reloj 31 mar 2027   → ₡0: −₡10,000 (solo Regalos)                                           (falla)
  e) Seguro pagado el 20 feb 2027, reloj 1 abr 2027    → vuelve: −₡15,000                                                     (como hoy)
  f) Regalos pagado el 15 dic 2025 (el ciclo pasado), reloj 28 oct 2026 → resta: −₡15,000; sin «Pagado ✓»                  (como hoy)
En cada uno: filas = modelo, suma exacta, «Lo que te queda» en Tu mes, arriba y Hoy, la cajita «Apartá al mes» de la tarjeta, la lista y la
cajita «Apartá al mes» de la hoja del gasto pagado (F6: ₡0 mientras está pagado en el ciclo; si no, su monto ÷ 12).
Lo que esperar sale de anual_pagado() (la regla de 6t.2 escrita aquí) y del ejemplo de 6t.2 (diciembre, pagado el 28 oct: ₡0 hasta el 31 dic,
₡10,000 desde el 1 ene).
"""
import importlib.util, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7702 import (base, modelo_mes, leer_todo, textos, revisar_mes, fecha, solo_este, abrir_gasto, hoja_apartar, cerrar_hoja, money,  # noqa: E402
                    jsround, anual_pagado)

_s = importlib.util.spec_from_file_location('t03', os.path.join(os.path.dirname(os.path.abspath(__file__)), 't03-anio.py'))
t03 = importlib.util.module_from_spec(_s); _s.loader.exec_module(t03)


def anual(r_paid=None, s_paid=None):
    r = {'id': 'r1', 'name': 'Regalos de diciembre', 'amount': 120000, 'month': 12}
    s = {'id': 's1', 'name': 'Seguro', 'amount': 60000, 'month': 3}
    if r_paid:
        r['paid'] = r_paid
    if s_paid:
        s['paid'] = s_paid
    return [r, s]


ESC = [   # (clave, reloj, gastos del año, al mes esperado según el ejemplo de 6t.2)
    ('a_28oct', '2026-10-28T10:00:00-06:00', anual(r_paid='2026-10-28'), 5000),
    ('b_31dic', '2026-12-31T10:00:00-06:00', anual(r_paid='2026-10-28'), 5000),
    ('c_1ene', '2027-01-01T10:00:00-06:00', anual(r_paid='2026-10-28'), 15000),
    ('d_31mar', '2027-03-31T10:00:00-06:00', anual(s_paid='2027-02-20'), 10000),
    ('e_1abr', '2027-04-01T10:00:00-06:00', anual(s_paid='2027-02-20'), 15000),
    ('f_ciclo_pasado', '2026-10-28T10:00:00-06:00', anual(r_paid='2025-12-15'), 15000),
]


async def caso(nueva):
    R = {}
    for k, reloj, an, esperado in ESC:
        est = base(yearly=an)
        hoy = fecha(reloj)
        t03.HOY = hoy
        M = modelo_mes(est, hoy)
        R[f'ok_control_{k}_modelo_igual_al_ejemplo'] = M['yr'] == esperado   # el modelo de la prueba contra los números de 6t.2
        ctx, pg, errs = await nueva(est=est, reloj=reloj)
        R[f'info_{k}_fecha_en_la_app'] = await pg.evaluate("()=>{const d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()}")
        TX = await textos(pg)
        L = await leer_todo(pg)
        revisar_mes(R, k, L, M, TX)
        await t03.revisar_filas_anio(R, k, pg, L, est, TX)
        for y in est['yearly']:   # 6t.2, F6: la cajita «Apartá al mes» de la hoja dice ₡0 si está pagado en este ciclo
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
    solo_este('t04-reloj', caso)
