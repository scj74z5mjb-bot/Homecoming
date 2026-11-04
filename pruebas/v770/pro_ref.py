"""pro_ref.py · el modelo del PRO (spec 6q.2 y 6q.3, al día con 6u, v7.80), en Python puro con enteros. No es una prueba.

Puesta al día con el spec «6ad, v7.87» (1 nov, «anotar gratis»): bg() y quincena() siguen 6ad.2 (hay tarjeta con salario y lo básico, con el PRO o
sin él; sin grupos, M = ess y G = máx(0, Sg − M) + O; la cajita de hoy resta G) y 6ad.1 (la quincena es gratis). 6u.6 «con ok falso, G = 0» y B1d
quedan reemplazados.

Puesta al día con el spec «6u, v7.80» (29 oct): cada cambio de esta versión del modelo cita su línea de 6u. Salen las funciones de lo que 6u.3 retiró
(`caja` = «Por semana», N2 y N3; `semana` = «Esta semana», R8; `barras` = las barras de «Tu mes», R9): ya no hay nada que modelar. R3, R4 y R5 las
reemplazan B4 a B7 (`sumas`, `bg`). Lo que no se nombra en 6u.3 sigue como estaba (R1, R2, R10, R12, R14, R16).

Se escribió desde el texto del spec 6q (R1–R17, R2b, R10b; N1–N10) y de pro-reglas §3, no desde el JS de la app. De la app solo toma lo que ya
prueban otras pruebas: las cinco partes de monthParts() (ver `libre` de v766/_v766.py) y, para la quincena, las filas de monthPayments() con
su vencimiento y su peso (la parte del plan, K5). Lo demás lo calcula él.

Ojo (regla 12): lo escribió el mismo que construye la v7.70 (no había otro agente para escribirlo en esta sesión). Para que pueda fallar, el
lector de montos de aquí no copia el de la app: recorre el texto con otra forma (tokens), y los casos fijos de C1 tienen su número escrito a mano.
"""
import datetime, math, re

# ---------------------------------------------------------------- R1 y B3
# 6u.2 B3: «k ∈ los 5 id u otros»; los gastos de la v7.70 se pasan al abrir la app y al leer un archivo viejo (com → comida, pas → pasajes, rec → casa,
# gus → gustos, '' → otros); cualquier otro k se descarta; g deja de usarse.
BG_IDS = ('casa', 'comida', 'pasajes', 'familia', 'gustos')
GRUPOS = BG_IDS + ('otros',)
VIEJOS = {'com': 'comida', 'pas': 'pasajes', 'rec': 'casa', 'gus': 'gustos', '': 'otros'}
COLORES = ('dorado', 'verde', 'celeste', 'rosado', 'violeta')          # 6u.2 B1 y D4
DE_FABRICA = dict(zip(BG_IDS, COLORES))                                 # D4 (el orden de D1: Casa dorado, Comida verde, Pasajes celeste, Familia rosado, Gustitos violeta)
SRC = ('pegado', 'buzon', 'app', 'ejemplo', 'mano')


def migrar(k):
    """6u.2 B3: el k de un gasto de la v7.70 pasa al nuevo; un k ya nuevo o raro se queda como está (si es raro, vale() lo descarta)."""
    return VIEJOS[k] if isinstance(k, str) and k in VIEJOS else k


