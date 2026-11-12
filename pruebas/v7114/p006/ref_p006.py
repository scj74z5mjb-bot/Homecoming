"""ref_p006.py · referencia independiente de «¿Ya pagaste?» (spec «6bo, v7.114», P006), escrita desde el texto del spec, sin ver el código.

Modela, en Python puro y con fechas de datetime (no con el JS de la app):
  · 6bo.2  cuándo sale la tarjeta (período, ventana, marca, «Recordame», lo que quedó atrás, lo que la frena);
  · 6bo.3  las filas (por cuáles pagos pregunta, en orden de fecha, con `min(día, días del mes)`);
  · 6bo.5  «Recordame» (+3 días, una vez más, «Todavía no», período nuevo);
  · 6bo.6  punto 5, «Sí» y cerrar sin anotar (vuelve una vez, el día siguiente, solo «Anotar»);
  · 6bo.8 a  el día de pago de la bienvenida (1 a 31 en dígitos, sin espacios);
  · 6bo.7 punto 7  el campo `mes` de un pago que llega de un archivo;
  · 6bo.3 regla 7  la deuda de la bienvenida (`onb`) no tiene fila del mes siguiente;
  · 6bo.6 regla 3  el rango de la fecha en la hoja de una fila del mes siguiente (del día 1 del mes de hoy a hoy);
  · 6bo.7 reglas 2, 3 y 6  `mesDe`, la base del mes (qué pagos cuentan en el mes M) y «Al día» (`racha_al_dia`: por `mesDe`), los tres logros sorpresa (por la fecha).
Los MONTOS no se calculan aquí: los de las filas del mes de hoy los da lo que ya muestra «Pagos de este mes» (6bo.4 regla 1), y los del mes siguiente
los da el ORÁCULO de 6bo.13 punto 6 (anotar cada fila sin pagar con «Ya pagué», mover el reloj al día 1 del mes siguiente y leer «Pagos de este mes»).
Aquí entran como texto (`filas_hoy`, `filas_sig`): el modelo decide cuáles filas salen y en qué orden; el monto es el del oráculo.
Lo que 6bo.13 llama «mutante» se describe en cada prueba; el modelo no se toca.
"""
import datetime
import re

DEUDA_EN_CERO = 1   # 6bo.2 regla 5: «ninguna con ₡1 o más»
ISO = re.compile(r'^\d{4}-\d{2}-\d{2}$')


def dim(y, m):
    return (datetime.date(y + (m == 12), m % 12 + 1, 1) - datetime.timedelta(days=1)).day


def mas_meses(y, m, k):
    t = y * 12 + (m - 1) + k
    return t // 12, t % 12 + 1


def dia_de_pago(y, m, P):
    """El día de pago de un mes: un día que el mes no tiene pasa al último (6bo.2 regla 1)."""
    return datetime.date(y, m, min(P, dim(y, m)))


def periodo(hoy, P):
    """`paydays()`: (último día de pago incluido, siguiente). Del último (incluido) al siguiente."""
    P = max(1, min(31, int(P)))
    last = dia_de_pago(hoy.year, hoy.month, P)
    if last > hoy:
        y, m = mas_meses(hoy.year, hoy.month, -1)
        last = dia_de_pago(y, m, P)
    y, m = mas_meses(last.year, last.month, 1)
    return last, dia_de_pago(y, m, P)


def dia_en(due, y, m):
    """`dueIn(d, M)` = min(d.due, días de ese mes) (6bo.3 regla 1)."""
    return min(int(due), dim(y, m))


def iso(d):
    return d.isoformat()


def marca_valida(s):
    """Una marca que no es AAAA-MM-DD cuenta como «no hay marca» (6bo.2 regla 6). También una fecha que no existe."""
    if not isinstance(s, str) or not ISO.match(s):
        return None
    try:
        return datetime.date.fromisoformat(s)
    except ValueError:
        return None


