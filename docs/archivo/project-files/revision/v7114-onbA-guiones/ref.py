# ref.py · referencia independiente (escrita desde el spec 6l N/Q y K-2 a de la v7.114, no copiada de dropOnb ni de monthPayments).
# 1) ref_onb: «Faltan de anotar» (la deuda de la bienvenida, onb) — lo que falta y su pago al mes.
#    falta = o0 − lo pagado a ella − lo anotado (b0 de tus deudas) − lo pagado a deudas que quitaste; se va sola si falta ≤ 0 o si o0 − lo pagado a ella ≤ 0.
#    pago (K-2 a, v7.114, opción A) = min(falta, redondeo(m0 × max(0, o0 − anotado − pagado a quitadas) ÷ o0)); colones al colón, otra moneda al céntimo.
#    pago (antes de la v7.114) = min(falta, redondeo(m0 × falta ÷ (o0 − lo pagado a ella))).  minFix: min(pago que pusiste, falta).
#    Sin o0 guardado: o0 = saldo + lo pagado a ella, m0 = su pago de ahora.
# 2) ref_mes: el reparto del mes (spec 6e5 B, 6l U2 regla 2, 6bh.3): saldos de inicio de mes, el mes 1 del motor (interés, pólizas, mínimos, lo de más por orden;
#    «Faltan de anotar» de última; compras a cuotas sin lo de más), y las partes en colones con el piso de lo que cobra el banco (split de mathcheck.py, escrito desde 6bh.3).
import math

def jround(x): return math.floor(x + 0.5)                     # Math.round de JS (las mitades hacia arriba)
def cents(n):
    n = float(n)
    if abs(n) >= 1e15: return n
    return math.floor((n + 2.220446049250313e-16) * 100 + 0.5) / 100

def principal(p):
    red = p.get('red', 0); red = red if isinstance(red, (int, float)) and 0 < red < 1 else 0
    return max(0, p['total'] - p.get('interest', 0) - p.get('ins', 0) - red)

