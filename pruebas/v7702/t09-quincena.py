"""t09-quincena · spec 6t.2: «la quincena del PRO (y1, y2)» se mueve con lo que sale de yearlyMonthly().

390 × 844, español, reloj 28 oct (segunda quincena: h = 2). PRO prendido, «Por quincena» con ₡450,000 del 1 al 15, sin gastos anotados y SIN
deudas (así dA = dB = 0 y la cuenta de 6q N6 queda: q1 = a1 − (e1 + y1); q2 = a2 − (e2 + y2 + fm); y1 = ⌊yr ÷ 2⌋, y2 = yr − y1).
Salario ₡900,000, lo básico ₡400,000 (e1 = e2 = 200,000), ahorro ₡20,000. Gastos del año: Marchamo ₡210,000, Seguro ₡95,001 (marzo) y Regalos
de diciembre ₡120,000.
  a) nada pagado: yr = 17,500 + 7,917 + 10,000 = 35,417 → y1 17,708, y2 17,709 → «Primera» ₡232,292, «Segunda» ₡212,291          (como hoy)
  b) «Ya lo pagué» en Regalos: yr = 25,417 → y1 12,708, y2 12,709 → ₡237,292 y ₡217,291                                        (falla)
  c) «Todavía no lo pagué»: vuelve a a                                                                                         (como hoy)
Las cajitas son #pfQ1 y #pfQ2 de «Tu mes» (6q N7, ya en la v7.70); desde la v7.95 (spec 6an) se leen en la hoja de la quincena (quin_nums). En cada paso también q1 + q2 = lo que te queda (invariante de 6q N6),
y «Tu mes», arriba y Hoy como el modelo.
"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7702 import (base, modelo_mes, leer_todo, textos, revisar_mes, fecha, solo_este, RELOJ, num_de, a_num, money, cerrar_hoja,  # noqa: E402
                    abrir_gasto, quin_nums)

HOY = fecha(RELOJ)
Q_A = 450000


def quincena(M):
    a1 = min(Q_A, M['inc']); a2 = M['inc'] - a1
    e1 = M['ess'] // 2; e2 = M['ess'] - e1
    y1 = M['yr'] // 2; y2 = M['yr'] - y1
    return a1 - (e1 + 0 + y1), a2 - (e2 + 0 + y2 + M['fm'])


def signo(n):
    return ('−' + money(-n)) if n < 0 else money(n)


async def paso(R, k, pg, est, TX):
    await cerrar_hoja(pg)
    L = await leer_todo(pg)
    M = modelo_mes(est, HOY)
    revisar_mes(R, k, L, M, TX)
    q1, q2 = quincena(M)
    v1, v2 = await quin_nums(pg)   # v7.95 · spec 6an: las dos quincenas, de la hoja que abre la cajita de hoy (antes #pfQ1 y #pfQ2)
    R[f'info_{k}_quincena'] = {'vista': [v1, v2], 'modelo': [signo(q1), signo(q2)], 'yr': M['yr']}
    R[f'ok_{k}_quincena_como_el_modelo'] = [v1, v2] == [signo(q1), signo(q2)]
    R[f'ok_{k}_quincena_suma_lo_que_te_queda'] = None not in (a_num(v1), a_num(v2)) and a_num(v1) + a_num(v2) == M['queda']


async def tocar(pg, yid, accion):
    await abrir_gasto(pg, yid)
    b = pg.locator(f'#sheet [data-action={accion}][data-id="{yid}"]')
    ok = await b.count() == 1
    if ok:
        await b.click(); await pg.wait_for_timeout(400)
    return ok


async def caso(nueva):
    R = {}
    est = base(yearly=[{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}, {'id': 's9', 'name': 'Seguro', 'amount': 95001, 'month': 3},
                       {'id': 'r1', 'name': 'Regalos de diciembre', 'amount': 120000, 'month': 12}])
    est['debts'] = []; est['payments'] = []
    est['pro'] = {'on': True, 'g': [], 'q': {'on': True, 'a': Q_A}}
    est = copy.deepcopy(est)
    ctx, pg, errs = await nueva(est=est)
    TX = await textos(pg)
    await paso(R, 'a_nada_pagado', pg, est, TX)
    R['ok_control_a_hay_quincena'] = (await quin_nums(pg))[0] is not None   # v7.95 · spec 6an
    R['ok_b_toca'] = await tocar(pg, 'r1', 'yearly-paid')
    est['yearly'][2]['paid'] = '2026-10-28'
    await paso(R, 'b_regalos_pagado', pg, est, TX)
    R['ok_c_toca'] = await tocar(pg, 'r1', 'yearly-unpaid')
    est['yearly'][2].pop('paid')
    await paso(R, 'c_regalos_de_vuelta', pg, est, TX)
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t09-quincena', caso)
