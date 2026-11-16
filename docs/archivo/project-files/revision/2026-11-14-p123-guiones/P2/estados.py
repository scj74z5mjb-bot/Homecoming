# Estados para la sonda P2. Reloj: 14 oct 2026. Todo inventado (nombres de las pruebas del revisor).
import json, sys
def est(debts, pays, budget, method='snowball'):
    return {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30,
            'budget': budget, 'method': method, 'planDone': True, 'debts': debts, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': pays,
            'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
def deuda(i, name, typ, bal, apr, mn, ins=0): return dict(id=i, onb=False, name=name, type=typ, balance=bal, apr=apr, min=mn, due=15, ins=ins)
def pago(i, debt, date, total, interest, extra=False, name=None):
    p = dict(id=i, debt=debt, date=date, total=total, interest=interest, ins=0, extra=extra)
    if name: p['name'] = name
    return p
# Tarjeta Roja (8e.5, H4): arrancó el mes en ₡25,000 al 24 %; «Ya pagué» ₡500, todo interés; «Me cayó plata extra» ₡24,000 → hoy ₡1,000, base F1 ₡1,000, interés anotado ₡500
A = deuda('d0', 'Tarjeta Roja', 'card', 1000, 24, 5000); PA = [pago('p0', 'd0', '2026-10-05', 500, 500), pago('x0', 'd0', '2026-10-08', 24000, 0, extra=True)]
Q = lambda tot: [pago('g0', 'q0', '2026-10-03', tot, 0, name='Quitada 1')]
E = []
# 1. El ejemplo de App como lo reconstruyo: la deuda de ₡1,000 y una segunda deuda con mínimo ₡3,000 (el informe no la nombra; sin ella bud1 daría ₡1,020, no ₡4,020)
B = deuda('d1', 'Banco Azul', 'card', 100000, 24, 3000)
E.append(dict(nombre='app_ejemplo', st=est([A, B], PA + Q(4000), 5000)))
# 1b. Igual, pero Banco Azul ya pagó su mínimo este mes (₡3,000: ₡2,000 de interés y ₡1,000 de capital)
B1 = deuda('d1', 'Banco Azul', 'card', 99000, 24, 3000)
E.append(dict(nombre='app_ejemplo_b_pagada', st=est([A, B1], PA + [pago('p1', 'd1', '2026-10-05', 3000, 2000)] + Q(4000), 5000)))
# 2. Con una cuota pagada justa (Moto Verde: ₡6,000 al 24 %, cuota ₡5,000, pagó ₡5,000 el 5: ₡120 de interés) y una tarjeta chica (Casa Gris)
C = deuda('d2', 'Moto Verde', 'loan', 1120, 24, 5000); D_ = deuda('d3', 'Casa Gris', 'card', 3000, 36, 2000)
E.append(dict(nombre='visible', st=est([A, B, C, D_], PA + [pago('p2', 'd2', '2026-10-05', 5000, 120)] + Q(4000), 14000)))
# 2b. Control: lo mismo sin la plata extra de Tarjeta Roja (interés anotado = el de la base, ₡20): sin P2, las variantes tienen que dar lo mismo
A0 = deuda('d0', 'Tarjeta Roja', 'card', 1000, 24, 5000); PA0 = [pago('p0', 'd0', '2026-10-05', 20, 20)]
E.append(dict(nombre='control_sin_8e5', st=est([A0, B, C, D_], PA0 + [pago('p2', 'd2', '2026-10-05', 5000, 120)] + Q(4000), 14000)))
json.dump(E, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1); print(len(E))
