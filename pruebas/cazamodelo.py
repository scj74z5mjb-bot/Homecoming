# cazamodelo.py · modelo propio de «Faltan de anotar» y del paso 5 de Armá tu plan, escrito desde el spec (6l K, N, O, P, Q y
# «Arreglos de la revisión de v7.55»), no desde el código de la app. El motor de pagos (sim, due_min, split, rank) se toma de
# pruebas/mathcheck.py, que es la reimplementación independiente del motor (spec §3, 6e5) y no del código de la app.
# Lo escribió el agente que cazó regresiones en los arreglos de v7.55 (revq/trabajo-caza/modelo.py), no el que construyó; lo usa cazatest.py.
# Cambios al traerlo a pruebas/ (cierre de la revisión de v7.55): la ruta de mathcheck.py; R10 (Deshacer) en cazatest.py.
#
# Reglas que modela (con la frase del spec que las manda):
#  R1 (N, K-1 a) «Todas mis deudas» se queda con la diferencia como «Faltan de anotar» y se va sola cuando lo anotado la alcanza o la pasa.
#     El total no baja mientras anotás.
#  R2 (Q 23) lo que falta = o0 − lo pagado a ella − Σ saldos al anotar (b0).
#  R3 (Q arreglos) lo pagado nunca vuelve como deuda: corregir un saldo corre b0 por la diferencia (saldo nuevo − saldo anterior);
#     quitar una deuda a la que le pagaste hace crecer «Faltan de anotar» solo con lo que todavía debía → lo pagado a deudas quitadas cuenta como anotado.
#  R4 (N, K-2 a, «Cambia en la v7.114») su pago al mes baja en la proporción de lo que falta ANOTAR: m0 × (L − anotado − pagado a quitadas) / L, con
#     L = o0 − p0 (antes de la v7.114: m0 × falta / (o0 − lo pagado a ella)). Colones enteros; dólares en céntimos. Nunca más que el saldo con que empezó
#     el mes: lo que falta + los pagos normales a ella de este mes; la plata extra no entra en ese tope (detalle 1 de la Revisión del 12 nov, f8).
#  R5 (N 1 b) quitar una deuda propia: vuelve a crecer mientras exista; si ya se fue, no vuelve.
#  R6 (Q 23 + reglas de Q) si ya se fue sola y al corregir el saldo de una deuda tuya en su hoja vuelve a faltar plata, vuelve con lo que falta,
#     su pago en proporción y el aviso «Volvió «Faltan de anotar»: {amt}.». Dentro de Armá tu plan no vuelve. Quitada a mano: nunca vuelve.
#  R7 (K, revisiones) una deuda en 0 no cuenta como anotada hasta que tenga saldo.
#  R8 (Q arreglos) Armá tu plan: los pasos 2, 4 y 5 cuentan con ella; el paso 5 la muestra como fila con su pago; lo que se guarda es lo que dice
#     el paso 5 (total, pago de cada deuda, fecha). «Usar {need}» la cuenta: un plan aprobado siempre termina.
#  R9 (Q arreglos) «Revisar mi plan»: el paso 2 trae lo de más guardado; pasar sin tocar nada no cambia el plan.
#  R11 (6bh.3 K064, 6bh.3 b) las filas del mes: ninguna parte bajo lo que cobra el banco (c) hacia arriba; la que termina este mes, no bajo lo que falta
#     para terminarla hacia arriba; el colón sale de la que recibe más lo de más y no termina (split de mathcheck.py con c y clears); si nadie puede, el
#     total sube. Pago a medias: Faltan = máx(0, parte − pagado al colón, c − pagado hacia arriba, lo que falta para terminar hacia arriba). (7 nov)
#  R10 (6e5: el saldo vuelve exacto; cierre de la revisión de v7.55) «Deshacer» el pago que dejó «Faltan de anotar» en cero la trae de vuelta con lo que
#     falta, como si ese pago no hubiera pasado (si lo anotado ya la alcanza, se va otra vez). Quitada a mano: no vuelve.
import math, datetime, importlib.util, os

