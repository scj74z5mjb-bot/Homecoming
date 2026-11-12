"""t16-centimos · spec 6t.7 punto 6 · PREGUNTA a Wilmer (cambia un umbral aprobado): saldo ₡30,000.40 y un pago de ₡30,000.

NO corre con la pasada de siempre: se corre aparte (SOLO=t16, o python v7703/t16-centimos.py) y se informa aparte, porque Wilmer puede
contestar «No, como hoy». CENTIMOS elige qué se espera:
  · CENTIMOS=menos1 (sin nada, lo que recomienda Revisión 3): «menos de ₡1» cuenta como terminada en monthPayments y en payAsk;
  · CENTIMOS=como_hoy: el umbral de hoy (saldo ≤ ₡0,005), lo que hace la v7.70.2.

390 × 844, español, reloj 2 oct 2026. Estado de Revisión 3 (sonda_6t7_b.py, g): Visa debe ₡30,000.40; Tarjeta BAC (mín. ₡15,000) pagada el 1
con ₡15,000 y el Préstamo con ₡40,000. Partes (control, en «Pagos de este mes»): Visa ₡31,000, Tarjeta BAC 29,000 (le faltan ₡14,000).
«Ya pagué» de Visa por ₡30,000 con «Intereses incluidos» ₡0 (queda ₡0.40):
  menos1   → no sale «¿Pagaste todo?»; Visa queda en ₡0.40 y cuenta como terminada: resto 31,000 − 30,000 = ₡1,000; D' = ₡99,000;
             «Pagado ✓ −₡85,000» y «Por pagar −₡14,000» (lo que falta de Tarjeta BAC); ₡363,500 (Revisión 3, copia v3:
             «Visa queda pagada con un resto de ₡1,000. La parte de deudas pasa a ₡99,000 y "Por pagar" a −₡14,000»); en «Pagos de este mes»
             Visa hecha, sin «Faltan ₡1,000».
  como_hoy → sale «¿Pagaste todo lo de Visa este mes?» con «Según tu plan ₡31,000», «Pagaste ₡30,000» y «tenés ₡1,000 más» (Revisión 3:
             «parte ₡31,000, pagado ₡30,000, faltan ₡1,000»); con «No, me falta pagar», Visa «Faltan ₡1,000», «Pagado ✓ −₡85,000» y «Por pagar
             −₡15,000», ₡362,500 (salida b_v0, centimos_grande_pagado).
Además, en los dos modos (es 6t.7 con el umbral aprobado): saldo ₡30,000 justo y el mismo pago → sin pregunta, Visa en ₡0, D' = ₡99,000,
«−₡85,000» y «−₡14,000», ₡363,500 (salida b_v2, entero_grande_pagado).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (base, pago, con_deuda, OCT1, RELOJ67, HOY67, revisar_67, filas_deudas_vistas, leer_pagos, pagar67, pregunta_pagaste,  # noqa: E402
                    tocar_en_hoja, guardado, textos, tx_app, a_num, solo_este)

MODO = os.environ.get('CENTIMOS', 'menos1')
assert MODO in ('menos1', 'como_hoy'), 'CENTIMOS=menos1 o CENTIMOS=como_hoy'
PARTES = {'a': 29000, 'b': 40000, 'c': 31000}   # Revisión 3, salida b_v0 (monthPayments: a 29,000, b 40,000, c 31,000)


def inicio(saldo):
    e = con_deuda(base(), 'c', balance=saldo)
    e['payments'] += [pago('q1', 'a', OCT1, 15000), pago('q2', 'b', OCT1, 40000)]
    return e


def pagado(e, saldo):
    e = con_deuda(e, 'c', balance=saldo)
    e['payments'].append({'id': 'n', 'debt': 'c', 'date': '2026-10-02', 'total': 30000, 'interest': 0, 'ins': 0})
    return e


async def una(R, k, nueva, saldo, modo):
    e0 = inicio(saldo)
    ctx, pg, errs = await nueva(est=e0, reloj=RELOJ67)
    TX = await textos(pg)
    P0 = await leer_pagos(pg)
    R[f'info_{k}_pagos_antes'] = P0
    # Puesta al día (12 nov) · spec 6bh.3, v7.109 (K064), «Una deuda que termina este mes»: «su parte nunca baja de lo que falta para terminarla,
    # redondeado hacia arriba al colón […] El colón sale de otra que recibe lo de más y no termina». Con saldo ₡30,000.40 a Visa le
    # faltan 30,000.40 + 30,000.40 × 40 % ÷ 12 (1,000.01) = ₡31,000.41 → pide ₡31,001, y el colón sale de Tarjeta BAC (29,000 → 28,999; pagó
    # 15,000: faltan ₡13,999). La suma sigue en ₡100,000. Con saldo ₡30,000 justo faltan ₡31,000.00 y nada cambia (31,000 y 14,000, como antes).
    R[f'ok_control_{k}_partes'] = [(x['id'], a_num(x['monto']), x['hecha']) for x in (P0 or [])] == (
        [('a', 13999, False), ('b', 40000, True), ('c', 31001, False)] if saldo == 30000.40 else [('a', 14000, False), ('b', 40000, True), ('c', 31000, False)])
    h = await pagar67(pg, 'c', 30000, interes=0)
    R[f'info_{k}_hoja'] = h
    resto = round(saldo - 30000, 2)
    if modo == 'menos1':
        R[f'ok_{k}_sin_pagaste_todo'] = not (h and 'error' in h) and not pregunta_pagaste(h)
        M, L = await revisar_67(R, k, pg, pagado(e0, resto), HOY67, PARTES, todas=False, umbral='1')
        R[f'ok_control_{k}_modelo'] = M['D'] == 99000 and M['queda'] == 363500
        vis = filas_deudas_vistas(L, TX)
        R[f'ok_{k}_filas'] = vis == [(TX['yv_row_paid'], '−₡85,000', True), (TX['mp_to_pay'], '−₡14,000', False)]
        P = await leer_pagos(pg)
        R[f'info_{k}_pagos'] = P
        R[f'ok_{k}_visa_hecha_en_pagos'] = any(x['id'] == 'c' and x['hecha'] for x in (P or []))
        pend = sum(a_num(x['monto']) for x in (P or []) if not x['hecha'])
        R[f'ok_{k}_por_pagar_igual_a_pagos_de_este_mes'] = pend == 14000
    else:
        t = (h or {}).get('texto') or ''
        R[f'ok_{k}_pregunta_sale'] = pregunta_pagaste(h) and '¿Pagaste todo lo de Visa este mes?' in t
        R[f'ok_{k}_pregunta_numeros'] = bool(re.search(r'Según tu plan\W{0,6}₡31,000', t, re.I)) and bool(re.search(r'Pagaste\W{0,6}₡30,000', t, re.I)) \
            and 'tenés ₡1,000 más' in t
        R[f'ok_{k}_toca_no'] = R[f'ok_{k}_pregunta_sale'] and await tocar_en_hoja(pg, 'No, me falta pagar')
        M, L = await revisar_67(R, k, pg, pagado(e0, resto), HOY67, PARTES, todas=False, umbral='0.005')
        R[f'ok_control_{k}_modelo'] = M['D'] == 100000 and M['queda'] == 362500
        vis = filas_deudas_vistas(L, TX)
        R[f'ok_{k}_filas'] = vis == [(TX['yv_row_paid'], '−₡85,000', True), (TX['mp_to_pay'], '−₡15,000', False)]
        P = await leer_pagos(pg)
        R[f'info_{k}_pagos'] = P
        faltan = await tx_app(pg, 'mp_left', amount='₡1,000')
        R[f'ok_{k}_visa_faltan_1000'] = any(x['id'] == 'c' and not x['hecha'] and x['chica'] == faltan for x in (P or []))
    g = await guardado(pg)
    R[f'info_{k}_saldo_visa'] = next((d['balance'] for d in g['debts'] if d['id'] == 'c'), None)
    if modo == 'menos1':   # v7.82.1 · spec 6y.2 (K002 A): el pago que deja menos de ₡1 deja la deuda en ₡0 y guarda los céntimos en el pago (cero); antes Visa quedaba en ₡0.40
        cz = [p.get('cero') for p in g['payments'] if p.get('debt') == 'c']
        R[f'info_{k}_cero_visa'] = cz
        R[f'ok_{k}_saldo_visa'] = R[f'info_{k}_saldo_visa'] == 0 and bool(cz) and cz[-1] == (resto if 0 < resto < 1 else None)   # sin céntimos (entero), sin cero
    else:
        R[f'ok_{k}_saldo_visa'] = R[f'info_{k}_saldo_visa'] == resto
    R[f'errores_{k}'] = errs
    await ctx.close()


async def caso(nueva):
    R = {'info_modo': MODO}
    await una(R, f'centimos_{MODO}', nueva, 30000.40, MODO)
    await una(R, 'entero', nueva, 30000, 'menos1')
    return R


if __name__ == '__main__':
    solo_este('t16-centimos', caso)
