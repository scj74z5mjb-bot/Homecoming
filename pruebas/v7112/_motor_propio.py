"""v7112/_motor_propio.py · el motor del plan escrito desde el spec (§3, 6e5 B, 6l S 8 / P2 b), en céntimos enteros, sin leer simulate().
No es una prueba. Lo usan por_que_paso4.py y reparto_dos.py.

Cada mes (spec §3): (1) a cada deuda con saldo se le suma el interés del mes, saldo × tasa ÷ 1200, al céntimo (las mitades suben);
(2) del pago del mes sale primero la póliza de cada deuda con saldo, después su mínimo (sin la póliza; sin pasar de lo que debe ni de lo
que queda), en el orden de la lista; (3) lo que sobra («lo de más») va a la meta y, si queda en cero, a la siguiente, en el orden del
camino con los saldos de ese momento: bola de nieve = de menos saldo a más; avalancha = de más tasa a menos (empate: menos saldo); en los
dos, empate: la de antes en la lista. Lo de más nunca va a una compra a cuotas (6l S 8, P2 b), y si alguna deuda cobra intereses las
compras a cuotas van al final del orden. Termina cuando todo queda en cero. Devuelve los intereses de todo el plan (céntimos), los meses,
el mes en que cae cada una, lo que recibe cada una en el mes 1 (a, céntimos), lo que el banco le cobra en el mes 1 (cc: póliza y mínimo) y,
mes a mes, a qué deudas les llegó lo de más (hits).
"""
from fractions import Fraction


def _c(x):
    return int(round(Fraction(str(x)) * 100))


def _medio_arriba(fr):
    """al entero, las mitades hacia arriba (como Math.round con números positivos)."""
    return int((fr + Fraction(1, 2)) // 1)


def orden(bal, debts, metodo):
    vivas = [i for i, b in enumerate(bal) if b > 0]
    hot = any(Fraction(str(debts[i]['apr'])) > 0 for i in vivas)
    grupo = lambda i: 2 if debts[i].get('onb') is True else (1 if hot and debts[i].get('type') == 'cuotas' else 0)
    if metodo == 'avalanche':
        return sorted(vivas, key=lambda i: (grupo(i), -Fraction(str(debts[i]['apr'])), bal[i], i))
    return sorted(vivas, key=lambda i: (grupo(i), bal[i], i))


def plan(debts, pago, metodo, tope=1200):
    bal = [_c(d['balance']) for d in debts]
    mn = [_c(d['min']) for d in debts]
    ins = [_c(d.get('ins', 0) or 0) for d in debts]
    apr = [Fraction(str(d['apr'])) for d in debts]
    P = _c(pago)
    interes, fin, hits, a1, cc1 = 0, {}, [], None, None
    for mes in range(1, tope + 1):
        for i in range(len(bal)):
            if bal[i] > 0:
                it = _medio_arriba(bal[i] * apr[i] / 1200)
                bal[i] += it; interes += it
        pot = P; a = [0] * len(bal)
        for i in range(len(bal)):
            if bal[i] > 0 and ins[i] > 0:
                f = min(ins[i], pot); pot -= f; a[i] += f
        for i in range(len(bal)):
            if bal[i] > 0:
                p = min(bal[i], max(0, mn[i] - ins[i]), pot); bal[i] -= p; pot -= p; a[i] += p
        cc = list(a); h = []
        for i in [k for k in orden(bal, debts, metodo) if debts[k].get('type') != 'cuotas']:
            if pot <= 0:
                break
            p = min(pot, bal[i]); bal[i] -= p; pot -= p; a[i] += p
            if p > 0:
                h.append(i)
        hits.append(h)
        if mes == 1:
            a1, cc1 = a, cc
        for i, d in enumerate(debts):
            if bal[i] <= 0 and d['id'] not in fin and _c(d['balance']) > 0:
                fin[d['id']] = mes
        if sum(max(b, 0) for b in bal) <= 0:
            return {'ok': True, 'meses': mes, 'interes': interes, 'fin': fin, 'hits': hits, 'a': a1, 'cc': cc1}
    return {'ok': False, 'meses': None, 'interes': interes, 'fin': fin, 'hits': hits, 'a': a1, 'cc': cc1}
