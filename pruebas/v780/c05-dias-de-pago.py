"""c05-dias-de-pago · 6u.6: «Recorre día por día de un pago al siguiente, con pago el 15, el 24 y el 30».

Para cada día de pago P y cada día desde el pago hasta el pago siguiente (los dos incluidos) se dibuja Tu plata y Hoy con un mismo plan de gastos
(uno casi cada día desde 20 días antes, en todos los grupos y en «Otros», con algunos grandes que pasan un grupo y alguno que pasa el total) y
se compara TODO con el modelo: bgState (X, Sg, O, G, r_i), la tarjeta, las cajitas, las barras, «Lo que te queda» (Tu plata y Hoy), «Por día»
(entre los días del período: 31, 30 o 29), «Tu mes» y la fila de G.
  · pago 15: 15 oct → 15 nov  · pago 24: 24 oct → 24 nov  · pago 30: 30 oct → 30 nov  · pago 30 con febrero: 30 ene → 1 mar 2027 (el pago cae el 28)
  · el día del pago siguiente el período vuelve a empezar: solo cuenta lo de ese día (B4, «arranca limpio»); el anterior no pasa
Con la v7.70.4 falla: «bgState no existe».
"""
import os, sys, datetime, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import *  # noqa: E402,F401,F403
from _rev780 import revisar  # noqa: E402

TRAMOS = [(15, datetime.date(2026, 10, 15), datetime.date(2026, 11, 15)),
          (24, datetime.date(2026, 10, 24), datetime.date(2026, 11, 24)),
          (30, datetime.date(2026, 10, 30), datetime.date(2026, 11, 30)),
          (30, datetime.date(2027, 1, 30), datetime.date(2027, 3, 1))]


def plan_de_gastos(ini, fin):
    """Un gasto casi cada día desde 20 días antes del pago hasta el último día; algunos grandes."""
    g = []
    d = ini - datetime.timedelta(days=20)
    j = 0
    while d <= fin:
        if j % 4 != 3:
            k = (IDS + [OTROS])[j % 6]
            a = 8000 + 15000 * (j % 5) + (150000 if j % 9 == 0 and k == 'casa' else 0) + (310000 if j % 17 == 0 and k == OTROS else 0)
            g.append(gasto(j, d.isoformat(), a, k, 'x'))
        d += datetime.timedelta(days=1)
        j += 1
    return g


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(est=est_base(grp=grp_de(MAQUETA_A)), arriba=False)
    D = await diccionario(pg)
    if not await requiere(pg, R, ('bgState',)):
        R['errores'] = errs
        return R
    for P, ini, fin in TRAMOS:
        malos = []
        tarjeta, g_pos, otros_, neg, sin_dia = 0, 0, 0, 0, 0
        dias = []
        dias_pago = []
        d = ini
        while d <= fin:
            est = est_base(grp=grp_de(MAQUETA_A), gastos=plan_de_gastos(ini, fin), payday=P)
            reloj = f'{d.isoformat()}T10:00:00-06:00'
            dif, m, rd = await revisar(pg, est, reloj, D, etiqueta=f'[pago {P} · {d}] ')
            for asp, lst in dif.d.items():
                malos.extend(lst[:2])
            if m['ok']:
                tarjeta += 1; g_pos += m['G'] > 0; otros_ += m['O'] > 0; neg += m['X'] < 0; sin_dia += m['pordia'] == 0
            dias.append(m['dias'])
            # el día del pago (el primero y el siguiente) solo cuenta lo de ese día
            if m['L'] == d:      # hoy es día de pago (el primero, el siguiente, o el 28 de febrero con pago el 30)
                solo_hoy = sum(x['a'] for x in est['pro']['g'] if x['d'] == d.isoformat() and x['k'] in IDS)
                solo_otros = sum(x['a'] for x in est['pro']['g'] if x['d'] == d.isoformat() and x['k'] == OTROS)
                dias_pago.append(d.isoformat())
                if (m['Sg'], m['O']) != (solo_hoy, solo_otros):
                    malos.append(f'[pago {P} · {d}] el día de pago cuenta Sg={m["Sg"]} O={m["O"]} y lo de ese día es {solo_hoy}/{solo_otros}')
            d += datetime.timedelta(days=1)
        k = f'pago{P}_{ini.isoformat()}'
        R[f'ok_{k}_todo_igual_al_modelo'] = not malos
        if malos:
            R[f'info_{k}_primeras'] = malos[:4]
        R[f'ok_{k}_paso_por_los_dias_de_pago'] = len(dias_pago) >= 2
        R[f'info_{k}'] = {'dias_de_pago_vistos': dias_pago, 'dias_recorridos': len(dias), 'largo_del_periodo': sorted(set(dias)), 'con_tarjeta': tarjeta, 'con_G': g_pos, 'con_Otros': otros_, 'X_negativo': neg, 'sin_por_dia': sin_dia}
        R[f'ok_{k}_cubre_lo_que_importa'] = tarjeta >= len(dias) - 1 and g_pos >= 3 and neg >= 1
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('c05-dias-de-pago', caso)
