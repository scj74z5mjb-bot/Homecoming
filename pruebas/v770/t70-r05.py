"""t70-r05 · spec 6u.2 B4 a B7 (reemplazan R3, R4 y R5 de 6q): lo gastado del período por grupo y lo que se resta de «Lo que te queda».

Al día con 6u (v7.80). Lo que sigue valiendo de R4 es el período (B4: un gasto cuenta si L ≤ d ≤ hoy, desde el último día de pago, incluido, hasta hoy):
los bordes L − 1, L, hoy y mañana, el día de pago 31 en noviembre y febrero y hoy = día de pago. Lo que cambia es la cuenta (B5 a B7):
  s_i = Σ a del grupo i en el período, O = lo de «Otros», Sg = Σ s_i; M = Σ a_i (= lo básico, B0); X = M − Sg; r_i = a_i − s_i;
  G = máx(0, Sg − M) + O; «Lo que te queda» = free − G; «Por día» = dayAmount() con free − G entre los días del período (B7).
Se lee bgState() (6u.6) y dayAmount() (B7, con el contrato). Ya no hay grupo b / q: Gustitos es un grupo más y cuenta contra lo básico (B3: «lo que anotó en
Gustitos cuenta en sus grupos nuevos»), y g no se mira (B3: «g deja de usarse»).

Casos fijos (hoy 20 oct, día de pago 30, lo básico ₡800,000, repartido 35/25/15/10 % y el resto en Gustitos: casa 280,000, comida 200,000, pasajes 120,000,
familia 80,000, gustos 120,000), con (Sg, O, X, G) escritos a mano desde B5 a B7; los de borde de 6q con «Otros» donde estaba Gustitos o Sin grupo. Y 150
escenarios al azar (semilla 7705) contra pro_ref.bg: bgState() (ok, on, card, M, X, Sg, O, G, s_i, r_i), X = Σ r_i, «Por día»; con grupos buenos, que no
suman (B0), en 0 y sin guardar.
6ad.2 (v7.87, «anotar gratis»; reemplaza B1d y 6u.6 «con ok falso, G = 0»): sin grupos válidos o con el PRO apagado, si hay salario y lo básico
(card), M = ess y G = máx(0, Sg − M) + O; bgState() trae además on y card.
Falla con la v7.70.4: no hay bgState ni los k nuevos (todos los fijos y el azar). Mutantes: b03 a b07 de mutantes.py.
"""
import datetime
from _v770 import solo_este, est_pro, gasto, leer_con, M
from _azar import al_azar

H = datetime.date(2026, 10, 20)
# (nombre, hoy, gastos, día de pago, (Sg, O, X, G))
FIJOS = [
    ('borde_L-1', H, [gasto(1, '2026-09-29', 10000, 'otros')], 30, (0, 0, 800000, 0)),
    ('borde_L', H, [gasto(1, '2026-09-30', 10000, 'otros')], 30, (0, 10000, 800000, 10000)),
    ('hoy', H, [gasto(1, '2026-10-20', 10000, 'otros')], 30, (0, 10000, 800000, 10000)),
    ('manana', H, [gasto(1, '2026-10-21', 10000, 'otros')], 30, (0, 0, 800000, 0)),
    ('basico_menor', H, [gasto(1, '2026-10-05', 799999, 'comida')], 30, (799999, 0, 1, 0)),
    ('basico_igual', H, [gasto(1, '2026-10-05', 400000, 'comida'), gasto(2, '2026-10-06', 400000, 'casa')], 30, (800000, 0, 0, 0)),
    ('basico_mayor', H, [gasto(1, '2026-10-05', 800000, 'pasajes'), gasto(2, '2026-10-06', 35000, 'comida')], 30, (835000, 0, -35000, 35000)),
    # 6q: Gustitos y Sin grupo contaban enteros (G = 35,000); con 6u, Gustitos es un grupo más contra lo básico (B5, B7) y solo «Otros» resta entero
    ('mezcla', H, [gasto(1, '2026-10-05', 450000, 'comida'), gasto(2, '2026-10-17', 20000, 'gustos'), gasto(3, '2026-10-18', 15000, 'otros')], 30,
     (470000, 15000, 330000, 15000)),
    ('un_grupo_pasado', H, [gasto(1, '2026-10-05', 150000, 'gustos')], 30, (150000, 0, 650000, 0)),          # Gustitos pasa de sus ₡120,000 y G sigue en 0 (B7)
    ('pasado_y_otros', H, [gasto(1, '2026-10-05', 800000, 'comida'), gasto(2, '2026-10-06', 10000, 'gustos'), gasto(3, '2026-10-07', 20000, 'otros')], 30,
     (810000, 20000, -10000, 30000)),
    ('g_no_calza', H, [dict(gasto(1, '2026-10-05', 5000, 'otros'), g='b')], 30, (0, 5000, 800000, 5000)),   # B3: g no se mira
    ('dp31_nov', datetime.date(2026, 11, 30), [gasto(1, '2026-11-29', 7000, 'otros'), gasto(2, '2026-11-30', 3000, 'otros')], 31, (0, 3000, 800000, 3000)),
    ('dp31_feb', datetime.date(2027, 2, 28), [gasto(1, '2027-02-27', 7000, 'otros'), gasto(2, '2027-02-28', 3000, 'otros')], 31, (0, 3000, 800000, 3000)),
    ('hoy_dia_pago', datetime.date(2026, 10, 30), [gasto(1, '2026-10-29', 7000, 'otros'), gasto(2, '2026-10-30', 3000, 'otros')], 30, (0, 3000, 800000, 3000)),
]


