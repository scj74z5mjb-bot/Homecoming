# Modelo del revisor · v7.70 PRO construido (8c7d826) · 21 oct 2026.
# Escrito desde el spec 6q.2 y 6q.3 (R1–R17, R2b, R10b; N1–N10) con las respuestas de Wilmer (tanda PRO todo A, P3 «1 A, 2 B»; cajitas).
# No lee el JS del PRO. De la app toma solo lo que el borrador permite (sección 5): las cinco partes de monthParts(), si hay deudas con saldo
# y las filas de monthPayments() (día, si es de una deuda quitada, plan, paidTotal, part). Todo lo demás lo calcula aquí. Python puro, enteros.
import math, calendar, datetime as dt, re

def jround(x): return math.floor(x + 0.5)          # Math.round: el .5 sube
def dim(y, m): return calendar.monthrange(y, m)[1]
def mk(y, m, P):
    while m < 1: m += 12; y -= 1
    while m > 12: m -= 12; y += 1
    return dt.date(y, m, min(P, dim(y, m)))
def periodo(hoy, P):
    """L y N: del último día de pago (incluido) al siguiente; un día que el mes no tiene pasa al último del mes."""
    P = max(1, min(31, P))
    L = mk(hoy.year, hoy.month, P)
    if L > hoy: L = mk(hoy.year, hoy.month - 1, P)
    return L, mk(L.year, L.month + 1, P)
def d_faltan(hoy, P):
    """d: de la medianoche de hoy a N, nunca menos de 1; el día de pago, el período entero."""
    L, N = periodo(hoy, P)
    return max(1, (N - hoy).days)

GB = {'com': 'b', 'pas': 'b', 'rec': 'b', 'gus': 'q', '': 'q'}      # R3: manda k
SRC = {'pegado', 'mano', 'buzon', 'app', 'ejemplo'}
def fecha_ok(s):
    if not isinstance(s, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', s): return False
    try: dt.date.fromisoformat(s); return True
    except ValueError: return False
def entero(a):
    return isinstance(a, (int, float)) and not isinstance(a, bool) and math.isfinite(a) and a == int(a)
def valido(x):
    """R1, R14, R16: un gasto que cuenta."""
    if not isinstance(x, dict) or '__proto__' in x: return False
    if not isinstance(x.get('id'), str) or not x['id']: return False
    if not fecha_ok(x.get('d')): return False
    if not entero(x.get('a')) or not (1 <= x['a'] < 10**12): return False
    if x.get('k') not in GB: return False
    if 'm' in x and x['m'] is not None and not isinstance(x['m'], str): return False
    return x.get('src') in SRC

def suma(gastos, desde, hasta):
    """B y Q de los gastos que cuentan con desde ≤ d ≤ hasta (textos AAAA-MM-DD)."""
    B = Q = 0
    for x in gastos:
        if valido(x) and desde <= x['d'] <= hasta:
            if GB[x['k']] == 'b': B += int(x['a'])
            else: Q += int(x['a'])
    return B, Q

def modelo(E):
    """E: hoy (date), P (día de pago), cur, on (PRO prendido), gastos, q = {on, a}, parts = {inc, ess, debt, fund, yr}, live,
       filas = [{due, gone, plan, paidTotal, part}], fondo = [(fecha, monto)]. Devuelve lo que se ve, en números."""
    hoy = E['hoy']; H = hoy.isoformat(); L, N = periodo(hoy, E['P']); Ls = L.isoformat()
    p = E['parts']; inc, ess, debt, fund, yr = p['inc'], p['ess'], p['debt'], p['fund'], p['yr']
    free = inc - ess - debt - fund - yr
    st = 1000 if (E['cur'] or '₡') == '₡' else 1
    d = d_faltan(hoy, E['P'])
    out = {'free': free, 'L': Ls, 'N': N.isoformat(), 'd': d}
    listo = E['on'] and ess > 0 and inc > 0                        # R13
    out['listo'] = listo
    B, Q = suma(E['gastos'], Ls, H); G = Q + max(0, B - ess)       # R4, R5
    out.update(B=B, Q=Q, G=G)
    # N2 · la cajita
    box = None
    if listo and free > 0:
        r = free - G
        if r < 0: box = {'k': 'short', 'n': -r, 'r': r}
        elif d < 7: box = {'k': 'until', 'n': (r // st) * st, 'r': r}
        else:
            per = r // d
            box = {'k': 'week', 'n': (7 * per) // st * st, 'r': r, 'per': per}
    out['box'] = box
    # N4 · «Esta semana»: del lunes a hoy, todos los gastos
    lun = (hoy - dt.timedelta(days=hoy.weekday())).isoformat()
    sem = [x for x in E['gastos'] if valido(x) and lun <= x['d'] <= H]
    out['week'] = {'W': sum(int(x['a']) for x in sem), 'n': sum(1 for x in sem if x['k'] == ''), 'c': len(sem)} if listo else None
    # N5 · las barras
    if listo:
        bars = {'ess': min(1, B / ess), 'essLine': B if B > 0 else None}
        if debt > 0:
            bars['debt'] = min(1, sum((f['paidTotal'] or 0) + (f['part'] or 0) for f in E['filas']) / debt) if E['live'] else 1
        else: bars['debt'] = None
        ap = sum(m for f, m in E['fondo'] if m > 0 and f >= Ls)
        bars['fund'] = min(1, ap / fund) if fund > 0 else None
        if free > 0:
            bars['tot'] = min(1, G / free)
            bars['line'] = ('short', G - free) if G > free else (('spent', G) if G > 0 else None)
        else: bars['tot'] = None; bars['line'] = None
        out['bars'] = bars
    else: out['bars'] = None
    # N6 a N10 · la quincena
    qq = E['q'] or {}
    a = qq.get('a')
    if E['on'] and qq.get('on') is True and isinstance(a, (int, float)) and not isinstance(a, bool) and 0 < a < inc and inc > 0:
        a1 = min(jround(a), inc); a2 = inc - a1
        e1 = ess // 2; e2 = ess - e1; y1 = yr // 2; y2 = yr - y1
        dm = dim(hoy.year, hoy.month)
        w = 0
        for f in E['filas']:
            if min(f['due'], dm) <= 15:
                w += (f['plan'] or 0) if (E['live'] and not f['gone']) else (f['paidTotal'] or 0)
        dA = min(debt, jround(w)); dB = debt - dA
        s1 = e1 + dA + y1; s2 = e2 + dB + y2 + fund
        q1 = a1 - s1; q2 = a2 - s2
        h = 1 if hoy.day <= 15 else 2
        I = hoy.replace(day=1 if h == 1 else 16).isoformat()
        Bh, Qh = suma(E['gastos'], I, H); eh = e1 if h == 1 else e2
        Gh = Qh + max(0, Bh - eh)
        qh = q1 if h == 1 else q2; qhp = qh - Gh
        # N9 · «Pasá…»
        def pasa(u, v):
            if u < 0 and v >= -u: return -u
            if v < 0 and u >= -v: return -v
            return None
        if Gh == 0: mv = pasa(q1, q2)
        elif h == 1: mv = pasa(qhp, q2)
        else: mv = pasa(q1, q2)
        short = -qhp if (mv is None and qh >= 0 and qhp < 0) else None
        out['quin'] = dict(a1=a1, a2=a2, s1=s1, s2=s2, q1=q1, q2=q2, h=h, Gh=Gh, qh=qh, qhp=qhp, dA=dA, dB=dB,
                           c1=qhp if h == 1 else q1, c2=qhp if h == 2 else q2, move=mv, short=short)
    else: out['quin'] = None
    return out