class Ctx:
    """Todo lo que el modelo necesita de un día.
    hoy: date · P: día de pago · deudas: [{id, name, due, balance, onb?}] (`onb`: la deuda de la bienvenida, 6bo.3 regla 7) · filas_hoy: {id: {'amt': texto, 'done': bool}} (lo que muestra «Pagos de este mes»)
    filas_sig: {id: texto} (el oráculo: lo que «Pagos de este mes» pide el día 1 del mes siguiente; una deuda sin fila no está) · nudge: S.nudge
    pagos: los pagos del estado · onb, wiz, tour (abierto o a medias), demo, aviso1 (el aviso del día 1), te_pagan («¿Te pagan el 30?» en pantalla):
    lo que frena (6bo.2 regla 3 e y f) · anotar_cerrada: ya salió «Anotar» y se cerró sin anotar (6bo.6 punto 5)."""

    def __init__(self, hoy, P, deudas, filas_hoy, filas_sig=None, nudge=None, pagos=(), onb=False, wiz=False, tour=False, demo=False,
                 aviso1=False, te_pagan=False, anotar_cerrada=False):
        self.hoy, self.P, self.deudas, self.filas_hoy, self.filas_sig = hoy, int(P), deudas, filas_hoy, filas_sig or {}
        self.nudge, self.pagos = dict(nudge or {}), list(pagos)
        self.onb, self.wiz, self.tour, self.demo, self.aviso1, self.te_pagan, self.anotar_cerrada = onb, wiz, tour, demo, aviso1, te_pagan, anotar_cerrada


def monto_num(txt):
    m = re.search(r'\d[\d,]*(?:\.\d+)?', txt or '')
    return float(m.group(0).replace(',', '')) if m else 0.0


def ventana(c, forma='normal'):
    """(inicio, siguiente). Inicio = el último día de pago, o la marca si es más tarde (6bo.2 regla 2). En la forma «anotar» la marca ya es el
    siguiente día de pago (el que acaba de contestar) y la ventana es la del período que contestó: del último día de pago al siguiente."""
    last, nxt = periodo(c.hoy, c.P)
    mk = marca_valida(c.nudge.get('yp'))
    ini = last
    if forma == 'normal' and mk is not None and mk < nxt and mk > last:
        ini = mk
    return ini, nxt


def adelantada(c, id, ym):
    """Una fila del mes siguiente ya anotada desde la hoja de «Sí»: un pago normal de esa deuda con `mes` = ese mes (6bo.7 regla 1)."""
    tot = sum(float(p.get('total', 0)) for p in c.pagos if p.get('debt') == id and not p.get('extra') and p.get('mes') == ym)
    return tot > 0 and tot + 0.5 >= monto_num(c.filas_sig.get(id, ''))


def filas(c, forma='normal'):
    """6bo.3: por cada deuda con saldo, el pago que vence dentro de la ventana. Solo el mes de hoy y el siguiente; nada de meses anteriores; una deuda
    puede tener dos filas; una fila pagada no sale. Devuelve [{'id','ym','fecha','amt','hoy'}] en orden de fecha (y, a igual fecha, en el orden de las deudas)."""
    ini, nxt = ventana(c, forma)
    out = []
    for k, d in enumerate(c.deudas):
        if not (d['balance'] >= DEUDA_EN_CERO):
            continue
        for desp in (0, 1):
            y, m = mas_meses(c.hoy.year, c.hoy.month, desp)
            f = dia_de_pago_deuda(d['due'], y, m)
            if not (ini <= f < nxt):
                continue
            ym = f'{y}-{m:02d}'
            if desp == 1 and d.get('onb'):
                continue          # 6bo.3 regla 7 (Revisión A5): la deuda de la bienvenida sin plan armado solo tiene su fila del mes de hoy
            if desp == 0:
                r = c.filas_hoy.get(d['id'])
                if r is None or r['done'] or monto_num(r['amt']) <= 0:
                    continue
                amt = r['amt']
            else:
                if d['id'] not in c.filas_sig or monto_num(c.filas_sig[d['id']]) <= 0 or adelantada(c, d['id'], ym):
                    continue
                amt = c.filas_sig[d['id']]
            out.append({'id': d['id'], 'ym': ym, 'fecha': f, 'amt': amt, 'hoy': desp == 0, 'k': k})
    out.sort(key=lambda x: (x['fecha'], x['k']))
    return out


def dia_de_pago_deuda(due, y, m):
    return datetime.date(y, m, dia_en(due, y, m))


def necesita_sig(c):
    """¿Alguna deuda con saldo tiene su fecha del mes siguiente dentro de la ventana? Solo entonces hace falta el oráculo de los montos."""
    ini, nxt = ventana(c)
    y, m = mas_meses(c.hoy.year, c.hoy.month, 1)
    return any(d['balance'] >= DEUDA_EN_CERO and ini <= dia_de_pago_deuda(d['due'], y, m) < nxt for d in c.deudas)


