# Modelo del revisor, v7.70 PRO. 20 oct. Escrito desde pro-reglas §3 (R1–R17, R2b, R10b) y el borrador v3 (sección 2),
# sin leer el JS del PRO (no existe). De la app solo se copia numS (index.html:2442 de la v7.64), porque R2 dice «se lee con numS».
# Python puro, enteros. Fechas como datetime.date; horas como datetime.datetime en hora de Costa Rica (sin horario de verano).
import re, calendar, datetime as dt

# ---------- numS (copia de la v7.64; R2 la nombra) ----------
_INV = re.compile('[\\s₡¢$€£­​-‏‪-‮⁠-⁤⁦-⁩]')
def numS(s):
    v = _INV.sub('', str(s).strip())
    if re.fullmatch(r'\d{1,3}(\.\d{3})+,\d{1,2}', v): v = v.replace('.', '').replace(',', '.', 1)
    elif re.fullmatch(r'\d+,\d{1,2}', v): v = v.replace(',', '.', 1)
    else: v = v.replace(',', '')
    if re.fullmatch(r'\d{1,3}(\.\d{3})+', v): v = v.replace('.', '')
    w = re.sub(r'[^\d.]', '', v)
    if w == '': return 0.0                 # Number('') es 0
    try: x = float(w)                      # Number('6.450.') es NaN: float da error
    except ValueError: return 0.0
    return max(0.0, x) if x != float('inf') else 0.0

def jround(x):  # Math.round: el .5 sube
    import math
    return math.floor(x + 0.5)

# ---------- R2: leer el monto de un aviso ----------
SEP = ' ., '
def _es_letra_o_cifra(c): return c.isalnum()
def _sin_tilde(s): return s.replace('ó', 'o').replace('Ó', 'O')

def _numeros_desde(s, i, permitir_fin_en_signo=False):
    """Números válidos de R2 que empiezan en s[i]. Devuelve la lista de (fin, texto), del más largo al más corto."""
    if i >= len(s) or not s[i].isdigit(): return []
    if i > 0 and _es_letra_o_cifra(s[i - 1]): return []
    out = []
    # (b) cifras seguidas, (a) 1–3 cifras y grupos de 3 con separador; después, decimal opcional
    j = i
    while j < len(s) and s[j].isdigit(): j += 1
    bases = [j]
    if j - i <= 3:
        k = j
        while k < len(s) and s[k] in SEP and len(s[k + 1:k + 4]) == 3 and s[k + 1:k + 4].isdigit():
            k += 4; bases.append(k)
    for b in bases:
        cands = [b]
        if b < len(s) and s[b] in '.,' and b + 1 < len(s) and s[b + 1].isdigit():
            e = b + 1
            while e < len(s) and s[e].isdigit() and e - (b + 1) < 2: e += 1
            cands.append(e)
        for e in cands:
            nxt = s[e] if e < len(s) else ''
            if nxt and _es_letra_o_cifra(nxt): continue
            if nxt and nxt in '/:-' and not permitir_fin_en_signo: continue
            out.append((e, s[i:e]))
    out.sort(key=lambda t: -t[0])
    return out

def _numeros_hasta(s, j, permitir_fin_en_signo=False):
    """Números válidos de R2 que terminan justo en s[j] (exclusivo). El más largo."""
    best = None
    for i in range(max(0, j - 40), j):
        for e, txt in _numeros_desde(s, i, permitir_fin_en_signo):
            if e == j and (best is None or i < best[0]): best = (i, txt)
    return best[1] if best else None

MARCAS = [('₡', False), ('¢', False), ('crc', True), ('colones', True), ('colon', True)]
def _marcas(s, colon_sin_numero=False):
    low = _sin_tilde(s.lower()); res = []; i = 0
    while i < len(low):
        hit = None
        for m, palabra in MARCAS:
            if low.startswith(m, i):
                if palabra:
                    if i > 0 and low[i - 1].isalpha(): continue
                    if i + len(m) < len(low) and low[i + len(m)].isalpha(): continue
                hit = m; break
        if hit:
            if hit == 'colon' and not colon_sin_numero:
                k = i
                while k > 0 and s[k - 1] in '  ': k -= 1
                if not (k > 0 and s[k - 1].isdigit()): i += len(hit); continue
            res.append((i, i + len(hit))); i += len(hit)
        else: i += 1
    return res

