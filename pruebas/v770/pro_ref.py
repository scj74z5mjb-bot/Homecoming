"""pro_ref.py · el modelo del PRO (spec 6q.2 y 6q.3), en Python puro con enteros. No es una prueba.

Se escribió desde el texto del spec 6q (R1–R17, R2b, R10b; N1–N10) y de pro-reglas §3, no desde el JS de la app. De la app solo toma lo que ya
prueban otras pruebas: las cinco partes de monthParts() (ver `libre` de v766/_v766.py) y, para la quincena, las filas de monthPayments() con
su vencimiento y su peso (la parte del plan, K5). Lo demás lo calcula él.

Ojo (regla 12): lo escribió el mismo que construye la v7.70 (no había otro agente para escribirlo en esta sesión). Para que pueda fallar, el
lector de montos de aquí no copia el de la app: recorre el texto con otra forma (tokens), y los casos fijos de C1 tienen su número escrito a mano.
"""
import datetime, math, re

# ---------------------------------------------------------------- R1 y R3
GRUPOS = ('com', 'pas', 'rec', 'gus', '')
SRC = ('pegado', 'buzon', 'app', 'ejemplo', 'mano')


def grp(k):
    """R3: Comida, Pasajes o gasolina y Recibos salen de lo básico (b); Gustitos y Sin grupo, de lo que te queda (q). Manda k (R1)."""
    return 'b' if k in ('com', 'pas', 'rec') else 'q'


