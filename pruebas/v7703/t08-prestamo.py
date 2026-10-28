"""t08-prestamo · spec 6t.7 «Pruebas»: «con otra deuda todavía por pagar, dos filas con D'».

390 × 844, español, reloj 2 oct 2026. X29 sin el pago del Préstamo (Revisión 3, x29_prestamo_sin_pagar): Visa en ₡0 con ₡1,000 de ₡1,033,
Tarjeta BAC ₡58,967 pagada, Préstamo sin pagar (₡40,000). P = ₡59,967; D' = 100,000 − 33 = ₡99,967.
  · «Tu mes»: «Pagado ✓ −₡59,967» (hecha) y «Por pagar −₡40,000» (Revisión 3: «Hoy dice −₡40,033»); suman D';
  · lo que te queda ₡362,533 en «Tu mes», arriba, Hoy y «Por día»;
  · «Por pagar» es lo mismo que pide «Pagos de este mes» (la suma de las filas sin hacer: el Préstamo, ₡40,000), y Visa está hecha.
Con la v7.70.2 falla: «Por pagar −₡40,033», ₡362,500, y «Por pagar» ≠ «Pagos de este mes».
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (x29, sin_pago, PARTES_X29, RELOJ67, HOY67, revisar_67, filas_deudas_vistas, leer_pagos, textos, a_num, solo_este)  # noqa: E402


async def caso(nueva):
    R = {}
    est = sin_pago(x29(), 'q2')
    ctx, pg, errs = await nueva(est=est, reloj=RELOJ67)
    TX = await textos(pg)
    M, L = await revisar_67(R, 'prestamo', pg, est, HOY67, PARTES_X29, todas=False)
    R['ok_control_modelo'] = M['D'] == 99967 and M['queda'] == 362533
    vis = filas_deudas_vistas(L, TX)
    R['info_prestamo_deudas'] = vis
    R['ok_prestamo_dos_filas'] = vis == [(TX['yv_row_paid'], '−₡59,967', True), (TX['mp_to_pay'], '−₡40,000', False)]
    P = await leer_pagos(pg)
    R['info_prestamo_pagos_de_este_mes'] = P
    pend = [x for x in (P or []) if not x['hecha']]
    R['ok_control_prestamo_pendiente_en_pagos'] = [x['id'] for x in pend] == ['b'] and a_num(pend[0]['monto']) == 40000
    R['ok_prestamo_visa_hecha_en_pagos'] = any(x['id'] == 'c' and x['hecha'] for x in (P or []))
    por_pagar = next((a_num(m) for (l, m, ok) in vis if l == TX['mp_to_pay']), None)
    R['ok_prestamo_por_pagar_igual_a_pagos_de_este_mes'] = por_pagar is not None and -por_pagar == sum(a_num(x['monto']) for x in pend)
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t08-prestamo', caso)
