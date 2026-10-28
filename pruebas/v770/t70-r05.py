"""t70-r05 · spec 6q.2 R3, R4 y R5 (PRO-3 A; T1 A): lo gastado del período, G = Q + máx(0, B − ess), con L ≤ d ≤ hoy y el grupo que manda k.

Casos fijos (C2 del borrador, hoy 20 oct, día de pago 30, lo básico ₡800,000): Gustitos de ₡10,000 el 29 set (L − 1), el 30 set (L), hoy y mañana;
lo básico menor, igual y mayor que ess; día de pago 31 en noviembre y febrero; hoy = día de pago. Y 150 escenarios al azar (semilla 7705) contra
pro_ref.gastado. Falla con la v7.66: no hay proSpent. Mutantes: M9 (cuenta antes de L), M10 (cuenta mañana), M11 (lo básico entero), M12 (d > L).
"""
import datetime
from _v770 import solo_este, est_pro, gasto, leer_con, M
from _azar import al_azar

H = datetime.date(2026, 10, 20)
FIJOS = [
    ('borde_L-1', H, [gasto(1, '2026-09-29', 10000, 'gus')], 30, 0),
    ('borde_L', H, [gasto(1, '2026-09-30', 10000, 'gus')], 30, 10000),
    ('hoy', H, [gasto(1, '2026-10-20', 10000, 'gus')], 30, 10000),
    ('manana', H, [gasto(1, '2026-10-21', 10000, 'gus')], 30, 0),
    ('basico_menor', H, [gasto(1, '2026-10-05', 799999, 'com')], 30, 0),
    ('basico_igual', H, [gasto(1, '2026-10-05', 400000, 'com'), gasto(2, '2026-10-06', 400000, 'rec')], 30, 0),
    ('basico_mayor', H, [gasto(1, '2026-10-05', 800000, 'pas'), gasto(2, '2026-10-06', 35000, 'com')], 30, 35000),
    ('mezcla', H, [gasto(1, '2026-10-05', 450000, 'com'), gasto(2, '2026-10-17', 20000, 'gus'), gasto(3, '2026-10-18', 15000, '')], 30, 35000),
    ('g_no_calza', H, [dict(gasto(1, '2026-10-05', 5000, 'gus'), g='b')], 30, 5000),
    ('dp31_nov', datetime.date(2026, 11, 30), [gasto(1, '2026-11-29', 7000, 'gus'), gasto(2, '2026-11-30', 3000, 'gus')], 31, 3000),
    ('dp31_feb', datetime.date(2027, 2, 28), [gasto(1, '2027-02-27', 7000, 'gus'), gasto(2, '2027-02-28', 3000, 'gus')], 31, 3000),
    ('hoy_dia_pago', datetime.date(2026, 10, 30), [gasto(1, '2026-10-29', 7000, 'gus'), gasto(2, '2026-10-30', 3000, 'gus')], 30, 3000),
]


def comparar(est, hoy, app):
    if not app['has']:
        return ['sin proSpent']
    B, Q, G = M.gastado(est, hoy, app['parts']['ess'])
    s = app['spent']
    return [] if (s['B'], s['Q'], s['G']) == (B, Q, G) else [{'app': [s['B'], s['Q'], s['G']], 'modelo': [B, Q, G]}]


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844)
    for k, hoy, g, P, G in FIJOS:
        e = est_pro(g, payday=P)
        app = await leer_con(pg, e, hoy)
        R[f'info_{k}'] = app['spent']
        R[f'ok_{k}_G'] = bool(app['has']) and app['spent']['G'] == G == M.gastado(e, hoy, 800000)[2]
    vistos, malos = await al_azar(pg, 7705, comparar)
    R['info_azar'] = {'vistos': vistos, 'malos': malos[:6]}
    R['ok_azar'] = vistos > 0 and not malos
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-r05', caso)
