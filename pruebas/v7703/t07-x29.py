"""t07-x29 · spec 6t.7 «Pruebas»: X29 pasa a «Pagadas este mes ✓ −₡99,967» con lo que te queda +₡33.

390 × 844, español, reloj 2 oct 2026 (el de Revisión 3). Estado X29 (v765/t65-p26.py «visa_en_0_pagada_corta»; Revisión 3, base_x29):
Visa en ₡0 con un pago de ₡1,000 el 1 de octubre (su parte del plan: ₡1,033), Tarjeta BAC ₡58,967 y Préstamo ₡40,000 pagados el 1.
Lo pagado: ₡99,967 de ₡100,000. Con 6t.7 Visa cuenta como marcada: resto 1,033 − 1,000 = ₡33 ≥ ₡1, D' = ₡99,967; las tres filas pagadas y
lo pagado ≥ D' − 0,5: debtsDone.
  · «Tu mes»: UNA fila «Tus deudas» · «Pagadas este mes ✓» · −₡99,967, hecha (la clase ok);
  · «Lo que te queda» ₡362,533 (Revisión 3: «sube ₡33, de ₡362,500 a ₡362,533»; la v7.70.2 dice ₡362,500), igual arriba, en Hoy y en
    la hoja «Por día» (lo que queda del recibo), cuya segunda fila es ese número ÷ los días del período, para abajo;
  · las filas suman exacto lo que te queda;
  · «Pagos de este mes»: las tres filas hechas, ninguna con «Faltan» (control: ya era así en la v7.70.2).
Con la v7.70.2 falla: dos filas («Pagado ✓ −₡99,967» y «Por pagar −₡33») y ₡362,500.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (x29, PARTES_X29, RELOJ67, HOY67, revisar_67, filas_deudas_vistas, leer_pagos, textos, tx_app, money, solo_este)  # noqa: E402


async def caso(nueva):
    R = {}
    est = x29()
    ctx, pg, errs = await nueva(est=est, reloj=RELOJ67)
    TX = await textos(pg)
    R['info_partes_app'] = await pg.evaluate("()=>monthPayments().map(x=>[x.d.id,x.plan,x.amount,!!x.paid,x.paidTotal,!!x.all,x.rest])")
    M, L = await revisar_67(R, 'x29', pg, est, HOY67, PARTES_X29, todas=True)
    R['ok_control_modelo'] = M['D'] == 99967 and M['queda'] == 362533 and M['queda'] - 362500 == 33
    R['info_x29_deudas'] = filas_deudas_vistas(L, TX)
    R['ok_x29_una_fila_pagadas_este_mes'] = filas_deudas_vistas(L, TX) == [(TX['mn_o_debts_done'], '−₡99,967', True)]
    R['ok_x29_lo_que_te_queda_362533'] = L['arriba'] == money(362533) and L['hoy'] == money(362533)
    P = await leer_pagos(pg)
    falta = (await tx_app(pg, 'mp_left', amount='§')).split('§')[0].strip()
    R['info_x29_pagos_de_este_mes'] = P
    R['ok_control_x29_pagos_todas_hechas'] = bool(P) and sorted(x['id'] for x in P) == ['a', 'b', 'c'] and all(x['hecha'] and falta not in x['texto'] for x in P)
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t07-x29', caso)
