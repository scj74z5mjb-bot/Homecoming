#!/usr/bin/env python3
"""Revisión independiente de los pagos de ejemplo (sample()) contra la fórmula de «Ya pagué».

Fórmula (spec U2 regla 1 y 2; index.html payInt/estInterest, v7.66 y proto/v770):
  saldo al inicio del mes = saldo de hoy + capital de los pagos regulares de esa deuda con fecha >= día 1 de ese mes
  interés del mes = saldo × tasa ÷ 1200, redondeado al colón (Math.round de JS: medio hacia arriba)
  capital = total − interés − póliza
Horas (index.html hourly/payHours): por hora = salario ÷ horas; todos los pagos de todas las deudas en orden de fecha,
  capital acumulado c; horas del pago = floor(c/por_hora) − floor(c_anterior/por_hora).

Uso:
  python3 check.py                 -> revisa lo de hoy y la propuesta; sale con error si la propuesta no cuadra
  python3 check.py demos.json      -> además revisa los conjuntos de Ajustes exportados de la app (demoData)
  CHECK_MUTAR=1 python3 check.py   -> cambia un interés de la propuesta en ₡1 y tiene que fallar
"""
import json, math, os, sys
from fractions import Fraction as F

def js_round(x):  # Math.round: x.5 hacia +inf
    return math.floor(x + F(1, 2))

def est(base, apr):  # estInterest en colones
    return js_round(F(base) * F(str(apr)) / 1200)

SALARY, HOURS = 1450000, 173
DEBTS = {  # saldo de hoy (sample), tasa, póliza
    'd1': dict(name='Tarjeta BAC', bal=620000, apr=36, ins=0),
    'd2': dict(name='Préstamo del banco', bal=6400000, apr=18, ins=0),
    'd3': dict(name='Carro', bal=9200000, apr=11.5, ins=18000),
}
HOY = [  # sample() tal como está en v7.66 (beta-prueba d678a4e) y proto/v770
    dict(id='p1', debt='d2', date='2026-08-15', total=165000, interest=96000, ins=0),
    dict(id='p2', debt='d3', date='2026-08-20', total=215000, interest=88000, ins=18000),
    dict(id='p3', debt='d1', date='2026-08-05', total=140000, interest=19000, ins=0),
    dict(id='p4', debt='d2', date='2026-09-15', total=165000, interest=95000, ins=0),
    dict(id='p6', debt='d1', date='2026-09-05', total=140000, interest=17000, ins=0),
]
PROPUESTA = [  # mismos ids, fechas, totales y pólizas; solo cambia interest
    dict(id='p1', debt='d2', date='2026-08-15', total=165000, interest=98024, ins=0),
    dict(id='p2', debt='d3', date='2026-08-20', total=215000, interest=89200, ins=18000),
    dict(id='p3', debt='d1', date='2026-08-05', total=140000, interest=25569, ins=0),
    dict(id='p4', debt='d2', date='2026-09-15', total=165000, interest=97020, ins=0),
    dict(id='p6', debt='d1', date='2026-09-05', total=140000, interest=22136, ins=0),
]

def principal(p):
    return max(0, p['total'] - p['interest'] - p['ins'])

def formula_sobre_lo_guardado(pays, debts):
    """Lo que daría payInt con los capitales tal como están guardados (sin resolver nada)."""
    out = {}
    for p in pays:
        d = debts[p['debt']]
        ym = p['date'][:7]
        base = d['bal'] + sum(principal(q) for q in pays if q['debt'] == p['debt'] and not q.get('extra') and q['date'] >= ym + '-01')
        out[p['id']] = (base, est(base, d['apr']))
    return out

