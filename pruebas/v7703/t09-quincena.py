"""t09-quincena · spec 6t.7, Revisión 3 punto 1 («En la fila, como la marca»): la quincena del PRO resta lo pagado en la mitad de esa deuda.

390 × 844, español, reloj 2 oct 2026 (primera mitad), PRO con «Por quincena», la primera ₡450,000.
  a) el ejemplo de Revisión 3 (quincena_visa10_prestamo20): X29 con Visa que vence el 10 (en ₡0 con ₡1,000 de ₡1,033), Tarjeta BAC el 5
     (pagada, ₡58,967) y el Préstamo el 20, sin pagar (₡40,000). D' = ₡99,967. La quincena como la dice 6q (escrita aquí como en v7702/t12 i):
     a1 = 450,000, a2 = 900,000 − a1; e1 = ⌊400,000 ÷ 2⌋, e2 = el resto; y1 = ⌊17,500 ÷ 2⌋, y2 = el resto; dA = lo de las deudas que vencen
     hasta el 15 (Tarjeta BAC 58,967 + Visa, que con 6t.7 pesa lo pagado, 1,000) = ₡59,967 y dB = D' − dA = ₡40,000 (Revisión 3: «En la fila:
     ₡59,967 / ₡40,000»; «Solo en la suma: ₡60,000 / ₡39,967»; la v7.70.2: ₡60,000 / ₡40,000).
     Sale 1 = e1 + dA + y1 = ₡268,717 y Sale 2 = e2 + dB + y2 + ahorro = ₡268,750; Queda 1 = ₡181,283 y Queda 2 = ₡181,250 (suman ₡362,533).
     Se lee lo que se ve: las cajitas «Primera» y «Segunda» de Tu plata y la hoja que abren («Entra», «Sale», «Queda» de cada mitad); dA y dB
     se sacan de «Sale» (Sale − lo básico − el año, y en la segunda también el ahorro).
  b) X29 con el PRO (Visa vence el 25, todas pagadas): dA = 58,967 + 40,000 = ₡98,967, dB = 99,967 − 98,967 = ₡1,000 (Revisión 3, x29_pro
     en la copia v2: dB 1,000; la v7.70.2: 1,033): Sale 2 = ₡229,750, Queda 2 = ₡220,250.
  También «Tu mes» y lo que te queda (arriba y Hoy) con el modelo de 6t.7.
Con la v7.70.2 falla: a) Sale 1 ₡268,750 y Queda 1 ₡181,250; b) Sale 2 ₡229,783.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (x29, sin_pago, con_deuda, con_quincena, PARTES_X29, Q_A, RELOJ67, HOY67, revisar_67, leer_quincena, a_num, money,  # noqa: E402
                    solo_este)


def quincena(M, venc15):
    a1 = min(Q_A, M['inc']); a2 = M['inc'] - a1
    e1 = M['ess'] // 2; e2 = M['ess'] - e1
    y1 = M['yr'] // 2; y2 = M['yr'] - y1
    dA = min(M['D'], venc15); dB = M['D'] - dA
    s1, s2 = e1 + dA + y1, e2 + dB + y2 + M['fm']
    return {'a1': a1, 'a2': a2, 'e1': e1, 'e2': e2, 'y1': y1, 'y2': y2, 'dA': dA, 'dB': dB, 's1': s1, 's2': s2, 'q1': a1 - s1, 'q2': a2 - s2}


async def una(R, k, nueva, est, todas, venc15, esp, partes=PARTES_X29):
    ctx, pg, errs = await nueva(est=est, reloj=RELOJ67)
    R[f'info_{k}_quincena_app'] = await pg.evaluate("()=>{const q=proQuin();return q?{dA:q.dA,dB:q.dB,s1:q.s1,s2:q.s2,q1:q.q1,q2:q.q2}:null}")
    M, L = await revisar_67(R, k, pg, est, HOY67, partes, todas=todas, recibo=False)
    Q = quincena(M, venc15)
    R[f'info_{k}_modelo'] = Q
    R[f'ok_control_{k}_modelo'] = (Q['dA'], Q['dB'], Q['s1'], Q['s2'], Q['q1'], Q['q2']) == esp and Q['q1'] + Q['q2'] == M['queda']
    caj, hoja = await leer_quincena(pg)
    R[f'info_{k}_cajitas'] = caj
    R[f'info_{k}_hoja'] = hoja
    R[f'ok_{k}_cajitas_queda'] = [a_num(x) for x in caj] == [Q['q1'], Q['q2']]
    h1, h2 = (hoja or [None, None]) + [None] * (2 - len(hoja or []))
    R[f'ok_{k}_hoja_entra'] = bool(h1 and h2) and [h1.get('pp_in'), h2.get('pp_in')] == [money(Q['a1']), money(Q['a2'])]
    R[f'ok_{k}_hoja_sale'] = bool(h1 and h2) and [a_num(h1.get('pp_out')), a_num(h2.get('pp_out'))] == [-Q['s1'], -Q['s2']]
    R[f'ok_{k}_hoja_queda'] = bool(h1 and h2) and [a_num(h1.get('pp_rest')), a_num(h2.get('pp_rest'))] == [Q['q1'], Q['q2']]
    if h1 and h2 and a_num(h1.get('pp_out')) is not None and a_num(h2.get('pp_out')) is not None:
        dA = -a_num(h1['pp_out']) - Q['e1'] - Q['y1']; dB = -a_num(h2['pp_out']) - Q['e2'] - Q['y2'] - M['fm']
        R[f'info_{k}_deudas_por_mitad_vistas'] = [dA, dB]
        R[f'ok_{k}_deudas_por_mitad'] = [dA, dB] == [Q['dA'], Q['dB']]
    else:
        R[f'ok_{k}_deudas_por_mitad'] = False
    R[f'ok_{k}_mitades_suman_lo_que_te_queda'] = sum(a_num(x) or 0 for x in caj) == M['queda']
    R[f'errores_{k}'] = errs
    await ctx.close()


async def caso(nueva):
    R = {}
    a = con_quincena(con_deuda(con_deuda(sin_pago(x29(), 'q2'), 'c', due=10), 'b', due=20))
    await una(R, 'a_visa10_prestamo20', nueva, a, False, 58967 + 1000, (59967, 40000, 268717, 268750, 181283, 181250))
    b = con_quincena(x29())
    await una(R, 'b_x29_pro', nueva, b, True, 58967 + 40000, (98967, 1000, 307717, 229750, 142283, 220250))
    return R


if __name__ == '__main__':
    solo_este('t09-quincena', caso)