def fecha_ok(s):
    if not isinstance(s, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', s):
        return False
    try:
        datetime.date.fromisoformat(s)
        return True
    except ValueError:
        return False


def vale(x):
    """R1, R14, R16: un gasto que cuenta. Un monto que no es entero, 0, negativo, NaN, infinito o de 10¹² o más no cuenta."""
    if not isinstance(x, dict) or '__proto__' in x:
        return False
    a = x.get('a')
    ok_a = isinstance(a, int) and not isinstance(a, bool) and 1 <= a < 10 ** 12
    if isinstance(a, float) and a.is_integer() and 1 <= a < 1e12:
        ok_a = True    # en JSON 6450.0 es 6450 (Number.isInteger en JS)
    i = x.get('id')
    return (isinstance(i, str) and 0 < len(i) <= 40 and fecha_ok(x.get('d')) and ok_a and x.get('k') in GRUPOS
            and (x.get('m') is None or isinstance(x.get('m'), str)) and x.get('src') in SRC)


def validos(est):
    p = est.get('pro')
    if not isinstance(p, dict) or not isinstance(p.get('g'), list):
        return []
    return [x for x in p['g'] if vale(x)]


# ---------------------------------------------------------------- R2: el monto y el comercio (T2 A, T3 A)
SEP = ' .,  '
ESP = '   '


def _d(c):
    """Una cifra como \\d de JS: solo 0–9."""
    return bool(c) and all(x in '0123456789' for x in c)


def _es_letra(c):
    return bool(c) and c.isalpha()


def _malo(c):
    """Un número no puede empezar ni terminar pegado a una cifra, una letra, «/», «:» o «-»."""
    return bool(c) and (_d(c) or c.isalpha() or c in '/:-')


def _formas(t):
    """Todas las formas de número que caben al principio de t, de la más larga a la más corta, con su largo:
    (a) 1–3 cifras y grupos de exactamente 3 separados con SEP; (b) cifras seguidas; las dos con decimales opcionales (punto o coma y 1 o 2 cifras)."""
    out = []
    i = 0
    while i < len(t) and _d(t[i]):
        i += 1
    if i == 0:
        return out
    cabeza = i
    # (a) agrupado: la cabeza de 1 a 3 cifras y después grupos
    if cabeza <= 3:
        j = cabeza
        grupos = 0
        ends = []
        while j + 3 < len(t) + 1 and j < len(t) and t[j] in SEP and len(t[j + 1:j + 4]) == 3 and _d(t[j + 1:j + 4]):
            j += 4
            grupos += 1
            ends.append(j)
        for e in ends[::-1]:
            out.append(e)
    out.append(cabeza)   # (b) cifras seguidas
    con_dec = []
    for e in out:
        if e < len(t) and t[e] in '.,':
            k = e + 1
            while k < len(t) and _d(t[k]) and k - e - 1 < 2:
                k += 1
            if k - e - 1 >= 1:
                con_dec.append(k)
    # orden: primero las agrupadas con decimales, luego agrupadas, luego seguidas con decimales, luego seguidas (de más larga a más corta)
    todas = sorted(set(out + con_dec), reverse=True)
    return todas


def _termina_bien(t, e):
    c = t[e] if e < len(t) else ''
    if not c:
        return True
    if _malo(c):
        return False
    if c in '.,' and e + 1 < len(t) and _d(t[e + 1]):
        return False
    return True


def _numero_despues(s, j):
    while j < len(s) and s[j] in ESP:
        j += 1
    t = s[j:]
    for e in _formas(t):
        if _termina_bien(t, e):
            return t[:e]
    return None


def _numero_antes(s, i):
    t = s[:i].rstrip(ESP)
    # el número que termina justo al final de t: se prueba cada inicio posible, del más a la izquierda al más a la derecha,
    # y vale el más largo que es un número entero (todo t[ini:] calza con una forma) y empieza bien
    mejor = None
    for ini in range(len(t)):
        if not _d(t[ini]):
            continue
        pedazo = t[ini:]
        if len(pedazo) in _formas(pedazo):
            c = t[ini - 1] if ini > 0 else ''
            if c and (_malo(c) or (c in '.,' and ini >= 2 and _d(t[ini - 2]))):
                continue
            mejor = pedazo
            break
    return mejor


def _leer(v):
    """numS de la app (6l M, v7.50): «6.450,00» y «6,450.00» son 6450; «6,45» es 6.45; los espacios se quitan. Escrito aquí desde 6l M."""
    v = ''.join(c for c in v if c not in ESP)
    if re.fullmatch(r'\d{1,3}(\.\d{3})+,\d{1,2}', v):
        v = v.replace('.', '').replace(',', '.')
    elif re.fullmatch(r'\d+,\d{1,2}', v):
        v = v.replace(',', '.')
    else:
        v = v.replace(',', '')
    if re.fullmatch(r'\d{1,3}(\.\d{3})+', v):
        v = v.replace('.', '')
    try:
        return float(v)
    except ValueError:
        return 0.0


def js_round(x):
    f = math.floor(x)
    return int(f) + 1 if x - f >= 0.5 else int(f)


def monto(texto):
    """R2: el monto que se anota (0 = no se anota). Las marcas en el orden del texto; para cada una, primero el número de después y si no, el de antes."""
    s = texto or ''
    low = ''.join((c.lower() if len(c.lower()) == 1 else c) for c in s).replace('ó', 'o').replace('ò', 'o').replace('ô', 'o')
    i = 0
    while i < len(low):
        marca, largo = None, 0
        if low[i] in '₡¢':
            marca, largo = 'sim', 1
        elif not _es_letra(low[i - 1] if i else ''):
            for w in ('colones', 'colon', 'crc'):
                if low.startswith(w, i) and not _es_letra(low[i + len(w)] if i + len(w) < len(low) else ''):
                    marca, largo = w, len(w)
                    break
        if not marca:
            i += 1
            continue
        v = None if marca == 'colon' else _numero_despues(s, i + largo)
        if v is None:
            v = _numero_antes(s, i)
        if v is None:
            i += largo
            continue
        a = js_round(_leer(v))
        return a if 1 <= a < 10 ** 12 else 0
    return 0


def comercio(texto):
    """R2 (T3 A): lo que sigue a « en », hasta « el » con un número, un signo de puntuación con espacio (o al final) o el final; en mayúsculas, hasta 60."""
    s = ' '.join((texto or '').split())
    m = re.search(r'(?:^| )en ', s, re.I)
    if not m:
        return ''
    r = s[m.end():]
    e = re.search(r' el \d', r, re.I)
    if e:
        r = r[:e.start()]
    p = re.search(r'[.,;:!?](?: |$)', r)
    if p:
        r = r[:p.start()]
    return r.strip().upper()[:60]


# ---------------------------------------------------------------- fechas
def ultimo(y, m):
    return (datetime.date(y + (m == 12), m % 12 + 1, 1) - datetime.timedelta(days=1)).day


def periodo(hoy, P):
    """Del último día de pago, incluido, al siguiente; un día que el mes no tiene pasa al último del mes. (último, siguiente, días)."""
    P = max(1, min(31, int(P or 1)))

    def mk(y, m):
        y2, m2 = y + (m - 1) // 12, (m - 1) % 12 + 1
        return datetime.date(y2, m2, min(P, ultimo(y2, m2)))
    last = mk(hoy.year, hoy.month)
    if last > hoy:
        last = mk(hoy.year, hoy.month - 1)
    nxt = mk(last.year, last.month + 1)
    return last, nxt, (nxt - last).days


def dias_que_faltan(hoy, P):
    """d: de hoy al siguiente día de pago, nunca menos de 1; el día de pago, el período entero."""
    _, nxt, _ = periodo(hoy, P)
    return max(1, (nxt - hoy).days)


def lunes(hoy):
    return hoy - datetime.timedelta(days=hoy.weekday())


# ---------------------------------------------------------------- R4, R5
def suma(gs, a, b):
    B = Q = 0
    for x in gs:
        if a <= x['d'] <= b:
            if grp(x['k']) == 'b':
                B += int(x['a'])
            else:
                Q += int(x['a'])
    return B, Q


def gastado(est, hoy, ess):
    """R4 y R5: (B, Q, G) del período L ≤ d ≤ hoy, con G = Q + máx(0, B − ess)."""
    L, _, _ = periodo(hoy, est['payday'])
    B, Q = suma(validos(est), L.isoformat(), hoy.isoformat())
    return B, Q, Q + max(0, B - ess)


# ---------------------------------------------------------------- R7 (N2, N3)
def caja(est, hoy, parts):
    """N2: None (sin cajita) o (clase, monto, r, d, por_dia). clase: 'short' | 'until' | 'week'."""
    inc, ess, free = parts['inc'], parts['ess'], parts['free']
    if not (ess > 0 and inc > 0 and free > 0):
        return None
    _, _, G = gastado(est, hoy, ess)
    r = free - G
    st = 1000 if est.get('cur', '₡') in ('₡', '', None) else 1
    d = dias_que_faltan(hoy, est['payday'])
    if r < 0:
        return ('short', -r, r, d, None)
    if d < 7:
        return ('until', (r // st) * st, r, d, None)
    per = r // d
    return ('week', (7 * per // st) * st, r, d, per)


# ---------------------------------------------------------------- R8 (N4)
def semana(est, hoy):
    a, b = lunes(hoy).isoformat(), hoy.isoformat()
    L = [x for x in validos(est) if a <= x['d'] <= b]
    return sum(int(x['a']) for x in L), sum(1 for x in L if x['k'] == '')


# ---------------------------------------------------------------- R9 (N5)
def barras(est, hoy, parts, pagado_filas):
    """(lo básico, deudas, ahorro, total, línea del total). pagado_filas: Σ (paidTotal + part) de las filas de «Pagos de este mes»."""
    ess, free, debt, fund = parts['ess'], parts['free'], parts['debt'], parts['fund']
    B, _, G = gastado(est, hoy, ess)
    b_ess = min(1, B / ess) if ess > 0 else 0
    b_debt = None
    if debt > 0:
        b_debt = min(1, pagado_filas / debt) if parts['live'] else 1
    L, _, _ = periodo(hoy, est['payday'])
    add = sum(x['amount'] for x in est['fund'].get('log', []) if x['amount'] > 0 and x['date'] >= L.isoformat())
    b_fund = min(1, add / fund) if fund > 0 else None
    b_tot = min(1, G / free) if free > 0 else None
    linea = None
    if free > 0 and G > 0:
        linea = ('short', G - free) if G > free else ('spent', G)
    return b_ess, b_debt, b_fund, b_tot, linea


# ---------------------------------------------------------------- R10, R10b (N6–N10)
def quincena(est, hoy, parts, filas):
    """filas: [(vence este mes, peso)] de «Pagos de este mes» (el peso: la parte del plan con deudas con saldo; lo pagado en las quitadas y sin deudas con saldo).
    Devuelve None (sin cajitas) o un dict con q1, q2, la de hoy, la frase."""
    p = est.get('pro') or {}
    q = p.get('q') or {}
    inc, ess, yr, debt, fund = parts['inc'], parts['ess'], parts['yr'], parts['debt'], parts['fund']
    a = q.get('a')
    if not (p.get('on') is True and q.get('on') is True and isinstance(a, (int, float)) and 0 < a < inc and inc > 0):
        return None
    a1 = min(js_round(a), inc); a2 = inc - a1
    e1 = ess // 2; e2 = ess - e1; y1 = yr // 2; y2 = yr - y1
    dA = min(debt, js_round(sum(w for due, w in filas if due <= 15)))
    dB = debt - dA
    q1 = a1 - (e1 + dA + y1); q2 = a2 - (e2 + dB + y2 + fund)
    h = 1 if hoy.day <= 15 else 2
    I = hoy.replace(day=1 if h == 1 else 16)
    eh = e1 if h == 1 else e2
    Bh, Qh = suma(validos(est), I.isoformat(), hoy.isoformat())
    Gh = Qh + max(0, Bh - eh)
    qh = q1 if h == 1 else q2
    qhp = qh - Gh
    q1p = qhp if h == 1 else q1
    q2p = qhp if h == 2 else q2

    def pasa(u, v):
        if u < 0 and v >= -u:
            return -u
        if v < 0 and u >= -v:
            return -v
        return None
    move = pasa(q1p, q2) if (Gh > 0 and h == 1) else pasa(q1, q2)
    short = -qhp if (move is None and qh >= 0 and qhp < 0) else None
    return dict(a1=a1, a2=a2, e1=e1, e2=e2, y1=y1, y2=y2, dA=dA, dB=dB, s1=e1 + dA + y1, s2=e2 + dB + y2 + fund, q1=q1, q2=q2, h=h,
                Gh=Gh, qh=qh, qhp=qhp, q1p=q1p, q2p=q2p, move=move, short=short)
