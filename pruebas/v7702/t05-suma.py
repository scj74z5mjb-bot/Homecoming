"""t05-suma · spec 6t.1 («La suma de las dos es exacta: −a − (fm − a) = −fm»; «con el margen de hoy, −0,5») y 6t.3 («las filas de «Tu mes»
suman exacto lo que te queda»), con céntimos y en los bordes.

390 × 844, español. Ahorro al mes ₡20,000 salvo donde se dice.
  a) A = ₡8,000.50          → dos filas, exacto −₡8,001 (round(a)) y −₡11,999 (fm − round(a)); no vale ₡8,000 + ₡12,000 (6t.3 después
                               de Revisión 1) ni redondear cada uno por su lado (₡8,001 + ₡12,000 = ₡20,001)                         (falla)
  b) A = ₡19,999.40         → dos filas (19,999.40 < 20,000 − 0,5): «Apartado ✓» −₡19,999 y «Por apartar» −₡1                    (falla)
  c) A = ₡19,999.60         → una fila «Apartado ✓» −₡20,000 (dentro del margen de 0,5)                                           (como hoy)
  d) pagos con céntimos: Tarjeta ₡15,000.40 y Préstamo ₡9,999.70 → P = round(25,000.10) = ₡25,000: −₡25,000 y −₡75,001            (falla)
     (v7.109 · spec 6bh.3, K064, pago a medias: el Préstamo, parte ₡40,000 y c = su mínimo ₡40,000, pide máx(40,000 − 10,000,
     ⌈40,000 − 9,999.70⌉) = ₡30,001 y cuenta así en T: T = ₡100,001 y lo que te queda ₡362,499. Antes de la v7.109: −₡75,000)
  e) todo junto, con ahorro al mes ₡20,000.40 (fm = ₡20,000) y pago al mes ₡100,000.40 (D = ₡100,000): A = ₡8,000, P = ₡40,000,
     Regalos de diciembre (₡120,000) pagado el 28 oct y Marchamo sin pagar → deudas −40,000/−60,000, ahorro −8,000/−12,000,
     gastos del año −₡17,500; lo que te queda 900,000 − 400,000 − 100,000 − 20,000 − 17,500 = ₡362,500                            (falla)
En todos: «Te llega al mes» menos todas las filas = el total que se ve = el modelo = arriba = Hoy.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7702 import base, con_ahorro, con_pagos, modelo_mes, leer_todo, textos, revisar_mes, fecha, RELOJ, solo_este  # noqa: E402

HOY = fecha(RELOJ)
# v7.109 · spec 6bh.3 (K064): parte del plan del mes y c (lo que cobra el banco) de las deudas con pagos a medias, a mano desde DEUDAS3 y la bola de
# nieve (mínimos 15,000 + 40,000 + 8,000; lo de más, 37,000, a Visa): Tarjeta BAC 15,000 y c 15,000; Préstamo 40,000 y c 40,000 (debe más que el mínimo)
COBROS = {'d_pagos_con_centimos': {'a': (15000, 15000), 'b': (40000, 40000)}}


def todo():
    e = base(budget=100000.4)
    e['fund']['monthly'] = 20000.4
    e['yearly'] = [{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12},
                   {'id': 'r1', 'name': 'Regalos de diciembre', 'amount': 120000, 'month': 12, 'paid': '2026-10-28'}]
    e = con_ahorro(e, ('2026-10-15', 8000))
    return con_pagos(e, ('a', '2026-10-05', 15000), ('b', '2026-10-15', 25000))


ESC = [
    ('a_medio_colon', lambda: con_ahorro(base(), ('2026-10-15', 8000.5)), 2),
    ('b_casi_justo_abajo', lambda: con_ahorro(base(), ('2026-10-15', 19999.4)), 2),
    ('c_casi_justo_margen', lambda: con_ahorro(base(), ('2026-10-15', 19999.6)), 1),
    ('d_pagos_con_centimos', lambda: con_pagos(base(), ('a', '2026-10-05', 15000.4), ('b', '2026-10-15', 9999.7)), None),
    ('e_todo_junto', todo, None),
]


async def caso(nueva):
    R = {}
    for k, mk, n_ahorro in ESC:
        est = mk()
        ctx, pg, errs = await nueva(est=est)
        TX = await textos(pg)
        L = await leer_todo(pg)
        M = modelo_mes(est, HOY, cobros=COBROS.get(k))
        revisar_mes(R, k, L, M, TX)
        if k == 'a_medio_colon':
            fa = [f['monto'] for f in ((L['mes'] or {}).get('filas') or []) if f['titulo'] == TX['mn_o_fund']]
            R[f'ok_{k}_montos'] = fa == ['−₡8,001', '−₡11,999']
        if k == 'b_casi_justo_abajo':
            fa = [f['monto'] for f in ((L['mes'] or {}).get('filas') or []) if f['titulo'] == TX['mn_o_fund']]
            R[f'ok_{k}_montos'] = fa == ['−₡19,999', '−₡1']
        if k == 'd_pagos_con_centimos':
            R[f'ok_control_{k}_modelo_k064'] = M['D'] == 100001 and M['queda'] == 362499   # 6bh.3: el Préstamo pide ₡30,001
        if k == 'e_todo_junto':
            R[f'ok_control_{k}_modelo'] = M['queda'] == 362500 and M['yr'] == 17500
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t05-suma', caso)