def leer_monto(txt, cur='₡', mut=None):
    """R2 + R2b + R16. Devuelve el monto entero que se anota, o None. mut: 'M1'…'M7' para las mutaciones de C1."""
    s = str(txt or '')
    if mut == 'M1':   # la expresión de la Q (ed_pf.py:137)
        m = re.search(r'(?:₡|CRC|colones?)\s*(\d[\d.,]*)', s, re.I)
        if not m: return None
        v = jround(numS(m.group(1))); return v if 1 <= v < 10**12 else None
    if (cur or '₡') != '₡' and mut != 'M6': return None
    fin_signo = (mut == 'M4')
    for a, b in _marcas(s, colon_sin_numero=(mut == 'M3')):
        k = b
        while k < len(s) and s[k] in '  ': k += 1
        despues = _numeros_desde(s, k, fin_signo)
        k2 = a
        while k2 > 0 and s[k2 - 1] in '  ': k2 -= 1
        antes = _numeros_hasta(s, k2, fin_signo)
        orden = [antes, despues[0][1] if despues else None] if mut == 'M2' else [despues[0][1] if despues else None, antes]
        num = next((x for x in orden if x), None)
        if num is None: continue
        x = numS(num)
        v = int(x // 1) if mut == 'M5' else jround(x)
        tope = 10**13 if mut == 'M7' else 10**12
        return v if 1 <= v < tope else None
    return None

# ---------- fechas (R4, paydays, d) ----------
def dias_mes(y, m): return calendar.monthrange(y, m)[1]
def mk(y, m, P):
    while m < 1: m += 12; y -= 1
    while m > 12: m -= 12; y += 1
    return dt.date(y, m, min(P, dias_mes(y, m)))
def periodo(hoy, P):
    """L y N como paydays(): L = el día de pago de este mes si ya llegó, si no el del mes anterior."""
    L = mk(hoy.year, hoy.month, P)
    if L > hoy: L = mk(hoy.year, hoy.month - 1, P)
    N = mk(L.year, L.month + 1, P)
    return L, N
def dias_que_faltan(ahora, P, mut=None):
    """d de R7 = daysToPayday(): de la medianoche de hoy a N, redondeado, nunca menos de 1.
       M17: Math.round desde la hora de ahora. 'ceil': Math.ceil desde la hora de ahora."""
    hoy = ahora.date(); L, N = periodo(hoy, P)
    N0 = dt.datetime(N.year, N.month, N.day)
    if mut == 'M17': x = (N0 - ahora).total_seconds() / 86400; return max(1, jround(x))
    if mut == 'ceil':
        import math; x = (N0 - ahora).total_seconds() / 86400; return max(1, math.ceil(x))
    return max(1, (N - hoy).days)
def largo_periodo(hoy, P): L, N = periodo(hoy, P); return (N - L).days

# ---------- R1/R3/R5: gastos y lo gastado ----------
GB = {'com': 'b', 'pas': 'b', 'rec': 'b', 'gus': 'q', '': 'q'}
def gasto(d, a, k): return {'d': d, 'a': a, 'k': k, 'g': GB[k]}
def lo_gastado(gastos, desde, hasta, ess, mut=None):
    """R5 con el período [desde, hasta]. Devuelve (B, Q, G)."""
    def entra(x):
        if mut == 'M9': return x['d'] <= hasta
        if mut == 'M10': return desde <= x['d']
        if mut == 'M12': return desde < x['d'] <= hasta
        return desde <= x['d'] <= hasta
    B = sum(x['a'] for x in gastos if entra(x) and GB[x['k']] == 'b')
    Q = sum(x['a'] for x in gastos if entra(x) and GB[x['k']] == 'q')
    G = Q + B if mut == 'M11' else Q + max(0, B - ess)
    return B, Q, G

# ---------- R7: la cajita «Por semana» y su hoja ----------
def semana(free, ess, G, d, st=1000, mut=None):
    """Lo que se ve: None (sin cajita), ('short', −r), ('until', monto) o ('week', semana, por_dia, d)."""
    if not (ess > 0 and free > 0): return None
    r = free if mut == 'M18' else free - G
    if r < 0: return ('short', -r)
    if mut == 'M16': st = 100
    if d < 7 and mut != 'M15':
        return ('until', jround(r / st) * st if mut == 'M14b' else (r // st) * st)
    pd = jround(r / d) if mut == 'M14' else r // d
    w = jround(7 * pd / st) * st if mut == 'M14b' else (7 * pd) // st * st
    return ('week', w, pd, d)

# ---------- R8: la semana ----------
def lunes(hoy): return hoy - dt.timedelta(days=hoy.weekday())       # weekday(): lunes 0
def esta_semana(gastos, hoy, L, mut=None):
    ini = lunes(hoy)
    if mut == 'M19': ini = hoy - dt.timedelta(days=6)
    if mut == 'M20': ini = hoy - dt.timedelta(days=(hoy.weekday() + 1) % 7)   # domingo
    if mut == 'M22': ini = max(ini, L)
    xs = [x for x in gastos if ini <= x['d'] <= hoy and (mut != 'M21' or GB[x['k']] == 'q')]
    return sum(x['a'] for x in xs), sum(1 for x in xs if x['k'] == '')

# ---------- R9: las barras (lo que se ve: el porcentaje entero y la línea) ----------
def barra(num, den):
    if not (den > 0): return None
    return max(0, min(100, (100 * num) // den))
def barras(free, ess, debt, filas, fondo_al_mes, entradas_fondo, desde_fondo, B, G, live=True, paid_desde_L=None, mut=None):
    """filas: [{'paidTotal','part','paid'}] de monthPayments(). entradas_fondo: [(fecha, monto)]."""
    out = {}
    out['basico'] = (barra(B, ess), ('Gastaste', B) if B > 0 else None)
    num = sum((x['paidTotal'] if x['paid'] else 0) for x in filas) if mut == 'M23' else sum(x['paidTotal'] + x['part'] for x in filas)
    out['deudas'] = barra(num, debt) if debt > 0 else None
    if fondo_al_mes > 0:
        dd = desde_fondo
        ap = sum(m for f, m in entradas_fondo if m > 0 and f >= dd)
        out['ahorro'] = barra(ap, fondo_al_mes)
    if free > 0 or mut == 'M25':
        out['total'] = (barra(G, free) if free > 0 else 0, ('No alcanza por', G - free) if G > free else ('Gastaste', G))
    return out

# ---------- R10: la quincena del plan ----------
def quincenas(inc, a, ess, debt, fund, yr, filas, mut=None):
    """filas: [{'due', 'parte'}]: la parte del plan del mes de cada fila (la que pesa en su quincena; para una quitada, lo pagado: T10 A).
       Devuelve (q1, q2, dA, dB)."""
    a1 = min(jround(a), inc); a2 = inc - a1
    e1 = -(-ess // 2) if mut == 'M28' else ess // 2; e2 = ess - e1
    y1 = yr // 2; y2 = yr - y1
    corte = (lambda dd: dd < 15) if mut == 'M30' else (lambda dd: dd <= 15)
    SA = sum(x['parte'] for x in filas if corte(x['due']))
    dA = SA if mut == 'M29' else min(debt, SA)
    dB = debt - dA
    f1 = fund // 2 if mut == 'M27' else 0; f2 = fund - f1
    return a1 - (e1 + dA + y1 + f1), a2 - (e2 + dB + y2 + f2), dA, dB

# ---------- R10b y las frases (12 A; P3) ----------
def pasa_plan(x, y):
    """R10: «Pasá {−x}» si x < 0 y y ≥ −x; al revés, lo mismo."""
    if x < 0 and y >= -x: return -x
    if y < 0 and x >= -y: return -y
    return None
def frases(q1, q2, h, Gh, lectura):
    """Hasta el 15 (h = 1) con Gh > 0: A = la letra (solo q2 < 0 y q1' ≥ −q2); B = R10 con q1' y q2; A2 = la letra también con Gh = 0.
       Desde el 16, el plan. Devuelve (pasa, no_alcanza)."""
    qh = q1 if h == 1 else q2; qhp = qh - Gh
    corto = -qhp if (qh >= 0 and qhp < 0) else None
    if h == 2: return pasa_plan(q1, q2), corto
    q1p = q1 - Gh
    if lectura == 'A2' or (lectura == 'A' and Gh > 0):
        return (-q2 if (q2 < 0 and q1p >= -q2) else None), corto
    if lectura == 'A' and Gh == 0: return pasa_plan(q1, q2), corto
    return pasa_plan(q1p, q2), corto   # B
