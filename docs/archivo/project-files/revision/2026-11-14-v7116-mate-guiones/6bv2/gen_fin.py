# Estados «cerca del final»: saldos chicos (el plan termina en 1 a 4 meses), mínimos con céntimos, deudas quitadas con pagos de este mes,
# a veces pagos normales de este mes a las que quedan y a veces un pago de la bienvenida (D1). Reloj 14 oct 2026.
import json, random, sys
sys.path.insert(0, '<revisor>/v116/tree/pruebas/v7116')
import _c116 as C
N = ['Tarjeta Roja', 'Banco Azul', 'Moto Verde', 'Casa Gris']
def r2(x): return round(x + 1e-9, 2)
def uno(rng, k):
    n = rng.choice([2, 2, 3, 3, 4]); ds = []; ps = []
    for i in range(n):
        t = rng.choice(['card', 'card', 'loan', 'loan', 'cuotas']) if i else rng.choice(['card', 'loan'])
        if t == 'cuotas':
            cu = rng.choice([5000, 10000, 15000]); ds.append(C.deuda('d%d' % i, N[i], 'cuotas', cu * rng.randrange(1, 4), cu, 15, apr=0)); continue
        bal = rng.choice([rng.randrange(1000, 30000), rng.randrange(1000, 30000) + rng.choice([0.3, 0.45, 0.77]), rng.randrange(30, 200) * 1000])
        mn = rng.choice([3000, 5000, 6000, 8000, 10000, 12000]) + (rng.choice([0.45, 0.2, 0.9]) if rng.random() < .4 else 0)
        apr = rng.choice([0, 18, 24, 30, 36, 36.48]); ins = rng.choice([0, 0, 1500]) if t == 'loan' and mn > 3000 else 0
        d = C.deuda('d%d' % i, N[i], t, bal, mn, 15, apr=apr, ins=ins)
        modo = rng.choice(['nada', 'nada', 'nada', 'justo', 'medias', 'entera'])
        if modo != 'nada':
            it = r2(bal * apr / 1200); debe = r2(bal + it + ins)
            tot = {'justo': min(round(mn), round(debe)), 'medias': round(min(mn, debe) / 2), 'entera': round(debe + .499)}[modo]
            ir = max(0, min(it, tot - ins)); cap = max(0, tot - ir - ins)
            d['balance'] = r2(max(0, bal - cap)); ps.append(C.pago('p%d' % i, d['id'], '2026-10-05', tot, interest=ir, ins=min(ins, tot), extra=False))
        ds.append(d)
    mins = 0
    for d in ds:
        if d['balance'] > .005:
            it = r2(d['balance'] * d['apr'] / 1200); mins += -(-min(d['min'], d['ins'] + d['balance'] + it) // 1)
    g = rng.choice([5000, 20000, 40000, 100000])
    ps.append(C.pago('gq', 'q0', '2026-10-0%d' % rng.randrange(2, 9), g, name='Quitada 1', extra=False))
    if rng.random() < .15: ps.append(C.pago('pp', 'onb0', '2026-10-03', rng.choice([20000, 60000]), pre=1, extra=False))
    bud = int(mins) + rng.choice([1000, 5000, 20000, 60000])
    return C.estado(ds, ps, budget=bud, method=rng.choice(['snowball', 'snowball', 'avalanche']), salary=900000, essentials=400000, payday=30)
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2])
json.dump({f'f{sys.argv[1]}_{k}': uno(rng, k) for k in range(n)}, open(sys.argv[3], 'w'), ensure_ascii=False)
