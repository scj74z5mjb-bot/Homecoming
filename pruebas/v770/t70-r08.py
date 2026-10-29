"""RETIRADA (spec 6u.3, v7.80): Las cajitas «Esta semana» (N4, R8) y «Sin grupo» salieron del PRO; los gastos del período se ven por grupo (6u.4 pantallas 2 y 2b). Este caso ya no se corre (no está en NOMBRES de v770test.py) y ya no podría: lo que lee del modelo y de la app (pro_ref.semana y proWeek) no existe. Se deja el archivo como estaba para ver qué probaba.
"""
"""t70-r08 · spec 6q.2 R8 y 6q.3 N4 (PF2b A, T21 A; cajitas 9 A): «Esta semana» = W (todos los gastos del lunes a hoy) y n (los Sin grupo).

Casos fijos: martes 20 oct con lunes, martes y el domingo de antes; hoy lunes; hoy domingo; cruzando el día de pago (no corta); cruzando el fin
de mes; uno de mañana (no cuenta); rotos (no cuentan); n solo cuenta k = ''. Y 150 al azar (semilla 7708) contra pro_ref.semana.
Falla con la v7.66 (no hay proWeek). Mutantes: m20 (semana desde el domingo), m21 (corta en el día de pago), m22 (n cuenta Gustitos).
"""
import datetime
from _v770 import solo_este, est_pro, gasto, leer_con, M
from _azar import al_azar

D = datetime.date
G = gasto
FIJOS = [
    ('martes', D(2026, 10, 20), est_pro([G(1, '2026-10-19', 5000), G(2, '2026-10-20', 3000, 'gus'), G(3, '2026-10-18', 7000)]), (8000, 1)),
    ('lunes', D(2026, 10, 19), est_pro([G(1, '2026-10-19', 5000), G(2, '2026-10-18', 3000)]), (5000, 1)),
    ('domingo', D(2026, 10, 25), est_pro([G(1, '2026-10-19', 5000, 'com'), G(2, '2026-10-25', 3000), G(3, '2026-10-26', 9000)]), (8000, 1)),
    ('dia_de_pago', D(2026, 10, 23), est_pro([G(1, '2026-10-19', 5000, 'rec'), G(2, '2026-10-22', 3000, 'pas')], payday=21), (8000, 0)),
    ('fin_de_mes', D(2026, 11, 1), est_pro([G(1, '2026-10-26', 1000), G(2, '2026-10-31', 2000), G(3, '2026-11-01', 4000, 'gus'), G(4, '2026-10-25', 8000)]), (7000, 2)),
    ('manana', D(2026, 10, 20), est_pro([G(1, '2026-10-21', 5000)]), (0, 0)),
    ('rotos', D(2026, 10, 20), est_pro([dict(G(1, '2026-10-20', 5000), a=0), dict(G(2, '2026-10-20', 5000), d='2026-10-32'),
                                        dict(G(3, '2026-10-20', 5000), k='zz'), dict(G(4, '2026-10-20', 5000), a=6.5), G(5, '2026-10-20', 1)]), (1, 1)),
    ('solo_gustitos', D(2026, 10, 20), est_pro([G(1, '2026-10-20', 5000, 'gus'), G(2, '2026-10-19', 5000, 'gus')]), (10000, 0)),
]


def comparar(est, hoy, app):
    if not app['has']:
        return ['sin proWeek']
    w = app['week']
    want = M.semana(est, hoy)
    return [] if (w['W'], w['n']) == want else [{'app': [w['W'], w['n']], 'modelo': list(want)}]


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844)
    for k, hoy, est, want in FIJOS:
        app = await leer_con(pg, est, hoy)
        got = (app['week']['W'], app['week']['n']) if app['has'] else 'sin proWeek'
        R[f'info_{k}'] = got
        R[f'ok_{k}'] = got == want and comparar(est, hoy, app) == []
    vistos, malos = await al_azar(pg, 7708, comparar)
    R['info_azar'] = {'vistos': vistos, 'malos': malos[:6]}
    R['ok_azar'] = vistos > 0 and not malos
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-r08', caso)
