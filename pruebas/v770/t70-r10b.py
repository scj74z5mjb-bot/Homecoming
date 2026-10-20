"""t70-r10b · spec 6q.2 R10b y 6q.3 N7, N9 y N10 (PRO-6 B, P3 «1 A, 2 B», cajitas 11 A y 12 A): la quincena de hoy y su frase.

Casos fijos del spec N9/N10:
  plan de la pregunta N2 (₡1,000,000; ₡700,000 del 1 al 15; lo básico ₡400,000; ahorro ₡200,000; q1 ₡500,000, q2 −₡100,000):
    hoy 20 sin gastos → la de hoy −₡100,000 y «Pasá ₡100,000»; hoy 10 con ₡450,000 de Gustitos → ₡50,000 sin frase;
    con ₡520,000 → −₡20,000 y «no alcanza por ₡20,000».
  caso 1 de P3 (₡300,000 del 1 al 15, sin deudas, plan ₡100,000 / ₡300,000, ₡150,000 de Gustitos el 10) → −₡50,000 y solo «Pasá ₡50,000».
  caso 2 (más ₡2,500) → −₡52,500 y «Pasá ₡52,500».
Bordes: el 15 es de la primera y el 16 de la segunda; lo del 1 al 15 no cuenta el 16; Comida ₡200,001 con la mitad de lo básico ₡200,001 da Gh = 0;
cuenta desde el 1 aunque el día de pago sea el 5 (I < L); desde el 16 con gastos, «Pasá» sale del plan. Y 150 al azar contra pro_ref.quincena.
Falla con la v7.66 (no hay proQuin). Mutantes: m15 a m19 de mutantes.py.
"""
import datetime
from _v770 import solo_este, est_pro, gasto, leer_con, filas_peso, M
from _azar import al_azar

D = datetime.date


def n2(g=(), **k):
    return est_pro(g, q={'on': True, 'a': 700000}, **dict(dict(salary=1000000, essentials=400000, fund={'balance': 0, 'monthly': 200000, 'log': []}), **k))


def p3(g=(), **k):
    return est_pro(g, q={'on': True, 'a': 300000}, **dict(dict(salary=800000, essentials=400000), **k))


G = lambda i, d, a, k='gus': gasto(i, d, a, k)
# (nombre, hoy, estado, (h, Gh, la de hoy, move, short))
FIJOS = [
    ('n2_20', D(2026, 10, 20), n2(), (2, 0, -100000, 100000, None)),
    ('n2_10_450', D(2026, 10, 10), n2([G(1, '2026-10-03', 450000)]), (1, 450000, 50000, None, None)),
    ('n2_10_520', D(2026, 10, 10), n2([G(1, '2026-10-03', 520000)]), (1, 520000, -20000, None, 20000)),
    ('p3_1', D(2026, 10, 10), p3([G(1, '2026-10-10', 150000)]), (1, 150000, -50000, 50000, None)),
    ('p3_2', D(2026, 10, 10), p3([G(1, '2026-10-10', 150000), G(2, '2026-10-09', 2500)]), (1, 152500, -52500, 52500, None)),
    ('dia15', D(2026, 10, 15), p3([G(1, '2026-10-15', 150000)]), (1, 150000, -50000, 50000, None)),
    ('dia16', D(2026, 10, 16), p3([G(1, '2026-10-15', 150000)]), (2, 0, 300000, None, None)),
    ('dia16_gasto', D(2026, 10, 16), p3([G(1, '2026-10-16', 350000)]), (2, 350000, -50000, None, 50000)),
    ('comida_mitad', D(2026, 10, 20), p3([G(1, '2026-10-16', 200001, 'com')], essentials=400001), (2, 0, 299999, None, None)),
    ('comida_mas', D(2026, 10, 20), p3([G(1, '2026-10-16', 200002, 'com')], essentials=400001), (2, 1, 299998, None, None)),
    ('desde_1_con_L5', D(2026, 10, 10), p3([G(1, '2026-10-02', 150000)], payday=5), (1, 150000, -50000, 50000, None)),
    ('n2_20_gasto', D(2026, 10, 20), n2([G(1, '2026-10-17', 1000)]), (2, 1000, -101000, 100000, None)),
    ('futuro', D(2026, 10, 10), p3([G(1, '2026-10-11', 150000)]), (1, 0, 100000, None, None)),
]


def comparar(est, hoy, app):
    if not app['has']:
        return ['sin proQuin']
    m = M.quincena(est, hoy, app['parts'], filas_peso(app))
    a = app['quin']
    if m is None or a is None:
        return [] if (m is None and a is None) else [{'app': a and a.get('qhp'), 'modelo': m and m['qhp']}]
    return [{k: [a.get(k), m[k]]} for k in ('h', 'Gh', 'qh', 'qhp', 'q1p', 'q2p', 'move', 'short') if a.get(k) != m[k]]


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844)
    for k, hoy, est, want in FIJOS:
        app = await leer_con(pg, est, hoy)
        q = app['quin'] if app['has'] else None
        got = None if not q else (q['h'], q['Gh'], q['qhp'], q['move'], q['short'])
        R[f'info_{k}'] = got if app['has'] else 'sin proQuin'
        R[f'ok_{k}'] = app['has'] and got == want and comparar(est, hoy, app) == []
    vistos, malos = await al_azar(pg, 7711, comparar)
    R['info_azar'] = {'vistos': vistos, 'malos': malos[:6]}
    R['ok_azar'] = vistos > 0 and not malos
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-r10b', caso)
