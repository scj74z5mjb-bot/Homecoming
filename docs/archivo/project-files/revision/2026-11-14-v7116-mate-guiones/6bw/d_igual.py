"""d_igual.py · (d): donde 6bw.3 dice «nada cambia» (con deudas con saldo; el día del pago; desde el siguiente día de pago; sin pagos del período
con fecha del mes pasado), proQuin() entero, monthParts() y freeCash() de la v7.116 tienen que ser iguales a los de la v7.115. Imprime JSON."""
import asyncio, json, random
import h

V, P_, E = h.deuda, h.pago, h.estado
rnd = random.Random(6116)


def pagos_mixtos(ids, base_oct=('2026-10-29', '2026-10-30', '2026-10-31'), nov=('2026-11-01', '2026-11-03', '2026-11-08', '2026-11-14', '2026-11-18')):
    ps = []
    for i in range(rnd.randint(1, 4)):
        dbt = rnd.choice(ids)
        if rnd.random() < .5:
            d = rnd.choice(base_oct); k = {'mes': '2026-11'} if rnd.random() < .4 else {}
        else:
            d = rnd.choice(nov); k = {}
        if rnd.random() < .15:
            k = {'extra': True}
        tot = rnd.choice([50000, 100000, 120000.40, 75000.30, 200000, 30000.50])
        ps.append(P_(f'r{i}', dbt, d, tot, **k))
    return ps


C = []
# 1) con deudas con saldo (Préstamo vivo): todo igual, aunque haya pagos del 29-31 oct y adelantos
for j in range(30):
    vivas = [V('p', 'Préstamo', rnd.choice([300000, 1000000]), 50000, rnd.choice([5, 10, 20, 25]), type='loan')]
    otras = [V('v', 'Visa', 0, 20000, rnd.choice([5, 20])), V('t', 'Tienda', rnd.choice([0, 80000]), 10000, rnd.choice([12, 28]))]
    e = E(vivas + otras, pagos_mixtos(['p', 'v', 't', 'g']), P=rnd.choice([30, 31, 28]), a=rnd.choice([300000, 500000]), budget=rnd.choice([60000, 100000, 150000]),
          fund=rnd.choice([0, 100000]))
    C.append((f'viva{j}', e, [rnd.choice(['2026-11-01', '2026-11-02', '2026-11-08', '2026-11-15']), rnd.choice(['2026-11-16', '2026-11-20', '2026-11-27'])]))
# 2) sin deudas con saldo, el día del pago y desde el siguiente día de pago (prev = 0 porque L es de este mes)
for j in range(20):
    P = rnd.choice([1, 5, 10, 15])
    e = E([V('v', 'Visa', 0, 20000, rnd.choice([5, 20])), V('p', 'Préstamo', 0, 50000, rnd.choice([10, 25]), type='loan')], pagos_mixtos(['p', 'v', 'g']), P=P)
    dias = [f'2026-11-{P:02d}', f'2026-11-{min(28, P + rnd.randint(1, 12)):02d}']
    C.append((f'L de este mes {j} P{P}', e, dias))
# 3) sin deudas con saldo y sin pagos del período con fecha del mes pasado (solo de noviembre)
for j in range(15):
    e = E([V('v', 'Visa', 0, 20000, rnd.choice([5, 20])), V('p', 'Préstamo', 0, 50000, rnd.choice([10, 25]), type='loan')],
          pagos_mixtos(['p', 'v', 'g'], base_oct=('2026-11-02',)), P=30)
    C.append((f'solo nov {j}', e, ['2026-11-05', '2026-11-20']))
# 4) el día del pago del caso de 6bw.2 con variantes (31 oct, P30), y el 30 nov
for j in range(10):
    e = E([V('v', 'Visa', 0, 20000, rnd.choice([5, 20])), V('p', 'Préstamo', 0, 50000, rnd.choice([10, 25]), type='loan')], pagos_mixtos(['p', 'v']), P=30)
    C.append((f'dia del pago {j}', e, ['2026-10-31' if all(p['date'] <= '2026-10-31' for p in e['payments']) else '2026-11-30', '2026-11-30']))


async def main():
    out = {'n': 0, 'distintos': [], 'sin_quincena': 0}
    async with h.Apps({'v116': h.APP116, 'v115': h.APP115}) as A:
        for nm, e, ds in C:
            for d in ds:
                a = await A.medir('v116', e, d); v = await A.medir('v115', e, d)
                out['n'] += 1
                if a['q'] is None:
                    out['sin_quincena'] += 1
                if (a['q'], a['p'], a['free'], a['left']) != (v['q'], v['p'], v['free'], v['left']):
                    out['distintos'].append({'caso': nm, 'dia': d, 'v116': a['q'], 'v115': v['q'], 'p116': a['p'], 'p115': v['p'], 'pagos': e['payments']})
        out['errores'] = A.errs
    print(json.dumps(out, ensure_ascii=False, indent=1))

asyncio.run(main())