COB = {'ok': 0, 'sin_tarjeta': 0, 'G_mayor_0': 0, 'X_menor_0': 0, 'otros': 0, 'por_dia_0': 0,
       'sin_grupos_con_tarjeta': 0, 'sin_grupos_G_mayor_0': 0}   # 6ad.2: la rama sin grupos con tarjeta también se toca


def comparar(est, hoy, app):
    if not app['hb']:
        return ['sin bgState']
    m = M.bg(est, hoy, app['parts'])
    COB['ok' if m['ok'] else 'sin_tarjeta'] += 1
    COB['G_mayor_0'] += m['G'] > 0
    COB['X_menor_0'] += m['ok'] and m['X'] < 0
    COB['otros'] += m['O'] > 0
    COB['por_dia_0'] += M.por_dia(app['parts'], m['G'], hoy, est['payday'], est.get('cur', '₡')) == 0
    COB['sin_grupos_con_tarjeta'] += m['card'] and not m['ok']
    COB['sin_grupos_G_mayor_0'] += m['card'] and not m['ok'] and m['G'] > 0
    b = app['bg']
    out = []
    for k in ('ok', 'on', 'card', 'M', 'X', 'Sg', 'O', 'G'):   # 6ad.2: on y card también
        if b.get(k) != m[k]:   # .get: una app sin on/card (antes de 6ad.2) falla por la diferencia, no con una excepción
            out.append({k: [b.get(k), m[k]]})
    if [g['id'] for g in b['grp']] != list(M.BG_IDS):
        out.append({'orden': [g['id'] for g in b['grp']]})
    for g in b['grp']:
        if g['s'] != m['s'][g['id']] or (m['ok'] and g['r'] != m['r'][g['id']]):
            out.append({'grupo': [g['id'], g['s'], g['r'], m['s'][g['id']], m['r'][g['id']]]})
    if m['ok'] and b['X'] != sum(g['r'] for g in b['grp']):
        out.append({'invariante_X_igual_suma_de_r': [b['X'], sum(g['r'] for g in b['grp'])]})
    pd = M.por_dia(app['parts'], m['G'], hoy, est['payday'], est.get('cur', '₡'))
    if app['day'] != pd:
        out.append({'por_dia': [app['day'], pd]})
    return out


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844)
    for k, hoy, g, P, want in FIJOS:
        e = est_pro(g, payday=P, grp='auto')
        app = await leer_con(pg, e, hoy)
        b = app['bg']
        got = (b['Sg'], b['O'], b['X'], b['G']) if b else 'sin bgState'
        R[f'info_{k}'] = got
        m = M.bg(e, hoy, app['parts'])
        R[f'ok_{k}'] = bool(app['hb']) and b['ok'] is True and got == want == (m['Sg'], m['O'], m['X'], m['G']) and comparar(e, hoy, app) == []
    # r_i del caso de un grupo pasado (D5, B6): Gustitos −30,000, los demás enteros; la suma de las r es X
    e = est_pro([gasto(1, '2026-10-05', 150000, 'gustos')], grp='auto')
    app = await leer_con(pg, e, H)
    rs = {g['id']: g['r'] for g in (app['bg'] or {'grp': []})['grp']}
    R['info_r_i'] = rs
    R['ok_r_i'] = rs == {'casa': 280000, 'comida': 200000, 'pasajes': 120000, 'familia': 80000, 'gustos': -30000}
    # sin grupos guardados (B0). 6ad.2 (antes B1d: «nada se resta, G = 0»): con tarjeta (inc > 0 y ess > 0) la cuenta es la de un solo grupo del
    # tamaño de lo básico: M = ess = ₡800,000, Sg = 0, O = ₡150,000, X = ₡800,000 y G = máx(0, 0 − 800,000) + 150,000 = ₡150,000
    e = est_pro([gasto(1, '2026-10-05', 150000, 'otros')])
    app = await leer_con(pg, e, H)
    R['info_sin_grupos'] = app['bg']
    b = app['bg'] or {}
    R['ok_sin_grupos_G_de_6ad'] = (bool(app['hb']) and b.get('ok') is False and b.get('card') is True
                                   and (b.get('M'), b.get('X'), b.get('Sg'), b.get('O'), b.get('G')) == (800000, 800000, 0, 150000, 150000))
    vistos, malos = await al_azar(pg, 7705, comparar)
    R['info_azar'] = {'vistos': vistos, 'malos': malos[:6]}
    R['ok_azar'] = vistos > 0 and not malos
    R['info_cobertura'] = dict(COB)
    R['ok_control_cobertura'] = vistos < 100 or all(COB[k] > 0 for k in ('ok', 'sin_tarjeta', 'G_mayor_0', 'X_menor_0', 'otros', 'por_dia_0',
                                                                          'sin_grupos_con_tarjeta', 'sin_grupos_G_mayor_0'))
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-r05', caso)
