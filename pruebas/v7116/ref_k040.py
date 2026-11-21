"""ref_k040.py · la cuenta de 6bw.3 (K040, v7.116) escrita desde el spec, sin leer el código de la app. No es una prueba.

Base: la referencia de la Revisión (/tmp/claude-0/rev6bw/ref.py, regla «r2»), reescrita aquí solo para lo que piden las pruebas: estados SIN
deudas con saldo (!live). Con deudas con saldo la v7.116 no cambia nada (116-Q28): ahí se compara con la v7.115 congelada, no con este modelo.

Lo que dice el spec (6bw.3, N6, 6l R6 a, 6ad.2 nota E, 6an.5, 6bl.1):
  · L = el último día de pago <= hoy (el día de pago se recorta al último día del mes).
  · debt = lo pagado en el período (6l R6 a): Σ total de los pagos sin «extra» con fecha >= L (y <= hoy), redondeado al colón.
  · prev (solo sin deudas con saldo) = Σ total de los pagos sin «extra», con fecha >= L y fecha < día 1 de este mes. SIN filtro por mes.
  · w = las filas de este mes (los pagos sin «extra» cuyo mes, `mes` o el de la fecha, es este) de las deudas que vencen el 15 o antes: lo
    pagado de cada fila redondeado al colón (paidTotal), menos el total de sus pagos que ya están en prev (pago por pago).
  · dA = mín(debt, redondeo(w + prev)), dB = debt − dA.
  · a1 = mín(redondeo(a), inc), a2 = inc − a1; lo básico por mitades (la primera hacia abajo); el ahorro entero en la segunda.
  · q1 = a1 − (e1 + dA), q2 = a2 − (e2 + dB + ahorro). Gastos «Otros» del período: G; del 1 al 15 todo G va a la primera (G1 = G); desde el 16,
    G1 = lo de hasta el 15 (0 si L es después del 15). q1' = q1 − G1, q2' = q2 − G2.
  · La cajita «Esta quincena»: del 1 al 15, q1' + mín(0, q2'); del 16 en adelante, «Lo que te queda» (free − G).
  · «Pasá {x} de la otra quincena.»: si q1' < 0 y q2' >= −q1', x = −q1'; si q2' < 0 y q1' >= −q2', x = −q2'.
regla='v115': prev = 0 y w sin restar nada (la v7.115). mut: 'M2' (prev con filtro por mes), 'M3' (prev a la segunda), 'M5' (sin el filtro de L),
'M6' (cuenta los «extra»), 'M8' (sin redondeo), 'WD' (w sin restar los pagos de prev). Solo para documentar qué estado atrapa a cuál.
"""
import calendar, datetime as dt

D = dt.date.fromisoformat


def payday_in(y, m, P):
    return dt.date(y, m, min(P, calendar.monthrange(y, m)[1]))


def last_payday(hoy, P):
    p = payday_in(hoy.year, hoy.month, P)
    if hoy >= p:
        return p
    y, m = (hoy.year, hoy.month - 1) if hoy.month > 1 else (hoy.year - 1, 12)
    return payday_in(y, m, P)


def mes_de(p):
    return p.get('mes') or p['date'][:7]


