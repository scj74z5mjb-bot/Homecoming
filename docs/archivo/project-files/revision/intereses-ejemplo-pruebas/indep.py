#!/usr/bin/env python3
"""Revisión independiente de los intereses de sample() contra la regla U2 del spec (regla 1, 2 y 3).
Escrito desde el spec, sin leer check.py ni prueba_ejemplo.py. Aritmética exacta (Fraction): sin flotantes.
Tres métodos que no comparten código:
  A) punto fijo por fuerza bruta: todos los enteros i en [0, total] con i = redondeo(tasa/1200 × saldo de ese mes),
     del pago más nuevo al más viejo (el saldo de ese mes incluye el capital del propio pago, que depende de i).
  B) hacia adelante: buscar el saldo de inicio B0 (entero) tal que, anotando los pagos en orden de fecha con lo que
     pondría «Ya pagué» (campo = min(disponible, pendiente)), el saldo final sea el de hoy. Listar todos los B0 que sirven.
  C) sobre lo guardado (lo que hace la app con el estado que queda): el interés del mes de cada pago con el saldo
     de hoy + capital de los pagos regulares desde el día 1 de ese mes, y compararlo con lo guardado.
"""
from fractions import Fraction as F
import math, sys, json

DEBTS = {  # sample() de beta-prueba (6156226), app/index.html:1540-1543
  'd1': dict(name='Tarjeta BAC', bal=620000, apr=F(36), ins=0),
  'd2': dict(name='Préstamo Popular', bal=6400000, apr=F(18), ins=0),
  'd3': dict(name='Carro', bal=9200000, apr=F(23, 2), ins=18000),
}
HOY = [  # sample().payments de beta-prueba
  dict(id='p1', debt='d2', date='2026-08-15', total=165000, interest=96000, ins=0),
  dict(id='p2', debt='d3', date='2026-08-20', total=215000, interest=88000, ins=18000),
  dict(id='p3', debt='d1', date='2026-08-05', total=140000, interest=19000, ins=0),
  dict(id='p4', debt='d2', date='2026-09-15', total=165000, interest=95000, ins=0),
  dict(id='p6', debt='d1', date='2026-09-05', total=140000, interest=17000, ins=0),
]
PROP = {'p1': 98024, 'p2': 89200, 'p3': 25569, 'p4': 97020, 'p6': 22136}

def rnd(x):  # Math.round de JS para colones: floor(x + 1/2), exacto
    return math.floor(x + F(1, 2))

def principal(p, i=None):
    i = p['interest'] if i is None else i
    return max(0, p['total'] - i - p['ins'])

def metodo_A(debt_id):
    d = DEBTS[debt_id]; r = d['apr'] / 1200
    ps = sorted([p for p in HOY if p['debt'] == debt_id], key=lambda p: p['date'], reverse=True)
    sol, cap_despues = {}, 0  # capital de los pagos posteriores (ya resueltos)
    for p in ps:
        ym = p['date'][:7]
        # pagos de meses posteriores o del mismo mes ya resueltos suman a la base; aquí cada pago está en un mes distinto
        cands = [i for i in range(0, p['total'] + 1)
                 if i == rnd(r * (d['bal'] + cap_despues + principal(p, i)))]
        sol[p['id']] = cands
        if len(cands) != 1:
            return sol, False
        cap_despues += principal(p, cands[0])
    return sol, True

def ya_pague_adelante(debt_id, B0):
    d = DEBTS[debt_id]; r = d['apr'] / 1200
    ps = sorted([p for p in HOY if p['debt'] == debt_id], key=lambda p: (p['date'], p['id']))
    bal, anot, campos = F(B0), [], {}
    for p in ps:
        ym = p['date'][:7]
        base = bal + sum(principal(q, q['i']) for q in anot if q['date'] >= ym + '-01')
        est = rnd(base * r)
        pend = max(0, est - sum(q['i'] for q in anot if q['date'].startswith(ym)))
        avail = p['total'] - p['ins']
        campo = 0 if (avail <= 0 or est <= 0) else min(avail, pend)
        q = dict(p, i=campo); anot.append(q); campos[p['id']] = campo
        k = min(principal(p, campo), bal)
        bal -= k
    return bal, campos

def metodo_B(debt_id):
    d = DEBTS[debt_id]
    cap_tot = sum(p['total'] for p in HOY if p['debt'] == debt_id)
    oks = []
    # el saldo de inicio está entre el de hoy y el de hoy + todos los totales
    lo, hi = d['bal'], d['bal'] + cap_tot
    # final(B0) es no decreciente: búsqueda de los B0 que dan exacto el saldo de hoy
    for B0 in range(lo, hi + 1):
        fin, campos = ya_pague_adelante(debt_id, B0)
        if fin == d['bal']:
            oks.append((B0, campos))
    return oks

def metodo_C(intereses):
    out = {}
    for p in HOY:
        d = DEBTS[p['debt']]; ym = p['date'][:7]
        base = d['bal'] + sum(principal(q, intereses[q['id']]) for q in HOY
                              if q['debt'] == p['debt'] and q['date'] >= ym + '-01')
        x = F(base) * d['apr'] / 1200
        out[p['id']] = dict(base=base, x=float(x), est=rnd(x), guardado=intereses[p['id']],
                            dist_a_media=float(abs((x - math.floor(x)) - F(1, 2))))
    return out

if __name__ == '__main__':
    res = {}
    for k in DEBTS:
        a, unico = metodo_A(k)
        b = metodo_B(k)
        res[k] = dict(A=a, A_unico=unico, B_n=len(b), B=[(b0, c) for b0, c in b[:3]] + ([('...', len(b))] if len(b) > 3 else []))
    print(json.dumps(res, ensure_ascii=False, indent=1, default=str))
    hoy = {p['id']: p['interest'] for p in HOY}
    print('C con lo de hoy:', json.dumps(metodo_C(hoy), ensure_ascii=False))
    print('C con la propuesta:', json.dumps(metodo_C(PROP), ensure_ascii=False))
    # veredicto
    malos = []
    for k in DEBTS:
        a, unico = metodo_A(k)
        for pid, c in a.items():
            if not unico or c != [PROP[pid]]: malos.append(('A', pid, c))
        bs = metodo_B(k)
        camp = {tuple(sorted(c.items())) for _, c in bs}
        for c in camp:
            for pid, v in c:
                if v != PROP[pid]: malos.append(('B', pid, v))
        if not bs: malos.append(('B', k, 'ningún B0 cierra'))
    for pid, v in metodo_C(PROP).items():
        if v['est'] != v['guardado']: malos.append(('C', pid, v))
    print('VEREDICTO:', 'OK' if not malos else 'FALLA', malos)
    sys.exit(1 if malos else 0)