def atras(c):
    """6bo.2 regla 4: algo quedó atrás = una fila del mes de hoy sin pagar que vence antes del inicio de la ventana."""
    ini, _ = ventana(c)
    for d in c.deudas:
        if not (d['balance'] >= DEUDA_EN_CERO):
            continue
        r = c.filas_hoy.get(d['id'])
        if r is None or r['done']:
            continue
        if dia_de_pago_deuda(d['due'], c.hoy.year, c.hoy.month) < ini:
            return True
    return False


def forma_tarjeta(c):
    """Cuál tarjeta sale hoy en Hoy: None, 'primera' (Sí / Recordame), 'ultima' (Sí / Todavía no) o 'anotar' (solo Anotar). 6bo.2 y 6bo.5 y 6bo.6 punto 5."""
    if c.onb or c.wiz or c.tour or c.demo:               # 3 e
        return None
    if c.aviso1 or c.te_pagan:                           # 3 f
        return None
    if not any(d['balance'] >= DEUDA_EN_CERO for d in c.deudas):   # regla 5
        return None
    last, nxt = periodo(c.hoy, c.P)
    mk = marca_valida(c.nudge.get('yp'))
    # «Anotar»: contestó «Sí» y cerró la hoja sin anotar (6bo.6 punto 5)
    ys = marca_valida(c.nudge.get('ypS'))
    if mk is not None and mk >= nxt:
        if ys is None or c.anotar_cerrada or not (ys < c.hoy < nxt) or ys < last:
            return None
        ids = {d['id'] for d in c.deudas}
        if any(p.get('date', '') >= iso(ys) and not p.get('extra') and p.get('debt') in ids for p in c.pagos):   # «ninguna fila de la ventana se anotó desde ese día»
            return None
        return 'anotar' if filas(c, 'anotar') else None
    # 3 b: esperar a «Recordame»
    r, pp = marca_valida(c.nudge.get('ypR')), marca_valida(c.nudge.get('ypP'))
    segunda = False
    if r is not None and pp == nxt:
        if c.hoy < r:
            return None
        segunda = True
    if atras(c):                                         # 3 d
        return None
    if not filas(c):                                     # 3 c y regla 5 (todas las filas pagadas)
        return None
    return 'ultima' if segunda else 'primera'


def sale(c):
    return forma_tarjeta(c) is not None


# ---------------------------------------------------------------- lo que se guarda al tocar (6bo.2 regla 6, 6bo.5, 6bo.6)
def tras_si(c):
    """«Sí»: la marca (el siguiente día de pago) y ypS = hoy (6bo.6 puntos 1 y 5)."""
    _, nxt = periodo(c.hoy, c.P)
    return {'yp': iso(nxt), 'ypS': iso(c.hoy)}


def tras_recordame(c):
    """«Recordame» la primera vez: ypR = hoy + 3 días, ypP = el siguiente día de pago; la marca NO se guarda (6bo.5 punto 1)."""
    _, nxt = periodo(c.hoy, c.P)
    return {'ypR': iso(c.hoy + datetime.timedelta(days=3)), 'ypP': iso(nxt)}


def tras_todavia_no(c):
    """«Todavía no» (la segunda vez): la quita hasta el próximo período y guarda la marca (6bo.5 punto 3)."""
    _, nxt = periodo(c.hoy, c.P)
    return {'yp': iso(nxt)}


def tras_bienvenida(hoy, P):
    """Al terminar la bienvenida: la marca con el día de pago nuevo (6bo.2 regla 8) y S.diaOk = true (6bo.8 a 4)."""
    _, nxt = periodo(hoy, P)
    return {'yp': iso(nxt)}


def hasta_el(c):
    """«Hasta el {date}»: el día antes del siguiente día de pago (6bo.4 regla 5)."""
    _, nxt = periodo(c.hoy, c.P)
    return nxt - datetime.timedelta(days=1)