def modelo(e, hoy, regla='v116', mut=None):
    hoy = D(hoy) if isinstance(hoy, str) else hoy
    ym = hoy.strftime('%Y-%m'); dia1 = hoy.replace(day=1)
    L = last_payday(hoy, e['P'])
    assert not any(d['balance'] > .005 for d in e['debts']), 'el modelo es solo para estados sin deudas con saldo'
    pays = e['pays']
    debt = round(sum(p['total'] for p in pays if not p.get('extra') and L <= D(p['date']) <= hoy))
    dim = calendar.monthrange(hoy.year, hoy.month)[1]
    vence = {d['id']: min(d['due'], dim) for d in e['debts']}
    prev = []
    if regla == 'v116' and debt > 0 and mut != 'M3':
        prev = [p for p in pays if (not p.get('extra') or mut == 'M6') and (L <= D(p['date']) or mut == 'M5') and D(p['date']) < dia1
                and (mut != 'M2' or mes_de(p) < ym)]
    en_prev = set(id(p) for p in prev)
    filas = {}
    for p in pays:
        if not p.get('extra') and mes_de(p) == ym:
            filas.setdefault(p['debt'], []).append(p)
    w = 0.0
    for k, ps in filas.items():
        if vence[k] > 15:
            continue
        tot = round(sum(p['total'] for p in ps))
        if mut != 'WD':
            tot -= sum(p['total'] for p in ps if id(p) in en_prev)
        w += tot
    pv = sum(p['total'] for p in prev)
    dA = (min(debt, (w + pv) if mut == 'M8' else round(w + pv)) if debt > 0 else 0)
    dB = debt - dA
    inc, ess, fund = e['inc'], e['ess'], e['fund']
    a1 = min(round(e['a']), inc); a2 = inc - a1
    e1 = ess // 2; e2 = ess - e1
    q1 = a1 - (e1 + dA); q2 = a2 - (e2 + dB + fund)
    free = inc - ess - debt - fund
    def g_hasta(h):
        return sum(a for a, f, k in e.get('gastos', []) if k == 'otros' and L <= D(f) <= h)
    G = g_hasta(hoy)
    h = 1 if hoy.day <= 15 else 2
    G1 = G if h == 1 else (0 if L > hoy.replace(day=15) else g_hasta(min(hoy, hoy.replace(day=15))))
    G2 = G - G1
    q1p, q2p = q1 - G1, q2 - G2
    caj = q1p + min(0, q2p) if h == 1 else free - G
    move = -q1p if (q1p < 0 and q2p >= -q1p) else (-q2p if (q2p < 0 and q1p >= -q2p) else None)
    return dict(L=L.isoformat(), debt=debt, w=w, prev=pv, dA=dA, dB=dB, a1=a1, a2=a2, q1p=q1p, q2p=q2p, sale1=q1 - a1, sale2=q2 - a2,
                caj=caj, h=h, left=free - G, move=move)


# ---------------------------------------------------------------- los estados (los mismos de la Revisión: run.py de /tmp/claude-0/rev6bw)
def base(P, pays, debts=None, a=500000, fund=0, gastos=(), live=False):
    ds = debts or [dict(id='v', name='Tarjeta Roja', balance=0, min=20000, due=5)]
    e = dict(inc=1000000, ess=400000, fund=fund, a=a, P=P, debts=list(ds), pays=list(pays), gastos=list(gastos), budget=100000, live=live)
    if live:
        e['debts'] = list(ds) + [dict(id='p', name='Préstamo del banco', type='loan', balance=1000000, min=50000, due=20)]
        e['budget'] = 50000
    return e


def dias_grilla(y, m, P, X):
    N = payday_in(y, m, P)
    out = {X, dt.date(y, m, 1), dt.date(y, m, 2), dt.date(y, m, 8), dt.date(y, m, 15), dt.date(y, m, 16), dt.date(y, m, 20),
           N - dt.timedelta(days=1), N, N + dt.timedelta(days=1)}
    return sorted(d.isoformat() for d in out)


def grilla():
    """La cuadrícula de 6bw.3: pago el último día del mes anterior (o el día de pago, si cae ese día); días de pago 15, 24, 28, 30 y 31;
    vence el 5 (nov 2026 y feb 2027) y el 20 (nov); con y sin un Préstamo vivo. [(nombre, estado, días, info)]."""
    C = []
    for (y, m) in ((2026, 11), (2027, 2)):
        for P in (15, 24, 28, 30, 31):
            py, pm = (y, m - 1) if m > 1 else (y - 1, 12)
            Lp = payday_in(py, pm, P); ult = dt.date(py, pm, calendar.monthrange(py, pm)[1]); X = ult if Lp < ult else Lp
            for due in (5, 20):
                for live in (False, True):
                    if due == 20 and (live or (y, m) == (2027, 2)):
                        continue
                    nm = f'grilla P{P} {y}-{m:02d} vence{due}{" viva" if live else ""}'
                    e = base(P, [dict(debt='v', date=X.isoformat(), total=300000)], debts=[dict(id='v', name='Tarjeta Roja', balance=0, min=20000, due=due)], live=live)
                    C.append((nm, e, dias_grilla(y, m, P, X), dict(P=P, y=y, m=m, due=due, live=live, X=X.isoformat())))
    return C