def resolver_hacia_atras(pays, debts):
    """Interés que cuadra: del pago más nuevo al más viejo; cada uno con su propio capital dentro de la base.
    Se buscan TODOS los enteros i con i == est(base_sin_este + total - ins - i); tiene que haber uno solo."""
    res = {}
    for dk, d in debts.items():
        mine = sorted([p for p in pays if p['debt'] == dk], key=lambda p: p['date'], reverse=True)
        after = 0  # capital de los pagos más nuevos (ya resueltos)
        for p in mine:
            b0 = d['bal'] + after
            r = F(str(d['apr'])) / 1200
            guess = (b0 + p['total'] - p['ins']) * r / (1 + r)
            sols = [i for i in range(int(guess) - 50, int(guess) + 50) if i == est(b0 + p['total'] - p['ins'] - i, d['apr'])]
            assert len(sols) == 1, (p['id'], sols)
            i = sols[0]
            res[p['id']] = dict(interest=i, principal=p['total'] - p['ins'] - i, base=b0 + p['total'] - p['ins'] - i)
            after += p['total'] - p['ins'] - i
    return res

def reproducir_hacia_adelante(pays, debts):
    """Arranca con saldo de hoy + todo el capital guardado y anota cada pago como lo haría «Ya pagué» con el campo sin tocar
    (field = min(disponible, pendiente)). Devuelve los intereses que pondría la app y los saldos finales."""
    pays = sorted(pays, key=lambda p: p['date'])
    bal = {k: d['bal'] + sum(principal(p) for p in pays if p['debt'] == k) for k, d in debts.items()}
    anotados, got = [], {}
    for p in pays:
        d = debts[p['debt']]; ym = p['date'][:7]
        regs = [q for q in anotados if q['debt'] == p['debt']]
        base = bal[p['debt']] + sum(principal(q) for q in regs if q['date'] >= ym + '-01')
        e = est(base, d['apr'])
        pend = max(0, e - sum(q['interest'] for q in regs if q['date'].startswith(ym)))
        avail = p['total'] - p['ins']
        field = min(avail, pend)
        q = dict(p, interest=field); anotados.append(q); got[p['id']] = field
        bal[p['debt']] -= principal(q)
    return got, bal

def horas(pays):
    h = F(SALARY, HOURS); c = 0; prev = 0; m = {}
    for p in sorted(pays, key=lambda p: p['date']):  # en sample() no hay dos pagos el mismo día
        c += principal(p); f = math.floor(c / h); m[p['id']] = f - prev; prev = f
    return m, prev, c

def hoja(pays, dk):
    m, _, _ = horas(pays)
    L = sorted([p for p in pays if p['debt'] == dk], key=lambda p: p['date'], reverse=True)
    T = sum(p['total'] for p in L); K = sum(principal(p) for p in L); H = sum(m[p['id']] for p in L)
    return dict(pagaste=T, bajo=K, intereses=T - K, horas=H,
                filas=[(p['date'], p['total'], principal(p), p['total'] - principal(p), m[p['id']]) for p in L])

def money(x): return '₡{:,}'.format(x)

def tabla(pays, titulo):
    f = formula_sobre_lo_guardado(pays, DEBTS); s = resolver_hacia_atras(pays, DEBTS)
    print(f'\n## {titulo}')
    print('| pago | deuda | fecha | total | póliza | interés guardado | fórmula sobre lo guardado (base) | interés que cuadra (base) | diferencia guardado − cuadra |')
    print('|---|---|---|---|---|---|---|---|---|')
    for p in sorted(pays, key=lambda p: (p['debt'], p['date'])):
        b, e = f[p['id']]; r = s[p['id']]
        print(f"| {p['id']} | {DEBTS[p['debt']]['name']} | {p['date']} | {money(p['total'])} | {money(p['ins'])} | {money(p['interest'])} | {money(e)} ({money(b)}) | {money(r['interest'])} ({money(r['base'])}) | {p['interest'] - r['interest']:+,} |")
    return s