_mc_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mathcheck.py'), encoding='utf-8').read()
_mc_src = _mc_src.split('random.seed(7)')[0]   # solo las funciones del motor (sin los casos ni main)
_mc = {'__file__': os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mathcheck.py')}
exec(compile(_mc_src, 'mathcheck.py', 'exec'), _mc)
cents, rank, due_min, sim, split = _mc['cents'], _mc['rank'], _mc['due_min'], _mc['sim'], _mc['split']

# spec 8e.5 (H4) · en el reparto del mes 1 desde la base, el interés de cada deuda es el mayor entre el de su saldo de partida (en céntimos) y el ya
# anotado en sus pagos normales del mes (d['int1']); una deuda que arranca en ₡0 no lleva. Vale también para lo que se cobra (el mínimo, o lo que debe
# si es menos: due_min), y por eso para el piso de 8d.1, que aquí sale de due_min cuando el pago no alcanza. Es el motor de mathcheck.py con solo eso
# cambiado en el mes 1; sin 'int1' da lo mismo que sim y due_min. Lo usa mes_pagos.
_SIM_IT = "it=cents(max(d['balance'],0)*d['apr']/1200);"
_DUE_IT = "d['ins']+cents(d['balance']+cents(max(d['balance'],0)*d['apr']/1200))"
assert _mc_src.count(_SIM_IT) == 1 and _mc_src.count(_DUE_IT) == 1, 'mathcheck.py cambió: revisar la regla 8e.5 de cazamodelo.py'
_mc5 = {'__file__': _mc['__file__']}
exec(compile(_mc_src.replace(_SIM_IT, _SIM_IT + " it=max(it,d.get('int1',0)) if month==1 and d['balance']>.005 else it;")
                    .replace(_DUE_IT, "d['ins']+cents(d['balance']+max(cents(max(d['balance'],0)*d['apr']/1200),d.get('int1',0)))"),
             'mathcheck.py (8e.5)', 'exec'), _mc5)
sim_8e5, due_min_8e5 = _mc5['sim'], _mc5['due_min']

# spec 8e.9 (H8), agregado desde el spec por quien no construyó el arreglo · el ORDEN del reparto del mes 1 (la deuda del mes y a cuál pasa lo de más) sale
# de los saldos con que empezó el mes: base F1 + capital de la plata extra de este mes (d['ord0']; lo pagado de más de F5 A ya está en la base F1).
# «Para ordenar, a la deuda con plata extra este mes se le hace el mismo mes 1 del motor (interés y mínimo) desde su saldo con esa plata sumada; las
# demás se ordenan como siempre.» Los montos no cambian. SUPUESTO (como en fechaquieta_ref): ese mes 1 lleva la regla de 8e.5 (int1). Sin 'ord0', igual que sim_8e5.
_ORD = "order=rank_x(ds,method); hit=[]"
assert _mc_src.count(_ORD) == 1, 'mathcheck.py cambió: revisar la regla 8e.9 de cazamodelo.py'
def _ord8(d):
    sv = d.get('ord0')
    if sv is None or abs(sv - d['b1']) <= .005:
        return d['balance']                       # sin plata extra: como siempre (saldo después de interés y mínimo)
    dm = cents(sv + max(cents(max(sv, 0) * d['apr'] / 1200), d.get('int1', 0)))
    return cents(dm - min(dm, max(0, d['min'] - d['ins'])))
_mc8 = {'__file__': _mc['__file__'], '_ord8': _ord8}
exec(compile(_mc_src.replace(_SIM_IT, _SIM_IT + " it=max(it,d.get('int1',0)) if month==1 and d['balance']>.005 else it;")
                    .replace(_DUE_IT, "d['ins']+cents(d['balance']+max(cents(max(d['balance'],0)*d['apr']/1200),d.get('int1',0)))")
                    .replace(_ORD, "order=rank_x([dict(d,balance=_ord8(d)) for d in ds] if month==1 else ds,method); order=[i for i in order if ds[i]['balance']>.005]; hit=[]"),
             'mathcheck.py (8e.5 y 8e.9)', 'exec'), _mc8)
sim_8e9 = _mc8['sim']

MESES = 'enero,febrero,marzo,abril,mayo,junio,julio,agosto,setiembre,octubre,noviembre,diciembre'.split(',')
CORTOS = dict(zip(MESES, 'ene.,feb.,mar.,abr.,may.,jun.,jul.,ago.,set.,oct.,nov.,dic.'.split(',')))   # v7.60.2 (p21 B) · fecha corta de la caja «Terminás»


def principal(p):
    return max(0, p['total'] - p['interest'] - p['ins'])


class Modelo:
    def __init__(self, o0, m0, cur='₡'):
        self.cur = cur
        self.o0 = o0          # lo que dijiste en la bienvenida
        self.m0 = m0          # el pago al mes de la bienvenida
        self.onb_id = None    # id de la de la bienvenida (se lee de la app al terminar la bienvenida)
        self.onb = None       # dict(balance, min, name) mientras exista; None si se fue
        self.gone_auto = False   # se fue sola con plata que le faltaba (puede volver por R6)
        self.no = False       # la quitaste a mano (R6: nunca vuelve)
        self.own = []         # deudas tuyas: dict(id, name, type, balance, apr, min, due, ins, b0)
        self.pays = []        # dict(id, debt, total, interest, ins, extra, date)
        self.p0 = None        # K-2 a (v7.114): lo que le habías pagado cuando se anotó la primera deuda tuya; None mientras no haya ninguna anotada

    # --- R2–R5, R7 ---
    def falta(self, own=None, pays=None):
        """(rem, left) con las deudas propias own (por defecto, las de ahora)."""
        own = self.own if own is None else own
        pays = self.pays if pays is None else pays
        ids = {d['id'] for d in own}
        got = sum(max(0, d['b0']) for d in own if d.get('b0') is not None)
        paid = sum(principal(p) for p in pays if p['debt'] == self.onb_id)
        gone = sum(principal(p) for p in pays if p['debt'] != self.onb_id and p['debt'] not in ids)
        left = self.o0 - paid
        # spec 6l K-2 a, «Cambia en la v7.114» (Wil, 11 nov): la proporción es la de lo que falta ANOTAR, no la del saldo que le queda.
        # L = o0 − p0, con p0 = lo que le habías pagado cuando se anotó la primera deuda tuya (se guarda junto con o0 y m0); arriba va
        # L − anotado − pagado a quitadas. Lo que le pagaste después no entra: no le baja el pago, con el plan armado o sin armar.
        # Si todavía no hay p0 (ninguna deuda tuya anotada hasta ahora), es lo pagado hasta este momento: recalc() lo deja guardado;
        # en un borrador de Armá tu plan (faltan_para) no se guarda.
        # Detalles de la Revisión f8 (12 nov): (3) si lo pagado a ella baja de p0 (Deshacer un pago de antes), p0 baja con él;
        # (1) spec 6l K-2 a, «Cambia en la v7.114», detalle 1: «el tope min(saldo, …) usa el saldo con que empezó el mes (saldo + los pagos normales a ella
        # de este mes, adelanto incluido; la plata extra no, porque ya bajó lo que debe)». Por eso este_mes deja fuera los pagos con extra («Me cayó plata
        # extra»). Antes los sumaba todos: con ₡3,000 de saldo, pago de ₡3,529 y ₡1,000 de plata extra este mes daba ₡3,529; el spec da ₡3,000.
        # El modelo no lleva adelantos (pagos anotados para un mes que viene): cazatest.py no los hace.
        L = self.o0 - (min(self.p0, paid) if self.p0 is not None else paid)
        mes = datetime.date.today().isoformat()[:7]
        este_mes = sum(principal(p) for p in pays if p['debt'] == self.onb_id and not p.get('extra') and str(p.get('date', ''))[:7] == mes)
        self._k2a = (max(0, L - got - gone), L, este_mes)
        return cents(left - got - gone), left

    def pago(self, rem, left):
        """pago = min(saldo, redondeo(m0 × (L − anotado − pagado a quitadas) ÷ L)); antes de la v7.114 era m0 × saldo ÷ (o0 − todo lo que le pagaste).
        El saldo de ese tope es el saldo con que empezó el mes: rem + los pagos normales de este mes, sin la plata extra (detalle 1).
        Usa lo que dejó la última llamada a falta() (siempre van en pareja)."""
        arriba, L, este_mes = self._k2a
        x = self.m0 * arriba / L if L > 0 else 0
        x = round_half_up(x) if self.cur == '₡' else cents(x)
        return min(x, cents(rem + este_mes))

    def anotar_b0(self, own=None):
        for d in (self.own if own is None else own):   # R7: cuenta con su saldo cuando tiene saldo
            if (d.get('b0') is None or d['b0'] <= 0) and d['balance'] > .005:
                d['b0'] = d['balance']

    def recalc(self):
        if self.onb is None:
            return
        self.anotar_b0()
        if self.p0 is not None: self.p0 = min(self.p0, cents(sum(principal(p) for p in self.pays if p['debt'] == self.onb_id)))   # detalle 3: queda bajado
        if self.p0 is None and sum(max(0, d['b0']) for d in self.own if d.get('b0') is not None) > .005:   # se anotó la primera deuda tuya: p0 queda fijo
            self.p0 = cents(sum(principal(p) for p in self.pays if p['debt'] == self.onb_id))
        rem, left = self.falta()
        if rem <= .005 or left <= .005:
            self.onb = None
            self.gone_auto = left > .005
            return
        self.onb['balance'] = rem
        self.onb['min'] = self.pago(rem, left)

    def faltan_para(self, own, pays=None):
        """«Faltan de anotar» como quedaría con estas deudas propias (borrador de Armá tu plan): dict(balance, min) o None."""
        if self.onb is None:
            return None
        own = [dict(d) for d in own]
        self.anotar_b0(own)
        rem, left = self.falta(own, pays)
        if rem <= .005 or left <= .005:
            return None
        return {'balance': rem, 'min': self.pago(rem, left)}

    # --- R6 ---
    def volver(self):
        if self.onb is not None or self.no or not self.gone_auto:
            return 0
        rem, left = self.falta()
        if rem < (5000 if self.cur == '₡' else 10) - .005 or left <= .005:   # spec 6l Q decidido (2): solo si falta ₡5,000 o más ($10)
            return 0
        self.onb = {'balance': rem, 'min': self.pago(rem, left), 'first': True}
        self.gone_auto = False
        return rem

    def total(self):
        return cents((self.onb['balance'] if self.onb else 0) + sum(d['balance'] for d in self.own))


def round_half_up(x):
    return math.floor(x + 0.5)


# --- el plan con «Faltan de anotar» (R8) ---
def eng(d):
    return {'id': d['id'], 'name': d.get('name', ''), 'type': d.get('type'), 'balance': d['balance'], 'apr': d['apr'], 'min': d['min'],
            'due': d['due'], 'ins': d.get('ins', 0) or 0, 'onb': d.get('onb') is True}   # spec 6l Q (1): «Faltan de anotar» (onb) va de última en rank


def plan_ok(W, budget, method):
    live = [d for d in W if d['balance'] > .005]
    if not live:
        return True
    if len(live) > 1:
        return sim(W, budget, 'snowball')[0] and sim(W, budget, 'avalanche')[0]
    return sim(W, budget, method)[0]


def need(W, mins, method, cur):
    """Lo de más mínimo, a mil (₡) o a diez (otra moneda), con el que el plan termina (Q 12.1: el mismo criterio del paso 4)."""
    if plan_ok(W, mins, method):
        return 0
    u = 1000 if cur == '₡' else 10
    lo, hi = 0, 1
    while not plan_ok(W, mins + hi * u, method):
        lo, hi = hi, hi * 2
        if hi > 1 << 40:
            return None
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if plan_ok(W, mins + mid * u, method):
            hi = mid
        else:
            lo = mid
    return hi * u


def _arriba(x):
    """Hacia arriba al colón (o al dólar), con la tolerancia de un monto que ya viene en céntimos."""
    return math.ceil(x - 1e-6)


def cobro_8e5(start):
    """spec 6bh.3 (K064) · c de cada deuda: «la parte que el banco cobra este mes a esa deuda (lo que el motor le paga antes de lo de más: la póliza y
       el mínimo, sin pasar de lo que se debe; con el interés ya anotado, 8e.5)». Lo que se debe = saldo de inicio de mes + el interés del mes (el mayor
       entre el de su saldo y el ya anotado, 8e.5). Sin tope del pago del mes: con el pago que cubre los mínimos es lo mismo, y en modo corto («cada fila
       pide su mínimo hacia arriba … Faltan usa c (lo que cobra el banco al céntimo)») es lo que cobra el banco. Escrito desde el texto, no desde la app."""
    out = []
    for d in start:
        if d['balance'] <= .005:
            out.append(0); continue
        it = max(cents(d['balance'] * d['apr'] / 1200), d.get('int1', 0))
        owed = cents(d['balance'] + it)
        ins = d.get('ins', 0) or 0
        out.append(cents(ins + min(owed, max(0, d['min'] - ins))))
    return out


def mes_pagos(W, budget, method, pays, ym):
    """Lo de este mes, deuda por deuda. v7.59 (6l S, pago a medias P6 a): el plan del mes se calcula una vez con los saldos de INICIO del mes (lo de hoy + el
       capital de lo pagado este mes) y a cada deuda le toca su parte; lo que falta = su parte - la suma del total de sus pagos regulares del mes, sin bajar de 0.
       Con su parte cubierta (o de más) la fila sale pagada con lo pagado; si no, queda pendiente por lo que falta ('part' = lo ya pagado). Lo pagado este mes a
       deudas que ya no están sale con su monto y baja el pago del mes. Suma de amount + part = pago del mes (si nadie pagó de más)."""
    reg = [[p for p in pays if p['debt'] == d['id'] and not p.get('extra') and p['date'].startswith(ym)] for d in W]
    paidR = [round_half_up(sum(p['total'] for p in r)) for r in reg]
    ids = {d['id'] for d in W}
    gone = {}
    for p in pays:
        if not p.get('extra') and p['date'].startswith(ym) and p['debt'] not in ids:
            gone.setdefault(p['debt'], []).append(p)
    gone_rows = [{'id': k, 'amount': round_half_up(sum(p['total'] for p in L)), 'paid': True, 'part': 0, 'due': int(L[0]['date'][8:10])} for k, L in gone.items()]
    start = [dict(d, balance=cents(d['balance'] + sum(max(0, p['total'] - p['interest'] - p['ins']) for p in r)),
                  int1=sum(p['interest'] for p in r)) for d, r in zip(W, reg)]   # spec 8e.5: el interés ya anotado este mes (ver sim_8e5 arriba)
    for d in start:   # spec 8e.9 (H8): el saldo con que empezó el mes, para ordenar el mes 1 = base F1 + capital de la plata extra de este mes
        d['b1'] = d['balance']
        d['ord0'] = cents(d['balance'] + sum(principal(p) for p in pays if p['debt'] == d['id'] and p.get('extra') and p['date'].startswith(ym)))
    B = max(0, round_half_up(budget) - sum(r['amount'] for r in gone_rows))
    R = sim_8e9(start, B, method)
    c = cobro_8e5(start)
    tm = [False] * len(start) if R[4] else [d['balance'] > .005 and R[3].get(d['id']) == 1 for d in start]   # spec 6bh.3: las que el plan deja en cero este mes
    amt = [due_min_8e5(d) for d in start] if R[4] else split(R[5], c, tm)   # spec 6bh.3 (K064): ninguna parte bajo c hacia arriba; la que termina, no bajo lo que falta
    rows = []
    for i, (d, r, pr, plan) in enumerate(zip(W, reg, paidR, amt)):
        T = sum(p['total'] for p in r)
        # spec 6bh.3, «Pago a medias» (texto final) y «Modo corto»: Faltan = máx(0, parte − lo pagado al colón, c − lo pagado hacia arriba,
        # y si la deuda termina este mes: lo que falta para terminarla hacia arriba)
        pend = max(0, plan - pr, _arriba(c[i] - T), _arriba(R[5][i] - T) if tm[i] else 0)
        if r and pend <= 0:
            rows.append({'id': d['id'], 'amount': pr, 'paid': True, 'part': 0, 'due': d['due']})
        else:
            rows.append({'id': d['id'], 'amount': pend, 'paid': False, 'part': pr, 'due': d['due']})
    rows += gone_rows
    rows = [x for x in rows if x['amount'] > 0 or x['paid']]
    rows.sort(key=lambda x: x['due'])
    return rows


def fin_plan(W, budget, method, pays, ym, hoy):
    """«Terminás todo en N meses (mes de año)». v7.61 (spec «Reglas exactas de la fecha quieta», F1, F2 y F5 propuesta A): sale del modelo aparte
       fechaquieta_ref.py (escrito por otro agente solo desde el spec): el plan desde la base del mes; el mes 1 es este mes. Antes (v7.59–v7.60.2) corría un mes
       la fecha con las deudas de pago completo. Aquí no hay pagos de antes del plan (pre, 6l S D1): el arnés los borra, así que la excepción de F2 no entra."""
    R = sim(W, budget, method)
    if not R[0]:
        return None
    import sys as _s; _s.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fechaquieta_ref as FQ
    ds = [dict(FQ.deuda(d['id'], d['balance'], d['apr'], d['min'], d.get('ins', 0), cuota=d.get('type') == 'cuotas'), faltan=d.get('onb') is True) for d in W]
    ps = [FQ.pago_normal(p['debt'], p['date'], p['total'], p.get('interest', 0), p.get('ins', 0), bool(p.get('extra'))) for p in pays]
    r = FQ.terminas(ds, ps, hoy.isoformat()[:10], budget, method, h8=True)   # spec 8e.9 (H8): el mes 1 del plan de «Terminás» se ordena con los saldos con que empezó el mes
    if not r['ok'] or not r['N']:
        return None
    y, mo = map(int, r['fin'].split('-')); m = FQ.n_calendario(r)   # v7.113 · spec 6bl.3: N de calendario (meses del plan − 1); «este mes» y «en 1 mes» con 0 y 1 (opción A)
    return f"{'este mes' if m == 0 else 'en 1 mes' if m == 1 else 'en %d meses' % m} ({MESES[mo - 1]} de {y})"
