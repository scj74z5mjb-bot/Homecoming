"""modelo6bw.py · la cuenta de 6bw.3 escrita desde el spec (no desde el código), para estados SIN deudas con saldo.
Filas de este mes (N6): pagos sin «extra» cuyo mes (mes o el de la fecha) es este; la fila es la deuda del pago, o la de `to` si es un pago
de la bienvenida (pre) a una deuda que ya no está, o la deuda quitada (fila con el día de su primer pago, como N6 «en el día de su fila»).
Sin deudas con saldo cada fila pesa lo pagado redondeado al colón. debt = 6l R6 a. prev, w, dA y dB = 6bw.3."""
import calendar, datetime as dt, math

D = dt.date.fromisoformat
jr = lambda x: math.floor(x + 0.5)


def payday_in(y, m, P):
    return dt.date(y, m, min(P, calendar.monthrange(y, m)[1]))


def last_payday(hoy, P):
    p = payday_in(hoy.year, hoy.month, P)
    if hoy >= p:
        return p
    y, m = (hoy.year, hoy.month - 1) if hoy.month > 1 else (hoy.year - 1, 12)
    return payday_in(y, m, P)


def cuenta(e, hoy, regla='v116'):
    hoy = D(hoy)
    ym = hoy.strftime('%Y-%m'); dia1 = hoy.replace(day=1)
    L = last_payday(hoy, e['payday'])
    debts = {d['id']: d for d in e['debts']}
    assert not any(d['balance'] > .005 for d in e['debts'])
    pays = e['payments']
    debt = jr(sum(p['total'] for p in pays if not p.get('extra') and D(p['date']) >= L and (D(p['date']) <= hoy or p['date'][:7] == ym)))
    prev = [p for p in pays if not p.get('extra') and D(p['date']) >= L and D(p['date']) < dia1] if regla == 'v116' else []
    enprev = set(id(p) for p in prev)
    dim = calendar.monthrange(hoy.year, hoy.month)[1]
    filas = {}  # clave -> (día, [pagos])
    for p in pays:
        if p.get('extra') or (p.get('mes') or p['date'][:7]) != ym:
            continue
        if p['debt'] in debts:
            k, dia = p['debt'], debts[p['debt']]['due']
        elif p.get('pre') and p.get('to') in debts and debts[p['to']].get('type') != 'cuotas':
            k, dia = p['to'], debts[p['to']]['due']
        else:
            k, dia = 'gone:' + p['debt'], int(p['date'][8:10])
        if k not in filas:
            filas[k] = [dia, []]
        filas[k][1].append(p)
    w = 0.0
    for k, (dia, ps) in filas.items():
        if min(dia, dim) > 15:
            continue
        w += jr(sum(p['total'] for p in ps)) - sum(p['total'] for p in ps if id(p) in enprev)
    pv = sum(p['total'] for p in prev)
    dA = min(debt, jr(w + pv)) if debt > 0 else 0
    dB = debt - dA
    inc, ess, fund = e['salary'], e['essentials'], e['fund']['monthly']
    a1 = min(jr(e['pro']['q']['a']), inc); a2 = inc - a1
    e1 = ess // 2; e2 = ess - e1
    q1 = a1 - (e1 + dA); q2 = a2 - (e2 + dB + fund)
    return dict(L=L.isoformat(), debt=debt, prev=pv, w=w, dA=dA, dB=dB, q1=q1, q2=q2)