def fecha_ok(s):
    if not isinstance(s, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', s):
        return False
    try:
        datetime.date.fromisoformat(s)
        return True
    except ValueError:
        return False


def vale(x):
    """R1, R14, R16 y 6u.2 B3: un gasto que cuenta. Un monto que no es entero, 0, negativo, NaN, infinito o de 10¹² o más no cuenta."""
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


def dias_periodo(hoy, P):
    """6u.2 B7 (con 6o.1 C1 y C2): «Por día» se reparte entre los días del período (de un pago al siguiente), nunca entre los que faltan."""
    return periodo(hoy, P)[2]


# ---------------------------------------------------------------- 6u.2 B4 a B7 (reemplazan R3, R4 y R5)
def sumas(gs, a, b):
    """B4 (como R4): un gasto cuenta si L ≤ d ≤ hoy. B5: lo gastado por grupo (los 5 id y 'otros')."""
    s = {k: 0 for k in GRUPOS}
    for x in gs:
        if a <= x['d'] <= b:
            s[x['k']] += int(x['a'])
    return s


def montos(est):
    """Los montos guardados de S.pro.grp ({id: a}) o None si no hay grupos guardados (B0)."""
    p = est.get('pro')
    g = p.get('grp') if isinstance(p, dict) else None
    if not isinstance(g, list):
        return None
    return {x['id']: x['a'] for x in g}


def bg(est, hoy, parts):
    """B0, B1b, B4, B5, B6 y B7 con 6ad.2 (v7.87, «anotar gratis»). Devuelve lo que bgState() de 6ad.2 (ok, on, card, M, X, Sg, O, G) más s y r por grupo.
    ok (B0): el PRO prendido, grupos guardados, Σ a > 0 y Σ a = ess. card (6ad.2, nuevo): inc > 0 y ess > 0, con el PRO prendido o apagado; sin
    salario o sin lo básico no hay tarjeta (B1b). Con ok: M = Σ a. Sin ok: M = ess (un solo grupo del tamaño de lo básico). Siempre X = M − Sg;
    G = máx(0, Sg − M) + O con card, si no 0 (6ad.2 reemplaza B1d y 6u.6 «con ok falso, G = 0»). r_i = a_i − s_i."""
    L, _, _ = periodo(hoy, est['payday'])
    s = sumas(validos(est), L.isoformat(), hoy.isoformat())
    Sg, O = sum(s[k] for k in BG_IDS), s['otros']
    a = montos(est)
    suma_a = sum(a.values()) if a else 0
    p = est.get('pro')
    ok = bool(a) and isinstance(p, dict) and p.get('on') is True and parts['inc'] > 0 and parts['ess'] > 0 and suma_a > 0 and suma_a == parts['ess']
    Mm = suma_a if ok else parts['ess']
    card = parts['inc'] > 0 and parts['ess'] > 0          # 6ad.2: «Hay tarjeta cuando inc > 0 y ess > 0, con el PRO prendido o apagado»
    on = isinstance(p, dict) and p.get('on') is True
    # 6ad.2: «G = máx(0, Sg − M) + O con card, si no 0» (antes: solo con ok, B1d)
    G = (max(0, Sg - Mm) + O) if card else 0
    # 6ad.2 nota E (Wilmer, 1 nov 11:16:56Z «Arreglalo ok»): G1 = G contado solo con los gastos de L a mín(hoy, día 15 de este mes) (si L es después del 15,
    # la ventana está vacía y G1 = 0); G2 = G − G1 (nunca negativo). Del 1 al 15, G1 = G y G2 = 0.
    tope = min(hoy, hoy.replace(day=15))
    s1 = sumas(validos(est), L.isoformat(), tope.isoformat())
    Sg1, O1 = sum(s1[k] for k in BG_IDS), s1['otros']
    G1 = (max(0, Sg1 - Mm) + O1) if card else 0
    return dict(ok=ok, on=on, card=card, M=Mm, X=Mm - Sg, Sg=Sg, O=O, G=G, s=s,
                r={k: (a or {}).get(k, 0) - s[k] for k in BG_IDS}, L=L, G1=G1, G2=G - G1, O1=O1, O2=O - O1)


def queda(parts, G):
    """B7: «Lo que te queda» es free − G."""
    return parts['free'] - G


def por_dia(parts, G, hoy, P, cur='₡'):
    """B7: dayAmount() con free − G: ⌊⌊(free − G) ÷ días⌋ ÷ paso⌋ × paso (paso 100 en ₡, 1 en otra moneda); 0 si free − G ≤ 0 (C5)."""
    q = queda(parts, G)
    st = 100 if cur in ('₡', '', None) else 1
    return 0 if q <= 0 else (q // dias_periodo(hoy, P)) // st * st


def repartir(ess):
    """Unos montos para los 5 grupos que suman ess (fixtures): 35 % Casa, 25 % Comida, 15 % Pasajes, 10 % Familia, el resto Gustitos."""
    ess = int(ess)
    a = {'casa': ess * 35 // 100, 'comida': ess * 25 // 100, 'pasajes': ess * 15 // 100, 'familia': ess * 10 // 100}
    a['gustos'] = ess - sum(a.values())
    return [dict(id=k, n='', a=a[k], c=DE_FABRICA[k]) for k in BG_IDS]


# ---------------------------------------------------------------- R10, R10b (N6–N10)
def quincena(est, hoy, parts, filas):
    """filas: [(vence este mes, peso)] de «Pagos de este mes» (el peso: v7.94 · spec 6ak.1 reemplaza 6y.1: con deudas con saldo, máx(la parte del plan, lo pagado) en las filas sin marca
    y lo pagado en las filas con marca («Sí, era todo» o terminada) y en las quitadas; sin deudas con saldo, lo pagado; lo calcula filas_peso de _v770.py).
    Devuelve None (sin cajitas) o un dict con q1, q2, la de hoy, la frase.
    6ad.2 (DECIDIDO, Wilmer 1 nov 00:17:46Z, «Sí, que sumen siempre igual»): la cajita de hoy resta el mismo G que «Lo que te queda» (qh' = qh − G,
    con G de bg(): el período de B4 y todo lo básico), no Gh desde el 1 o el 16; reemplaza la resta de Gh de B9 (6u.2) y la regla de N7. Así
    q1' + q2' = free − G siempre. 6ad.1 y 6ad.4 (1 A): la quincena es gratis, ya no se pide el PRO prendido. La clave «Gh» del resultado se queda
    como «lo que resta la cajita de hoy» (las pruebas la leen) y vale G."""
    p = est.get('pro') or {}
    q = p.get('q') or {}
    inc, ess, yr, debt, fund = parts['inc'], parts['ess'], parts['yr'], parts['debt'], parts['fund']
    a = q.get('a')
    # 6ad.1: «La quincena es gratis»: sin p.get('on') (antes la pedía); sí «Por quincena» elegido y 0 < a < inc (N6)
    if not (q.get('on') is True and isinstance(a, (int, float)) and 0 < a < inc and inc > 0):
        return None
    if not ess > 0:
        return None      # 6ad.2 (6bb544dd): la quincena solo con tarjeta: salario y lo básico (la misma regla que bgState().card)
    a1 = min(js_round(a), inc); a2 = inc - a1
    e1 = ess // 2; e2 = ess - e1; y1 = yr // 2; y2 = yr - y1
    dA = min(debt, js_round(sum(w for due, w in filas if due <= 15)))
    dB = debt - dA
    q1 = a1 - (e1 + dA + y1); q2 = a2 - (e2 + dB + y2 + fund)
    h = 1 if hoy.day <= 15 else 2
    I = hoy.replace(day=1 if h == 1 else 16)
    # 6ad.2 nota E: cada cajita resta lo suyo, G1 (gastos de L al 15) la primera y G2 (el resto) la segunda; del 1 al 15, G1 = G y G2 = 0 (como siempre).
    # Siguen sumando free − G (decisión de las 00:17:46Z). «Gh» (G total) y «qhp» (la cajita de hoy, q1' o q2') se quedan como nombres para las pruebas.
    b = bg(est, hoy, parts)
    G, G1, G2 = b['G'], b['G1'], b['G2']
    qh = q1 if h == 1 else q2
    q1p, q2p = q1 - G1, q2 - G2
    qhp = q1p if h == 1 else q2p

    def pasa(u, v):
        if u < 0 and v >= -u:
            return -u
        if v < 0 and u >= -v:
            return -v
        return None
    # N9 con q1' y q2' todos los días (nota E); «Esta quincena no alcanza…» (N10) solo del 1 al 15 y como siempre: sin «Pasá», cajita de hoy en
    # positivo antes de restar y en negativo después. Desde el 16 no sale nunca.
    move = pasa(q1p, q2p)
    short = -qhp if (h == 1 and move is None and qh >= 0 and qhp < 0 and q2p >= 0) else None  # spec 6an.6: del 1 al 15 también q2' >= 0
    return dict(a1=a1, a2=a2, e1=e1, e2=e2, y1=y1, y2=y2, dA=dA, dB=dB, s1=e1 + dA + y1, s2=e2 + dB + y2 + fund, q1=q1, q2=q2, h=h, I=I,
                Gh=G, G=G, G1=G1, G2=G2, O1=b['O1'], O2=b['O2'], O=b['O'], qh=qh, qhp=qhp, q1p=q1p, q2p=q2p, move=move, short=short)