# ---------------------------------------------------------------- la hoja de «Sí» (6bo.6 regla 2)
def por_pagar_y_pagaste(filas_hoja):
    """«Por pagar» = la suma de lo que muestran las filas sin pagar; «Pagaste» = la suma de lo anotado a las filas de la ventana. filas_hoja: [(monto_texto, pagada)]."""
    pp = sum(round_half_up(monto_num(a)) for a, done in filas_hoja if not done)
    pg = sum(round_half_up(monto_num(a)) for a, done in filas_hoja if done)
    return pp, pg


def round_half_up(x):
    import math
    return int(math.floor(x + 0.5))


# ---------------------------------------------------------------- la bienvenida (6bo.8 a 2)
DIA_BIENVENIDA = re.compile(r'^[0-9]{1,2}$')


def dia_valido(s):
    """Un número entero de 1 a 31, escrito con dígitos y sin espacios de los lados (`/^[0-9]{1,2}$/`). «07» vale (7). No se lee con num()."""
    if not isinstance(s, str) or not DIA_BIENVENIDA.match(s):
        return None
    v = int(s)
    return v if 1 <= v <= 31 else None


# ---------------------------------------------------------------- lo que llega de un archivo (6bo.7 regla 7)
def mes_de_archivo(fecha_pago, mes):
    """`mes` vale solo si es AAAA-MM y es el mes siguiente al de su fecha. Si no, se borra (None) y el pago cuenta por su fecha."""
    if not isinstance(mes, str) or not re.match(r'^\d{4}-\d{2}$', mes):
        return None
    try:
        y, m = int(fecha_pago[:4]), int(fecha_pago[5:7])
        ym = int(mes[:4]), int(mes[5:7])
    except Exception:
        return None
    if not (1 <= ym[1] <= 12):
        return None
    return mes if ym == mas_meses(y, m, 1) else None


def mes_de(p):
    """`mesDe(p) = p.mes || p.date.slice(0,7)`."""
    return p.get('mes') or p['date'][:7]


# ---------------------------------------------------------------- 6bo.6 regla 3: la fecha en la hoja de una fila del mes siguiente
def rango_fecha_adelanto(hoy):
    """(mínimo, máximo) del campo de fecha de «Ya pagué» en la hoja de una fila del MES SIGUIENTE: del día 1 del mes de hoy a hoy. Así `mes` siempre es el mes
    siguiente al de la fecha y `cleanPays` (6bo.7 regla 7) nunca lo borra al abrir la app (Revisión A2)."""
    return datetime.date(hoy.year, hoy.month, 1), hoy


def fecha_vale_en_adelanto(f, hoy):
    d = marca_valida(f) if isinstance(f, str) and ISO.match(f) else None
    lo, hi = rango_fecha_adelanto(hoy)
    return d is not None and lo <= d <= hi


# ---------------------------------------------------------------- 6bo.7 regla 3: la base del mes M
def cuenta_en_la_base(p, M):
    """¿El capital del pago `p` (un pago normal, no «extra») entra en la base del mes M ('AAAA-MM')? Sí si su `mesDe` es M, o si lleva `mes` y ese mes es
    posterior a M. Un pago SIN `mes` cuenta solo en el mes de su fecha, aunque su fecha sea futura (Revisión A6)."""
    if p.get('extra'):
        return False
    if mes_de(p) == M:
        return True
    return bool(p.get('mes')) and p['mes'] > M


# ---------------------------------------------------------------- 6bo.7 regla 6: «Al día» por `mesDe`
def racha_al_dia(debts, pagos, hoy):
    """`onTimeStreak`: los meses seguidos hacia atrás (el de hoy cuenta si ya está completo, y si no, no corta) en los que cada deuda con saldo tuvo un pago normal
    del mes. El mes de un pago es `mesDe` (6bo.7 regla 6, Revisión A1). debts = [{id, balance}], pagos = [{debt, date, mes?, extra?}]."""
    vivas = [d['id'] for d in debts if d['balance'] > 0]
    if not vivas or not pagos:
        return 0
    def completo(ym):
        return all(any(p['debt'] == i and not p.get('extra') and mes_de(p) == ym for p in pagos) for i in vivas)
    y, m = hoy.year, hoy.month
    n = 0
    ym = f'{y}-{m:02d}'
    if completo(ym):
        n += 1
    for k in range(1, 61):
        yy, mm = mas_meses(y, m, -k)
        if completo(f'{yy}-{mm:02d}'):
            n += 1
        else:
            break
    return n