def ref_onb(st, formula='A', ym='2026-11'):
    """Devuelve {id: ('se_va',) o ('queda', saldo, pago)} y la lista de deudas como quedaría (para ref_mes)."""
    debts = [dict(d) for d in st['debts']]; pays = st.get('payments', [])
    ids = {d['id'] for d in debts}
    onbs = [d for d in debts if d.get('onb') is True]
    if not onbs: return {}, debts
    own = [d for d in debts if d.get('onb') is not True]
    paid_to = lambda i: sum(principal(p) for p in pays if p.get('debt') == i)
    for d in own:   # una deuda guardada sin b0 cuenta con lo que tenía al anotarla (saldo + lo pagado); una en 0 no cuenta
        if not (isinstance(d.get('b0'), (int, float)) and d['b0'] > 0) and d['balance'] > .005: d['b0'] = cents(d['balance'] + paid_to(d['id']))
    got = sum(max(0, d['b0']) for d in own if isinstance(d.get('b0'), (int, float)))
    if not got > .005 and not any(isinstance(o.get('o0'), (int, float)) for o in onbs): return {o['id']: ('queda', o['balance'], o['min']) for o in onbs}, debts
    out = {}
    for o in onbs:
        paid = paid_to(o['id'])
        gone = sum(principal(p) for p in pays if p.get('debt') is not None and p['debt'] != o['id'] and p['debt'] not in ids)
        if not (isinstance(o.get('o0'), (int, float)) and o['o0'] > 0):
            o['o0'] = cents(o['balance'] + paid); o['m0'] = o['min']
            if formula.startswith('A3'): o['p0'] = cents(paid)   # 5cb675c4: al capturar o0 se guarda lo pagado a ella en ese momento
        o0 = o['o0']; m0 = max(0, o.get('m0') or 0)
        falta = cents(o0 - paid - got - gone)
        if not falta > .005 or not (o0 - paid) > .005:
            out[o['id']] = ('se_va',); debts = [d for d in debts if d is not o]; continue
        R = jround if st.get('cur', '₡') == '₡' else cents
        ini = cents(falta + sum(principal(p) for p in pays if p.get('debt') == o['id'] and not p.get('extra') and ((p.get('mes') or p['date'][:7]) == ym or (p.get('mes') or '') > ym)))   # este mes y los adelantos (advP)
        if o.get('minFix'): pago = o['min'] if formula in ('A_sincap2', 'A2_sincap') else min(o['min'], ini if formula in ('A_inicio2', 'A2_inicio', 'A4_inicio', 'A3_inicio') else falta)
        elif formula == 'A': pago = min(falta, R(m0 * max(0, o0 - got - gone) / o0))
        elif formula in ('A2', 'A2_inicio', 'A2_sincap'):   # 98e321b6: L = o0 − lo pagado antes de armar el plan (pre:1)
            L = o0 - sum(principal(p) for p in pays if p.get('debt') == o['id'] and p.get('pre'))
            x = R(m0 * max(0, L - got - gone) / L)
            pago = min(falta, x) if formula == 'A2' else min(ini, x) if formula == 'A2_inicio' else x
        elif formula in ('A3', 'A3_inicio'):   # 5cb675c4: L = o0 − p0 (p0 número, 0 ≤ p0 < o0); si no, o0 − lo pagado con pre:1
            p0 = o.get('p0')
            ok = isinstance(p0, (int, float)) and not isinstance(p0, bool) and p0 == p0 and p0 >= 0 and p0 < o0
            L = o0 - (p0 if ok else sum(principal(p) for p in pays if p.get('debt') == o['id'] and p.get('pre')))
            x = R(m0 * max(0, L - got - gone) / L)
            pago = min(falta, x) if formula == 'A3' else min(ini, x)
        elif formula == 'A4_inicio':   # arreglo f4: como A2_inicio, pero mientras el plan no está armado cuenta todo lo pagado a ella (pagos viejos sin pre)
            np_ = st.get('planDone') is not True
            L = o0 - sum(principal(p) for p in pays if p.get('debt') == o['id'] and (p.get('pre') or np_))
            pago = min(ini, R(m0 * max(0, L - got - gone) / L))
        elif formula in ('A_sincap', 'A_sincap2'): pago = R(m0 * max(0, o0 - got - gone) / o0)          # arreglo candidato: sin tope
        elif formula in ('A_inicio', 'A_inicio2'):                                                         # arreglo candidato: el tope es el saldo al empezar el mes
            ini = cents(falta + sum(principal(p) for p in pays if p.get('debt') == o['id'] and not p.get('extra') and ((p.get('mes') or p['date'][:7]) == ym or (p.get('mes') or '') > ym)))   # este mes y los adelantos (advP)
            pago = min(ini, R(m0 * max(0, o0 - got - gone) / o0))
        else: pago = min(falta, R(m0 * falta / (o0 - paid)))
        o['balance'] = falta; o['min'] = pago
        out[o['id']] = ('queda', falta, pago)
    return out, debts

# ---- el reparto del mes ----
def due_min(d, i1=0):
    b = d['balance']
    if b <= .005: return 0
    it = max(cents(max(b, 0) * (d.get('apr') or 0) / 1200), i1 or 0)
    return math.ceil(cents(min(d['min'], (d.get('ins') or 0) + cents(b + it))) - .005)

def rank(ds, method):
    idx = [i for i, d in enumerate(ds) if d['balance'] > .005]
    hot = any(ds[i].get('apr', 0) > 0 for i in idx)
    c = lambda i: 2 if ds[i].get('onb') is True else (1 if hot and ds[i].get('type') == 'cuotas' else 0)
    if method == 'avalanche': return sorted(idx, key=lambda i: (c(i), -ds[i].get('apr', 0), ds[i]['balance']))
    return sorted(idx, key=lambda i: (c(i), ds[i]['balance']))

