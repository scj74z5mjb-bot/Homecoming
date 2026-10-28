"""t13-si-y-cero · spec 6t.7 Revisión 3 punto 4: «Sí, era todo» y después un pago hasta ₡0: la fila sigue con su resto.

390 × 844, español, reloj 2 oct 2026, con la hoja de «Ya pagué» de verdad. Estado de Revisión 3 (marca_y_despues_cero), armado a mano:
Tarjeta BAC con ₡30,000 (36 %; su parte de octubre ₡30,900 = 30,000 + 30,000 × 36 % ÷ 12), Préstamo pagado el 1 (₡40,000), Visa sin pagar
(su parte, lo que queda: 100,000 − 30,900 − 40,000 = ₡29,100). Control: «Pagos de este mes» pide ₡30,900 a Tarjeta BAC y ₡29,100 a Visa.
  1. «Ya pagué» de Tarjeta BAC por ₡15,000 con «Intereses incluidos» ₡0 → sale «¿Pagaste todo lo de Tarjeta BAC este mes?» → «Sí, era
     todo». Se guarda con all: 1. Resto 30,900 − 15,000 = ₡15,900; D' = ₡84,100; «Pagado ✓ −₡55,000», «Por pagar −₡29,100»; ₡378,400
     (esto ya es de 6t.4/6t.5: control).
  2. Después, un pago regular de ₡15,000 que la deja en ₡0. La app no ofrece «Ya pagué» para una deuda ya pagada este mes (en Hoy y en
     «Pagos de este mes» la fila está hecha; «Anotar un pago extra» no cuenta), así que este estado llega de otro teléfono (6j) o de un
     archivo: se escribe a mano, como en Revisión 3 (Tarjeta BAC en ₡0 con ₡15,000 all: 1 y ₡15,000, sin intereses anotados). Con 6t.7
     la fila sigue con su resto: 30,900 − 30,000 = ₡900; D' = ₡99,100; «Pagado ✓ −₡70,000» y «Por pagar −₡29,100» (Revisión 3: «"Por
     pagar" en −₡29,100», «lo mismo que "Pagos de este mes"»); ₡363,400 en «Tu mes», arriba, Hoy y «Por día». «Por pagar» = lo que pide
     «Pagos de este mes» (Visa, ₡29,100).
  3. Lo mismo por el camino que sí ofrece la app: ₡15,000 con «No, me falta pagar» y después ₡15,000 más («Pagos de este mes» → Tarjeta
     BAC → «Ya pagué», intereses ₡0): queda en ₡0 con ₡30,000 de ₡30,900, sin marca. Con 6t.7: los mismos números que en 2.
Con la v7.70.2 fallan 2 y 3: la marca deja de contar o no hay nada que reste («Por pagar −₡30,000», ₡362,500), y «Por pagar» ≠ «Pagos de este mes».
"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (base, pago, con_deuda, RELOJ67, HOY67, OCT1, revisar_67, filas_deudas_vistas, leer_pagos, pagar67, pregunta_pagaste,  # noqa: E402
                    tocar_en_hoja, guardado, textos, a_num, solo_este)

PARTES = {'a': 30900, 'b': 40000, 'c': 29100}   # Revisión 3, marca_y_despues_cero (monthPayments de la v7.70.2: a 30,900 de plan, c 29,100)


def inicio():
    e = con_deuda(base(), 'a', balance=30000)
    e['payments'] += [pago('q2', 'b', OCT1, 40000)]
    return e


def con(e, *pagos, saldo_a):
    e = copy.deepcopy(e)
    for i, (tot, k) in enumerate(pagos):
        e['payments'].append(dict({'id': f'n{i}', 'debt': 'a', 'date': '2026-10-02', 'total': tot, 'interest': 0, 'ins': 0}, **k))
    return con_deuda(e, 'a', balance=saldo_a)


async def despues_de_cero(R, k, pg, e, TX):
    M, L = await revisar_67(R, k, pg, e, HOY67, PARTES, todas=False)
    R[f'ok_control_{k}_modelo'] = M['D'] == 99100 and M['queda'] == 363400
    vis = filas_deudas_vistas(L, TX)
    R[f'ok_{k}_filas'] = vis == [(TX['yv_row_paid'], '−₡70,000', True), (TX['mp_to_pay'], '−₡29,100', False)]
    P = await leer_pagos(pg)
    R[f'info_{k}_pagos'] = P
    pend = [x for x in (P or []) if not x['hecha']]
    R[f'ok_{k}_pagos_de_este_mes_pide_29100_a_visa'] = [(x['id'], a_num(x['monto'])) for x in pend] == [('c', 29100)]
    por_pagar = next((a_num(m) for (l, m, ok) in vis if l == TX['mp_to_pay']), None)
    R[f'ok_{k}_por_pagar_igual_a_pagos_de_este_mes'] = por_pagar is not None and -por_pagar == sum(a_num(x['monto']) for x in pend)


async def caso(nueva):
    R = {}
    e0 = inicio()
    ctx, pg, errs = await nueva(est=e0, reloj=RELOJ67)
    TX = await textos(pg)
    P0 = await leer_pagos(pg)
    R['info_0_pagos'] = P0
    R['ok_control_0_partes'] = [(x['id'], a_num(x['monto']), x['hecha']) for x in (P0 or [])] == [('a', 30900, False), ('b', 40000, True), ('c', 29100, False)]
    # 1
    h = await pagar67(pg, 'a', 15000, interes=0)
    R['info_1_hoja'] = h
    R['ok_control_1_pregunta'] = pregunta_pagaste(h) and 'Tarjeta BAC' in h['texto']
    R['ok_control_1_toca_si'] = R['ok_control_1_pregunta'] and await tocar_en_hoja(pg, 'Sí, era todo')
    g = await guardado(pg)
    R['info_1_guardado'] = [p for p in g['payments'] if p['date'] == '2026-10-02']
    R['ok_control_1_guardado_con_marca'] = [(p['debt'], p['total'], p.get('interest'), p.get('all')) for p in g['payments'] if p['date'] == '2026-10-02'] == [('a', 15000, 0, 1)]
    e1 = con(e0, (15000, {'all': 1}), saldo_a=15000)
    M1, L1 = await revisar_67(R, '1_marca', pg, e1, HOY67, PARTES, todas=False)
    R['ok_control_1_modelo'] = M1['D'] == 84100 and M1['queda'] == 378400
    R['ok_control_1_filas'] = filas_deudas_vistas(L1, TX) == [(TX['yv_row_paid'], '−₡55,000', True), (TX['mp_to_pay'], '−₡29,100', False)]
    R['errores_1'] = errs
    await ctx.close()
    # 2 (escrito a mano, como llega de otro teléfono)
    e2 = con(e0, (15000, {'all': 1}), (15000, {}), saldo_a=0)
    ctx, pg, errs = await nueva(est=e2, reloj=RELOJ67)
    await despues_de_cero(R, '2_marca_y_cero', pg, e2, TX)
    R['errores_2'] = errs
    await ctx.close()
    # 3 (con la hoja de verdad: «No» y después el resto hasta ₡0)
    ctx, pg, errs = await nueva(est=e0, reloj=RELOJ67)
    h = await pagar67(pg, 'a', 15000, interes=0)
    R['ok_control_3_pregunta'] = pregunta_pagaste(h)
    R['ok_control_3_toca_no'] = R['ok_control_3_pregunta'] and await tocar_en_hoja(pg, 'No, me falta pagar')
    h = await pagar67(pg, 'a', 15000, interes=0)
    R['info_3_hoja'] = h
    R['ok_3_segundo_pago_sin_pregunta'] = bool(h is None or 'error' not in h) and not pregunta_pagaste(h)
    g = await guardado(pg)
    R['ok_3_guardado_bac_en_0'] = next(d['balance'] for d in g['debts'] if d['id'] == 'a') == 0 and \
        [(p['total'], p.get('all')) for p in g['payments'] if p['date'] == '2026-10-02'] == [(15000, None), (15000, None)]
    e3 = con(e0, (15000, {}), (15000, {}), saldo_a=0)
    await despues_de_cero(R, '3_no_y_cero', pg, e3, TX)
    R['errores_3'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t13-si-y-cero', caso)
