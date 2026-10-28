"""t10-deshacer · spec 6t.7 «Pruebas» y Revisión 3 (c): «Deshacer» del pago que dejó a Visa en ₡0 vuelve exacto.

390 × 844, español, reloj 2 oct 2026. Antes: X29 sin el pago de Visa, con Visa en ₡1,000 (Revisión 3, «deshacer»).
  1. Antes (control): «Pagos de este mes» pide ₡1,033 a Visa (su parte); «Tu mes» «Pagado ✓ −₡98,967» y «Por pagar −₡1,033»; ₡362,500
     (Revisión 3: «"Pagado ✓ −₡98,967" y "Por pagar −₡1,033"», «₡362,500»).
  2. «Ya pagué» de Visa por ₡1,000, con «Intereses incluidos» en ₡0 (el banco cobró el saldo, no el interés estimado), con la hoja de
     verdad: no sale «¿Pagaste todo?» (el pago deja la deuda en 0); se guarda el pago y Visa queda en ₡0.
     Con 6t.7: «Pagadas este mes ✓ −₡99,967», ₡362,533 en «Tu mes», arriba, Hoy y «Por día» (lo mismo que X29).
  3. «Deshacer el último pago» (Progreso) y «Sí»: lo guardado (deudas, pagos, ahorro, gastos del año, pago al mes) es EXACTO lo de antes del
     pago, y la pantalla dice lo mismo que en 1, número por número («Tu mes», arriba, Hoy, «Por día», «Pagos de este mes»).
Con la v7.70.2 falla el paso 2 (dos filas, −₡33 por pagar, ₡362,500); 1 y 3 pasan (son el control y lo que no debe romperse).
"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (x29, sin_pago, con_deuda, PARTES_X29, RELOJ67, HOY67, revisar_67, filas_deudas_vistas, leer_pagos, leer_recibo, pagar67,  # noqa: E402
                    pregunta_pagaste, guardado, lo_guardado, textos, ir, esperar, cerrar_hoja, a_num, solo_este)


def foto(L, recibo, pagos):
    return {'mes': [(f['titulo'], f['linea'], f['monto'], f['ok']) for f in (L['mes'] or {}).get('filas', [])], 'total': ((L['mes'] or {}).get('total') or {}).get('monto'),
            'arriba': L['arriba'], 'hoy': L['hoy'], 'recibo': recibo, 'pagos': [(x['id'], x['monto'], x['chica'], x['hecha']) for x in (pagos or [])]}


async def caso(nueva):
    R = {}
    antes = con_deuda(sin_pago(x29(), 'q3'), 'c', balance=1000)
    ctx, pg, errs = await nueva(est=antes, reloj=RELOJ67)
    TX = await textos(pg)
    g0 = lo_guardado(await guardado(pg))
    # 1. antes
    M, L = await revisar_67(R, '1_antes', pg, antes, HOY67, PARTES_X29, todas=False)
    R['ok_control_1_modelo'] = M['D'] == 100000 and M['queda'] == 362500
    R['ok_control_1_dos_filas'] = filas_deudas_vistas(L, TX) == [(TX['yv_row_paid'], '−₡98,967', True), (TX['mp_to_pay'], '−₡1,033', False)]
    P0 = await leer_pagos(pg)
    R['info_1_pagos'] = P0
    R['ok_control_1_visa_pide_1033'] = any(x['id'] == 'c' and not x['hecha'] and a_num(x['monto']) == 1033 for x in (P0 or []))
    foto0 = foto(L, await leer_recibo(pg), P0)
    # 2. el pago
    h = await pagar67(pg, 'c', 1000, interes=0)
    R['info_2_hoja_despues_del_pago'] = h
    R['ok_2_sin_pagaste_todo'] = not (h and 'error' in h) and not pregunta_pagaste(h)
    g1 = await guardado(pg)
    nuevos = [p for p in g1.get('payments', []) if p['id'] not in {q['id'] for q in antes['payments']}]
    R['info_2_pago_guardado'] = nuevos
    R['ok_2_pago_guardado'] = [(p['debt'], p['date'], p['total'], p.get('interest'), p.get('all')) for p in nuevos] == [('c', '2026-10-02', 1000, 0, None)]
    R['ok_2_visa_en_0'] = next((d['balance'] for d in g1['debts'] if d['id'] == 'c'), None) == 0
    despues = copy.deepcopy(antes)
    despues['payments'].append({'id': 'nuevo', 'debt': 'c', 'date': '2026-10-02', 'total': 1000, 'interest': 0, 'ins': 0})
    despues = con_deuda(despues, 'c', balance=0)
    M2, L2 = await revisar_67(R, '2_pagado', pg, despues, HOY67, PARTES_X29, todas=True)
    R['ok_control_2_modelo'] = M2['D'] == 99967 and M2['queda'] == 362533
    R['ok_2_una_fila_pagadas_este_mes'] = filas_deudas_vistas(L2, TX) == [(TX['mn_o_debts_done'], '−₡99,967', True)]
    # 3. Deshacer
    await cerrar_hoja(pg)
    await ir(pg, 'progress')
    ub = pg.locator('#view [data-action=undo-pay]')
    R['ok_3_hay_deshacer'] = await ub.count() == 1
    if await ub.count():
        await ub.scroll_into_view_if_needed(); await ub.click(); await esperar(pg, 500)
        if await pg.locator('#confirmYes').count() and await pg.locator('#confirmYes').is_visible():
            await pg.click('#confirmYes'); await esperar(pg, 900)
    g2 = lo_guardado(await guardado(pg))
    R['info_3_diferencias_guardado'] = {k: [g0[k], g2[k]] for k in g0 if g0[k] != g2[k]}
    R['ok_3_guardado_exacto_como_antes'] = g2 == g0
    M3, L3 = await revisar_67(R, '3_deshecho', pg, antes, HOY67, PARTES_X29, todas=False)
    P3 = await leer_pagos(pg)
    foto3 = foto(L3, await leer_recibo(pg), P3)
    R['info_3_foto_antes'] = foto0
    R['info_3_foto_despues'] = foto3
    R['ok_3_pantalla_exacta_como_antes'] = foto3 == foto0
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t10-deshacer', caso)