V5 = dict(id='v', name='Tarjeta Roja', balance=0, min=20000, due=5)
PR = lambda due: dict(id='p', name='Préstamo del banco', type='loan', balance=0, min=50000, due=due)


def otros_estados():
    """Los demás estados de la Revisión (57 días): [(nombre, estado, días)]."""
    C = []
    for P in (30, 24):
        for due in (5, 20):
            C.append((f'adelanto1 P{P} vence{due}', base(P, [dict(debt='v', date='2026-10-31', total=300000, mes='2026-11')], debts=[dict(V5, due=due)]),
                      ['2026-10-31', '2026-11-01', '2026-11-02', '2026-11-15', '2026-11-16', '2026-11-20']))
    C.append(('dos deudas', base(30, [dict(debt='v', date='2026-10-31', total=200000), dict(debt='p', date='2026-10-31', total=100000, mes='2026-11')],
                                  debts=[V5, dict(PR(20), min=100000)]), ['2026-10-31', '2026-11-02', '2026-11-16']))
    C.append(('extra 31oct', base(30, [dict(debt='v', date='2026-10-31', total=300000, extra=True)]), ['2026-11-02']))
    C.append(('extra + nov vence20', base(30, [dict(debt='v', date='2026-10-31', total=100000, extra=True), dict(debt='p', date='2026-11-08', total=200000)],
                                           debts=[V5, PR(20)]), ['2026-11-10']))
    C.append(('antes de L + nov vence20', base(30, [dict(debt='v', date='2026-10-29', total=100000), dict(debt='v', date='2026-10-31', total=50000),
                                                    dict(debt='p', date='2026-11-08', total=250000)], debts=[V5, PR(20)]), ['2026-11-10']))
    for due in (5, 20):
        C.append((f'P15 pago 20oct vence{due}', base(15, [dict(debt='v', date='2026-10-20', total=300000)], debts=[dict(V5, due=due)]),
                  ['2026-10-20', '2026-10-31', '2026-11-01', '2026-11-14', '2026-11-15']))
    for due in (10, 25):
        C.append((f'31oct + nov vence{due}', base(30, [dict(debt='v', date='2026-10-31', total=200000), dict(debt='p', date='2026-11-08', total=100000)],
                                                  debts=[V5, PR(due)]), ['2026-11-08', '2026-11-16']))
    for due in (10, 25):
        C.append((f'centimos vence{due}', base(30, [dict(debt='v', date='2026-10-31', total=300000.40), dict(debt='p', date='2026-11-08', total=100000.30)],
                                              debts=[V5, PR(due)]), ['2026-11-09']))
    for a in (300000, 450000):
        C.append((f'a={a}', base(30, [dict(debt='v', date='2026-10-31', total=300000)], a=a), ['2026-11-02', '2026-11-16']))
    C.append(('fondo 100k', base(30, [dict(debt='v', date='2026-10-31', total=300000)], fund=100000), ['2026-11-02', '2026-11-16']))
    C.append(('otros 31oct', base(30, [dict(debt='v', date='2026-10-31', total=300000)], gastos=[(100000, '2026-10-31', 'otros')]),
              ['2026-10-31', '2026-11-02', '2026-11-16']))
    C.append(('viva + adelanto vence20', base(30, [dict(debt='v', date='2026-10-31', total=300000, mes='2026-11')], debts=[dict(V5, due=20)], live=True), ['2026-11-02']))
    C.append(('viva + adelanto vence5', base(30, [dict(debt='v', date='2026-10-31', total=300000, mes='2026-11')], debts=[V5], live=True), ['2026-11-02']))
    return C


def control8():
    """6bw.6 control 8: la Tarjeta vence el 5, con ₡100,000 el 31 oct como adelanto de noviembre; el Préstamo vence el 20, con ₡200,000 el 8 nov."""
    return base(30, [dict(debt='v', date='2026-10-31', total=100000, mes='2026-11'), dict(debt='p', date='2026-11-08', total=200000)], debts=[V5, PR(20)])
