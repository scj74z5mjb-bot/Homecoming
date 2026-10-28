"""t12-quitar · spec 6t.7 punto 5 (Revisión 3, «Quitar la deuda que terminó, el mismo mes: se acepta en la beta»).

390 × 844, español, reloj 2 oct 2026. X29; la persona quita Visa con la hoja de verdad (Deudas → Visa → «Cambiar» → «Quitar de mi plan» →
«Sí»). Lo que dice 6t.7: «sus pagos siguen como pagados con su nombre, ya no tiene parte, y el resto (unos ₡33) pasa a las otras deudas».
  · antes de quitarla: «Pagadas este mes ✓ −₡99,967» y ₡362,533 (lo de t07; Revisión 3: «justo antes de quitarla decía "Pagadas este mes ✓"»);
  · lo guardado: sin Visa en las deudas, y su pago de ₡1,000 sigue con su nombre («Visa»);
  · «Pagos de este mes»: la fila de Visa sigue, hecha, con ₡1,000; Tarjeta BAC pide «Faltan ₡33» (Revisión 3, quitada_en_0: «Tarjeta BAC
    pasa de "Pagado ✓" a "Faltan ₡33"»);
  · «Tu mes»: «Pagado ✓ −₡99,967» y «Por pagar −₡33», y lo que te queda vuelve a ₡362,500 en «Tu mes», arriba, Hoy y «Por día»; «Por pagar» es lo
    que pide «Pagos de este mes».
Con la v7.70.2 falla el «antes» (dos filas); lo de después de quitarla ya da con la v7.70.2 (lo mismo que con la marca, v7702/t12 e).
"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (x29, PARTES_X29, RELOJ67, HOY67, revisar_67, filas_deudas_vistas, leer_pagos, guardado, textos, tx_app, ir, esperar,  # noqa: E402
                    cerrar_hoja, a_num, solo_este)


async def quitar(pg, did):
    """Deudas → la tarjeta de la deuda → «Cambiar» → «Quitar de mi plan» → «Sí» en la confirmación. True si llegó a confirmar."""
    await cerrar_hoja(pg)
    await ir(pg, 'debts')
    c = pg.locator(f'#view .dcar-card[data-id="{did}"]')
    if not await c.count():
        c = pg.locator(f'#view [data-action=dhist][data-id="{did}"]').first
    if not await c.count():
        return False
    await c.first.scroll_into_view_if_needed(); await c.first.click(); await esperar(pg, 500)
    e = pg.locator(f'#sheet [data-action=edit][data-id="{did}"]')
    if not await e.count():
        return False
    await e.first.click(); await esperar(pg, 500)
    q = pg.locator(f'#sheet [data-action=debt-remove][data-id="{did}"]')
    if not await q.count():
        return False
    await q.scroll_into_view_if_needed(); await q.click(); await esperar(pg, 500)
    if not (await pg.locator('#confirmYes').count() and await pg.locator('#confirmYes').is_visible()):
        return False
    await pg.click('#confirmYes'); await esperar(pg, 900)
    return True


async def caso(nueva):
    R = {}
    est = x29()
    ctx, pg, errs = await nueva(est=est, reloj=RELOJ67)
    TX = await textos(pg)
    M, L = await revisar_67(R, 'antes', pg, est, HOY67, PARTES_X29, todas=True)
    R['ok_antes_una_fila_pagadas_este_mes'] = filas_deudas_vistas(L, TX) == [(TX['mn_o_debts_done'], '−₡99,967', True)]
    R['ok_quitar_con_la_hoja'] = await quitar(pg, 'c')
    g = await guardado(pg)
    R['ok_quitada_de_las_deudas'] = [d['id'] for d in g['debts']] == ['a', 'b']
    pv = [p for p in g['payments'] if p['debt'] == 'c']
    R['info_pagos_de_visa_guardados'] = pv
    R['ok_su_pago_sigue_con_su_nombre'] = [(p['date'], p['total'], p.get('name')) for p in pv] == [('2026-10-01', 1000, 'Visa')]
    despues = copy.deepcopy(est)
    despues['debts'] = [d for d in despues['debts'] if d['id'] != 'c']
    M2, L2 = await revisar_67(R, 'despues', pg, despues, HOY67, PARTES_X29, todas=False)
    R['ok_control_despues_modelo'] = M2['D'] == 100000 and M2['queda'] == 362500
    vis = filas_deudas_vistas(L2, TX)
    R['ok_despues_dos_filas'] = vis == [(TX['yv_row_paid'], '−₡99,967', True), (TX['mp_to_pay'], '−₡33', False)]
    P = await leer_pagos(pg)
    R['info_despues_pagos'] = P
    faltan = await tx_app(pg, 'mp_left', amount='₡33')
    R['ok_despues_visa_sigue_pagada_en_pagos'] = any(x['id'] == 'c' and x['hecha'] and a_num(x['monto']) == 1000 and 'Visa' in x['texto'] for x in (P or []))
    R['ok_despues_bac_faltan_33'] = any(x['id'] == 'a' and not x['hecha'] and x['chica'] == faltan for x in (P or []))
    pend = sum(a_num(x['monto']) for x in (P or []) if not x['hecha'])
    por_pagar = next((a_num(m) for (l, m, ok) in vis if l == TX['mp_to_pay']), None)
    R['ok_despues_por_pagar_igual_a_pagos_de_este_mes'] = por_pagar is not None and -por_pagar == pend
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t12-quitar', caso)
