"""RETIRADA (spec 6u.3, v7.80): la cajita «Por semana» (N2 y N3) salió del PRO; «Por día» vuelve (6o.1) y ahora es dayAmount() con free − G (B7). Este caso ya no
se corre (no está en NOMBRES de v770test.py) y ya no podría: pro_ref.caja y proBox no existen. La reemplaza pruebas/v780test.py c03 (los casos fijos de «Por día»
con free − G) y c13; en esta batería, t70-r12 lee dayAmount() al cambiar el día de pago. Se deja el archivo como estaba para ver qué probaba.
"""
"""t70-r07 · spec 6q.2 R7 y 6q.3 N2 (S2; PRO-2 A; T6 A): la cajita «Por semana» con lo anotado.

Casos fijos (C3 del borrador): free ₡650,000 y G ₡35,000 el 20 oct → por día ₡61,500, semana ₡430,000; el 25 oct → «Hasta el 30» ₡615,000;
d = 1, 6, 7, 8, 28 (hoy = día de pago) y 31; r = 0; G > free; r ₡2,859 y ₡2,860 con d = 20 (₡0 y ₡1,000); por día ₡999 y ₡1,000 (el borde del
millar: ₡6,000 y ₡7,000); free ≤ 0 y ess = 0 sin cajita; en dólares st = 1. Y 150 al azar (semilla 7707) contra pro_ref.caja.
Invariantes: con d ≥ 7, semana × d ≤ 7 × r; con d < 7, el monto ≤ r; en colones, múltiplo de 1,000.
Falla con la v7.66: no hay proBox. Mutantes: M13 (÷ el período), M14 (redondeo al más cercano), M15 (sin el tope de 7), M16 (st = 100), M18 (r = free).
De la revisión de la matemática del 21 oct (C1): M17 (d desde la hora, ejemplo_20_15h) y M18b («Hasta el» al millar más cercano, hasta_614600).
"""
import datetime
from _v770 import solo_este, est_pro, gasto, leer_con, M
from _azar import al_azar

D = datetime.date


def e(free=650000, G=35000, P=30, cur='₡', ess=800000, **k):
    g = [gasto(1, '2026-10-01', G, 'gus')] if G else []
    return est_pro(g, salary=free + ess, essentials=ess, payday=P, cur=cur, **k)


FIJOS = [
    ('ejemplo_20', D(2026, 10, 20), e(), ('week', 430000)),
    ('ejemplo_25', D(2026, 10, 25), e(), ('until', 615000)),
    ('d1', D(2026, 10, 29), e(), ('until', 615000)),
    ('d6', D(2026, 10, 24), e(), ('until', 615000)),
    ('d7', D(2026, 10, 23), e(), ('week', (7 * (615000 // 7)) // 1000 * 1000)),
    ('d8', D(2026, 10, 22), e(), ('week', (7 * (615000 // 8)) // 1000 * 1000)),
    ('hoy_dia_pago', D(2026, 10, 30), e(G=0), ('week', (7 * (650000 // 31)) // 1000 * 1000)),
    ('r0', D(2026, 10, 20), e(free=35000), ('week', 0)),
    ('G_mayor', D(2026, 10, 20), e(free=30000), ('short', 5000)),
    ('r2859', D(2026, 10, 10), e(free=2859, G=0), ('week', 0)),
    ('r2860', D(2026, 10, 10), e(free=2860, G=0), ('week', 1000)),
    ('pd999', D(2026, 10, 20), e(free=9990, G=0), ('week', 6000)),
    ('pd1000', D(2026, 10, 20), e(free=10000, G=0), ('week', 7000)),
    ('free0', D(2026, 10, 20), e(free=0, G=0), None),
    ('ess0', D(2026, 10, 20), e(ess=0), None),
    ('dolares', D(2026, 10, 20), e(free=6500, G=350, cur='$'), ('week', 7 * (6150 // 10))),
    # de la revisión de la matemática del 21 oct (C1): r ₡614,600 a menos de 7 días va hacia abajo al millar (M18b: ₡615,000)
    ('hasta_614600', D(2026, 10, 25), e(G=35400), ('until', 614000)),
]
# (C1, M17) d cuenta desde la medianoche de hoy, no desde la hora: el 20 oct a las 15:00 sigue siendo d = 10 y ₡430,000 (con la hora: 9 y ₡478,000)
HORAS = [('ejemplo_20_15h', D(2026, 10, 20), '15:00', e(), ('week', 430000), 10)]


def comparar(est, hoy, app):
    if not app['has']:
        return ['sin proBox']
    m = M.caja(est, hoy, app['parts'])
    b = app['box']
    got = None if b is None else (b['k'], b['n'])
    want = None if m is None else (m[0], m[1])
    out = [] if got == want else [{'app': got, 'modelo': want}]
    if b and b['k'] == 'week' and not (b['n'] * b['d'] <= 7 * b['r']):
        out.append({'invariante_semana': b})
    if b and b['k'] == 'until' and not (b['n'] <= b['r']):
        out.append({'invariante_until': b})
    if b and est.get('cur', '₡') == '₡' and b['k'] != 'short' and b['n'] % 1000:
        out.append({'millar': b})
    return out


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844)
    for k, hoy, est, want in FIJOS:
        app = await leer_con(pg, est, hoy)
        b = app['box'] if app['has'] else 'sin proBox'
        R[f'info_{k}'] = b
        R[f'ok_{k}'] = app['has'] and (None if b is None else (b['k'], b['n'])) == want and comparar(est, hoy, app) == []
    for k, hoy, hora, est, want, d in HORAS:
        app = await leer_con(pg, est, hoy, hora)
        b = app['box'] if app['has'] else 'sin proBox'
        R[f'info_{k}'] = b
        R[f'ok_{k}'] = app['has'] and b is not None and (b['k'], b['n'], b['d']) == want + (d,)
    vistos, malos = await al_azar(pg, 7707, comparar)
    R['info_azar'] = {'vistos': vistos, 'malos': malos[:6]}
    R['ok_azar'] = vistos > 0 and not malos
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-r07', caso)
