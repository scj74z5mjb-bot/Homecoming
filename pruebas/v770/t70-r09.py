"""RETIRADA (spec 6u.3, v7.80): Las barras de «Tu mes» y la línea «Gastaste {G}» (N5, R9) salieron del PRO (6u.3, 1A); 6t con el PRO ya no dibuja la barra. La cuenta que las movía (G ÷ free, B ÷ ess…) no existe; la tarjeta de lo básico trae otras barras (B6). Este caso ya no se corre (no está en NOMBRES de v770test.py) y ya no podría: lo que lee del modelo y de la app (pro_ref.barras y proBars) no existe. Se deja el archivo como estaba para ver qué probaba.
"""
"""t70-r09 · spec 6q.2 R9 y 6q.3 N5 (L32 10b, PF4 B, T7 A, T22 A; cajitas 8 B y 23 A): las barras de «Tu mes» y la línea del total.

Lo básico B ÷ ess; deudas Σ (paidTotal + part) ÷ debt de las filas (sin deudas con saldo, llena); ahorro lo agregado desde L ÷ el ahorro al mes
(solo si es > 0); el total G ÷ free (solo si free > 0) con «Gastaste {G}» o «No alcanza por {G − free}». Nada pasa de 100 %.
Casos fijos y 150 al azar (semilla 7709) contra pro_ref.barras.
Falla con la v7.66 (no hay proBars). Mutantes: m23 (deudas sin el tope), m24 (el ahorro sin el día de pago), m25 (la línea con G = free dice «No alcanza»).
De la revisión de la matemática del 21 oct (C1): M52 (sin_filas_llena).
"""
import datetime
from _v770 import solo_este, est_pro, gasto, leer_con, pagado_filas, deuda, pago, M
from _azar import al_azar

D = datetime.date
G = gasto
T = deuda('d1', 'Tarjeta', 'card', 500000, 50000, 20, apr=0)
H = D(2026, 10, 20)
FIJOS = [
    ('sin_gastos', est_pro([], debts=[T], budget=50000), (0, 0, None, 0, None)),
    ('basico_mitad', est_pro([G(1, '2026-10-01', 400000, 'com')], debts=[T], budget=50000), (0.5, 0, None, 0, None)),
    ('basico_lleno', est_pro([G(1, '2026-10-01', 900000, 'com')], debts=[T], budget=50000), (1, 0, None, 100000 / 600000, ('spent', 100000))),
    ('deuda_medio', est_pro([], debts=[dict(T, balance=475000)], budget=50000, payments=[pago('p1', 'd1', '2026-10-05', 25000)]), (0, 0.5, None, 0, None)),
    ('deuda_de_mas', est_pro([], debts=[dict(T, balance=400000)], budget=50000, payments=[pago('p1', 'd1', '2026-10-05', 100000)]), (0, 1, None, 0, None)),
    ('total_igual', est_pro([G(1, '2026-10-02', 600000, 'gus')], debts=[T], budget=50000), (0, 0, None, 1, ('spent', 600000))),
    ('total_mas', est_pro([G(1, '2026-10-02', 600001, 'gus')], debts=[T], budget=50000), (0, 0, None, 1, ('short', 1))),
    ('ahorro', est_pro([], fund={'balance': 30000, 'monthly': 60000, 'log': [{'id': 'f1', 'date': '2026-09-30', 'amount': 30000},
                                                                             {'id': 'f2', 'date': '2026-09-29', 'amount': 50000}]}), (0, None, 0.5, 0, None)),
    ('ahorro_lleno', est_pro([], fund={'balance': 90000, 'monthly': 60000, 'log': [{'id': 'f1', 'date': '2026-10-10', 'amount': 90000}]}), (0, None, 1, 0, None)),
    ('free0', est_pro([G(1, '2026-10-02', 5000, 'gus')], salary=800000), (0, None, None, None, None)),
]
# (C1, M52) sin deudas con saldo y sin filas este mes la barra de deudas va llena (T7 A, T22 A): día de pago 25, hoy 3 nov, la última deuda pagada
# el 28 oct (con M52, que usa las filas también sin deudas con saldo, va vacía). (nombre, hoy, estado, la barra de deudas)
OTROS = [('sin_filas_llena', D(2026, 11, 3), est_pro([], salary=1050000, essentials=400000, budget=0, payday=25,
                                                      debts=[deuda('d0', 'Tarjeta', 'card', 0, 20000, 28, apr=24)], payments=[pago('p0', 'd0', '2026-10-28', 50000)]), 1)]


def de_app(b):
    ln = b['line'] and (b['line']['k'], b['line']['n'])
    return (b['ess'], b['debt'], b['fund'], b['tot'], ln)


def cerca(a, b):
    return all((x is None and y is None) or (x is not None and y is not None and (abs(x - y) < 1e-9 if isinstance(x, float) or isinstance(y, float) else x == y))
               for x, y in zip(a[:4], b[:4])) and a[4] == b[4]


def comparar(est, hoy, app):
    if not app['has']:
        return ['sin proBars']
    m = M.barras(est, hoy, app['parts'], pagado_filas(app))
    m = (m[0], m[1], m[2], m[3], m[4])
    a = de_app(app['bars'])
    return [] if cerca(a, m) else [{'app': a, 'modelo': m}]


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844)
    for k, est, want in FIJOS:
        app = await leer_con(pg, est, H)
        got = de_app(app['bars']) if app['has'] else 'sin proBars'
        R[f'info_{k}'] = got
        R[f'ok_{k}'] = app['has'] and cerca(got, want) and comparar(est, H, app) == []
    for k, hoy, est, want in OTROS:
        app = await leer_con(pg, est, hoy)
        got = de_app(app['bars']) if app['has'] else 'sin proBars'
        R[f'info_{k}'] = got
        R[f'ok_{k}'] = app['has'] and got[1] == want and comparar(est, hoy, app) == []
    vistos, malos = await al_azar(pg, 7709, comparar)
    R['info_azar'] = {'vistos': vistos, 'malos': malos[:6]}
    R['ok_azar'] = vistos > 0 and not malos
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-r09', caso)