def mes1(ds, budget, method, int1):
    """El mes 1 del motor sobre los saldos de inicio. Devuelve (short, alloc, cobro, clears)."""
    ds = [dict(d) for d in ds]; n = len(ds)
    start = [d['balance'] for d in ds]
    budget = cents(budget)
    if budget < cents(sum(due_min(d, int1[i]) for i, d in enumerate(ds))) - .005: return True, None, None, None
    a = [0.0] * n; c = [0.0] * n; pot = budget
    for i, d in enumerate(ds):
        it = cents(max(d['balance'], 0) * (d.get('apr') or 0) / 1200)
        if d['balance'] > .005 and int1[i] > it: it = int1[i]
        d['balance'] = cents(d['balance'] + it)
    for i, d in enumerate(ds):
        if d['balance'] > .005 and (d.get('ins') or 0) > 0:
            f = cents(min(d['ins'], pot)); pot = cents(pot - f); a[i] = cents(a[i] + f); c[i] = cents(c[i] + f)
    for i, d in enumerate(ds):
        p = cents(min(d['balance'], max(0, d['min'] - (d.get('ins') or 0)), pot)); d['balance'] = cents(d['balance'] - p); pot = cents(pot - p)
        a[i] = cents(a[i] + p); c[i] = cents(c[i] + p)
    for i in [j for j in rank(ds, method) if ds[j].get('type') != 'cuotas']:
        if pot <= .005: break
        p = cents(min(pot, ds[i]['balance'])); ds[i]['balance'] = cents(ds[i]['balance'] - p); pot = cents(pot - p); a[i] = cents(a[i] + p)
    clears = [start[i] > .005 and ds[i]['balance'] <= .005 for i in range(n)]
    return False, a, c, clears

def split(alloc, c, clears):
    """mathcheck.py (spec 6bh.3): colones enteros, la suma la de antes; nadie bajo lo que cobra el banco; la que termina, no menos que lo que falta."""
    r = [math.floor(x + 1e-9) for x in alloc]; left = jround(sum(alloc)) - sum(r)
    for i in sorted([i for i in range(len(alloc)) if alloc[i] > 0], key=lambda i: -(alloc[i] - r[i])):
        if left > 0: r[i] += 1; left -= 1
    lo = [max(math.ceil(c[i] - 1e-9), math.ceil(alloc[i] - 1e-9) if clears[i] else 0) if alloc[i] > 0 else 0 for i in range(len(alloc))]; falta = 0
    for i in range(len(r)):
        if alloc[i] > 0 and r[i] < lo[i]: falta += lo[i] - r[i]; r[i] = lo[i]
    for i in sorted([i for i in range(len(alloc)) if alloc[i] - c[i] > .005 and not clears[i]], key=lambda i: -(alloc[i] - c[i])):
        while falta > 0 and r[i] > lo[i]: r[i] -= 1; falta -= 1
    return r

def ref_mes(debts, pays, budget, method, ym):
    """La parte del plan del mes de cada deuda (lo que la fila pide antes de pagar), con los saldos de inicio del mes.
    Los pagos de este mes a deudas quitadas salen del pago del mes (8d.1) y son filas aparte. Devuelve {id: parte} y {id_quitada: monto}."""
    ids = {d['id'] for d in debts}
    reg = lambda i: [p for p in pays if p.get('debt') == i and not p.get('extra') and p['date'][:7] == ym]
    start = [dict(d, balance=cents(d['balance'] + sum(principal(p) for p in reg(d['id'])))) for d in debts]
    int1 = [cents(sum(p.get('interest', 0) for p in reg(d['id']))) for d in debts]
    gone = {}
    for p in pays:
        if not p.get('extra') and p['date'][:7] == ym and p.get('debt') not in ids: gone.setdefault(p['debt'], []).append(p)
    goneAmt = {k: jround(sum(p['total'] for p in v)) for k, v in gone.items()}
    B = max(0, jround(budget) - sum(goneAmt.values()))
    short, a, c, cl = mes1(start, B, method, int1)
    if short: return {d['id']: due_min(d, int1[i]) for i, d in enumerate(start)}, goneAmt, True
    r = split(a, c, cl)
    return {d['id']: r[i] for i, d in enumerate(start)}, goneAmt, False