def resumen(pays, titulo):
    m, H, c = horas(pays)
    print(f'\n## {titulo}: hojas de historial')
    for dk in DEBTS:
        h = hoja(pays, dk)
        print(f"- {DEBTS[dk]['name']}: Pagaste {money(h['pagaste'])} · Bajó {money(h['bajo'])} · Intereses{' y pólizas' if dk=='d3' else ''} {money(h['intereses'])} · Horas {h['horas']} h")
        for fecha, tot, k, cst, hh in h['filas']:
            print(f'    {fecha}  {money(tot)}  Bajó {money(k)} · {"intereses y pólizas" if dk=="d3" else "intereses"} {money(cst)}  {hh} h')
    total_bal = sum(d['bal'] for d in DEBTS.values())
    print(f'- Horas en casa (Progreso, tarrito, logros h8/h40/h173): {H} h · capital pagado {money(c)} · lo que debías al empezar {money(total_bal + c)} · camino {c / (total_bal + c) * 100:.2f} %')
    return H

def main():
    s_hoy = tabla(HOY, 'v7.66 / proto/v770 (lo que hay)')
    resumen(HOY, 'v7.66 / proto/v770 (lo que hay)')
    prop = [dict(p) for p in PROPUESTA]
    if os.environ.get('CHECK_MUTAR'):
        prop[2]['interest'] += 1
        print('\n(CHECK_MUTAR: p3 con ₡1 más de interés; esto tiene que fallar)')
    s_prop = tabla(prop, 'Propuesta')
    resumen(prop, 'Propuesta')
    fallas = []
    for p in prop:
        if p['interest'] != s_prop[p['id']]['interest']:
            fallas.append(f"{p['id']}: guardado {p['interest']} ≠ cuadra {s_prop[p['id']]['interest']}")
    got, bal = reproducir_hacia_adelante(prop, DEBTS)
    for p in prop:
        if got[p['id']] != p['interest']:
            fallas.append(f"{p['id']}: «Ya pagué» hacia adelante pondría {got[p['id']]}, la propuesta dice {p['interest']}")
    for k, d in DEBTS.items():
        if bal[k] != d['bal']:
            fallas.append(f"{k}: hacia adelante termina en {bal[k]}, el saldo de hoy es {d['bal']}")
    for a, b in zip(HOY, prop):
        for k in ('id', 'debt', 'date', 'total', 'ins'):
            if a[k] != b[k]: fallas.append(f"{a['id']}: cambió {k}")
    # control: lo de hoy NO cuadra (si cuadrara, esta revisión no sirve)
    got0, _ = reproducir_hacia_adelante(HOY, DEBTS)
    malos_hoy = [p['id'] for p in HOY if got0[p['id']] != p['interest']]
    print(f'\nControl: pagos de hoy que «Ya pagué» no pondría así: {malos_hoy} (tienen que ser los 5)')
    if len(malos_hoy) != 5: fallas.append('control: lo de hoy cuadra; la revisión no distingue')
    # conjuntos de Ajustes exportados desde la app
    if len(sys.argv) > 1:
        demos = json.load(open(sys.argv[1]))
        for k, D in demos.items():
            ds = {d['id']: dict(name=d['name'], bal=d['balance'], apr=d['apr'], ins=d.get('ins', 0)) for d in D['debts']}
            pays = D['payments']
            got_d, bal_d = reproducir_hacia_adelante(pays, ds)
            difs = [(p['id'], p['debt'], p['date'], p['interest'], got_d[p['id']]) for p in pays if abs(got_d[p['id']] - p['interest']) > 0.005]
            fin = [(kk, round(bal_d[kk], 2), ds[kk]['bal']) for kk in ds if abs(bal_d[kk] - ds[kk]['bal']) > 0.005]
            print(f"- demo {k} ({D.get('_hoy')}): {len(pays)} pagos; distintos de «Ya pagué»: {difs or 'ninguno'}; saldos que no cierran: {fin or 'ninguno'}")
            if difs or fin: fallas.append(f'demo {k}: {difs} {fin}')
    print('\nRESULTADO:', 'FALLA\n- ' + '\n- '.join(fallas) if fallas else 'OK: la propuesta cuadra con la fórmula de «Ya pagué», hacia atrás y hacia adelante')
    sys.exit(1 if fallas else 0)

if __name__ == '__main__':
    main()
