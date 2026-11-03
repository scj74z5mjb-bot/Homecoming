"""t14-parte-completa · spec 6t.7 Revisión 3 punto 1: con la parte completa o de más, la fila queda como hoy (pesa su parte en la quincena).

390 × 844, español, reloj 2 oct 2026. X29 pero Visa terminó con su parte o más (lo de más es interés: el capital sigue siendo ₡1,000, así
su parte sigue siendo ₡1,033):
  a) Visa ₡1,033 (₡33 de interés): lo pagado ₡100,000 = D → «Pagadas este mes ✓ −₡100,000», ₡362,500;
  b) Visa ₡1,200 (₡200 de interés): lo pagado ₡100,167 ≥ D → una fila «Pagadas este mes ✓ −₡100,000», ₡362,500 (resto 1,033 − 1,200 < 1: nada);
  c) la quincena con una deuda que terminó con MÁS que su parte (Revisión 3 punto 2: «Con all:true siempre, pesaría lo pagado y la quincena
     cambiaría para esas deudas»). Con una deuda en ₡0 el pago de más se guarda como interés y la parte sube con él (en a y b la parte
     es lo pagado), así que hace falta una deuda cuya parte del plan sea menos que su saldo: avalancha, Visa al 10 % (lo de más va a Tarjeta
     BAC, 36 %), Visa vence el 10 y se paga entera el 1 (₡30,000, sin interés: queda en ₡0); Tarjeta BAC vence el 5 y el Préstamo el 20, los
     dos sin pagar. La parte de Visa (lo que no es de Tarjeta BAC ni del Préstamo en «Pagos de este mes») es menos que los ₡30,000 pagados
     (control). Visa pesa su parte, no lo pagado: dA = Tarjeta BAC + la parte de Visa = D − Préstamo = ₡60,000, dB = ₡40,000; Sale
     ₡268,750 / ₡268,750; Queda ₡181,250 / ₡181,250. Con la marca siempre, dA sería Tarjeta BAC + ₡30,000.
Es lo que no debe cambiar: pasa con la v7.70.2.

v7.94 · spec 6ak.1 reemplaza 6y.1: una fila sin marca pagada de más cuenta lo pagado (D = Σ máx(parte, pagado) − rest) y pesa lo pagado en la quincena:
  b) Visa ₡1,200: D = 100,000 − 1,033 + 1,200 = ₡100,167 → «Pagadas este mes ✓ −₡100,167»; lo que te queda 362,500 − 167 = ₡362,333;
  c) Visa pagó ₡30,000 de una parte de ₡8,000 (su mínimo; Tarjeta BAC 52,000 y Préstamo 40,000): D = 52,000 + 40,000 + 30,000 = ₡122,000, lo que te queda ₡340,500;
     dA = 52,000 + 30,000 = ₡82,000, dB = ₡40,000; Sale ₡290,750 / ₡268,750; Queda ₡159,250 / ₡181,250 (suman 340,500).
  (con la v7.92: b ₡100,000 y ₡362,500; c dA = 60,000 y 268,750 / 268,750, 181,250 / 181,250)
"""
import importlib.util, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (x29, base, leer_pagos, a_num, sin_pago, con_deuda, con_quincena, pago, OCT1, PARTES_X29, RELOJ67, HOY67, revisar_67, filas_deudas_vistas, textos,  # noqa: E402
                    solo_este)

_s = importlib.util.spec_from_file_location('t09q', os.path.join(os.path.dirname(os.path.abspath(__file__)), 't09-quincena.py'))
t09 = importlib.util.module_from_spec(_s); _s.loader.exec_module(t09)


def visa(e, total, interes):
    e = sin_pago(e, 'q3')
    e['payments'].append(pago('q3', 'c', OCT1, total, interes))
    return e


async def caso(nueva):
    R = {}
    # v7.94 · spec 6ak.1 reemplaza 6y.1: b_de_mas era D = 100,000 y ₡362,500 (la fila pagada de más contaba su parte); ahora cuenta lo pagado
    for k, tot, it, done, D_, queda_ in (('a_justa', 1033, 33, '−₡100,000', 100000, 362500), ('b_de_mas', 1200, 200, '−₡100,167', 100167, 362333)):
        est = visa(x29(), tot, it)
        ctx, pg, errs = await nueva(est=est, reloj=RELOJ67)
        TX = await textos(pg)
        M, L = await revisar_67(R, k, pg, est, HOY67, PARTES_X29, todas=True)
        R[f'ok_control_{k}_modelo'] = M['D'] == D_ and M['queda'] == queda_ and M['restos67'] == {}
        R[f'ok_{k}_una_fila_pagadas_este_mes'] = filas_deudas_vistas(L, TX) == [(TX['mn_o_debts_done'], done, True)]
        R[f'errores_{k}'] = errs
        await ctx.close()
    est = con_quincena(con_deuda(con_deuda(base(method='avalanche'), 'c', due=10, apr=10, balance=0), 'b', due=20))
    est['payments'].append(pago('q3', 'c', OCT1, 30000))
    ctx, pg, errs = await nueva(est=est, reloj=RELOJ67)
    P = await leer_pagos(pg)
    R['info_c_pagos'] = P
    m = {x['id']: (a_num(x['monto']), x['hecha']) for x in (P or [])}
    parte_visa = 100000 - (m.get('a') or (0,))[0] - (m.get('b') or (0,))[0] if m.get('a') and m.get('b') else None
    R['info_c_parte_visa'] = parte_visa
    R['ok_control_c_visa_pago_mas_que_su_parte'] = m.get('c') == (30000, True) and m.get('b') == (40000, False) and m.get('a', (0, True))[1] is False \
        and parte_visa == 8000 and m.get('a') == (52000, False)   # v7.94: la parte de Visa es su mínimo (₡8,000), la de Tarjeta BAC ₡52,000 (avalancha)
    R['errores_c_pagos'] = errs
    await ctx.close()
    partes = {'a': (m.get('a') or (0,))[0], 'b': 40000, 'c': parte_visa or 0}
    # v7.94 · spec 6ak.1 reemplaza 6y.1: Visa pesa lo pagado (30,000), no su parte (8,000): dA = 52,000 + 30,000 = 82,000 (antes 60,000 y 268,750 / 268,750, 181,250 / 181,250)
    await t09.una(R, 'c_quincena', nueva, est, False, 82000, (82000, 40000, 290750, 268750, 159250, 181250), partes=partes)
    return R


if __name__ == '__main__':
    solo_este('t14-parte-completa', caso)
