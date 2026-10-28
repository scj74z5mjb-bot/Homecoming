"""t11-mes-siguiente · spec 6t.7 «Pruebas» y Revisión 3 (d): el mes siguiente, nada que restar; vuelve D sin la deuda.

390 × 844, español, reloj 2 nov 2026. El estado de X29 tal cual (los pagos son del 1 de octubre; Visa sigue en ₡0).
  · «Pagos de este mes»: sin fila de Visa; Tarjeta BAC ₡60,000 y Préstamo ₡40,000, sin pagar (Revisión 3: «Visa no tiene fila. Tarjeta BAC
    ₡60,000 + Préstamo ₡40,000 = ₡100,000»);
  · «Tu mes»: una fila «Tus deudas» · «Por pagar» · −₡100,000; lo que te queda ₡362,500 en «Tu mes», arriba, Hoy y «Por día».
Pasa con la v7.70.2 (es lo que no debe cambiar): la regla pide pagos regulares DE ESTE MES.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (x29, PARTES_X29, NOV2, fecha, revisar_67, filas_deudas_vistas, leer_pagos, textos, a_num, solo_este)  # noqa: E402


async def caso(nueva):
    R = {}
    est = x29()
    ctx, pg, errs = await nueva(est=est, reloj=NOV2)
    TX = await textos(pg)
    M, L = await revisar_67(R, 'nov', pg, est, fecha(NOV2), PARTES_X29, todas=False)
    R['ok_control_modelo'] = M['D'] == 100000 and M['queda'] == 362500 and M['restos67'] == {}
    R['ok_nov_una_fila_por_pagar_100000'] = filas_deudas_vistas(L, TX) == [(TX['mp_to_pay'], '−₡100,000', False)]
    P = await leer_pagos(pg)
    R['info_nov_pagos'] = P
    R['ok_nov_pagos_sin_visa'] = bool(P) and [(x['id'], a_num(x['monto']), x['hecha']) for x in P] == [('a', 60000, False), ('b', 40000, False)]
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t11-mes-siguiente', caso)
