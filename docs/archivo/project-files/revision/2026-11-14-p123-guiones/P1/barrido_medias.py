# P1-v · barrido sin navegador en el borde de P1 con pagos a medias con céntimos a las deudas que quedan.
# Cuenta dónde m6bh3v (cero copiado de `clears`) y m6bh3v_spec (cero = la fila cubre lo que debe) dan otro final del mes 1 u otro «Terminás».
import sys, os, json, random
from decimal import Decimal as D
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import modelos
from modelos import cargar, correr
modelos.MODELOS['m6bh3v_spec'] = cargar('m6bh3v_spec', os.path.join(AQUI, 'm6bh3v_spec.py'))
M = modelos.MODELOS
rng = random.Random(int(os.environ.get('SEMILLA', '3'))); N = int(os.environ.get('N', '2000'))
cnt = dict(estados=0, borde=0, fin_v_vs_spec=0, N_v_vs_spec=0, N_viejo_vs_v=0); ej = []
for k in range(N):
    n = rng.choice([2, 2, 3]); ds = []; ps = []
    for i in range(n):
        base = rng.choice([rng.randrange(20, 400) * 100, rng.randrange(1, 30) * 1000]) + rng.choice([0, .2, .45, .6, .8, .99])
        apr = rng.choice([0, 0, 12, 36]); it = M['m6bh3'].interes(base, apr); debe = D(str(base)) + it
        if rng.random() < .5: mn = float(debe + D(str(rng.choice([.01, .05, .3, .45, .7]))))   # debe menos que su mínimo, pero ⌈debe⌉ puede pasar el mínimo
        else: mn = round(base * rng.choice([.03, .1, .5]), 2) + rng.choice([0, .3, .8])
        pago_med = 0
        if rng.random() < .6:
            pago_med = round(rng.uniform(1, float(debe) * .6), 0) + rng.choice([.5, .6, .75, .9, .99])
            interes_p = float(it) if pago_med > float(it) else 0
            hoy = round(base - (pago_med - interes_p), 2)
            if hoy <= 0: pago_med = 0; hoy = base
            else: ps.append(dict(id='r%d' % i, debt='d%d' % i, date='2026-10-05', total=pago_med, interest=interes_p, ins=0, extra=False))
        else: hoy = base
        ds.append(dict(id='d%d' % i, onb=False, name='D%d' % i, type=rng.choice(['card', 'loan']), balance=hoy, apr=apr, min=mn, due=15, ins=0))
    a1 = M['m6bh3'].anotado(ds, ps, '2026-10'); B = M['m6bh3'].base_f1(ds, ps, '2026-10')
    smin = sum(int(M['m6bh3'].minimo_visible(d, d['balance'], a)) for d, a in zip(B, a1))
    g = rng.choice([1000, 5000, 20000]); pago = smin + rng.randrange(0, g)
    ps = ps + [dict(id='g', debt='q0', name='Q', date='2026-10-05', total=g, interest=0, ins=0, extra=False)]
    c = dict(debts=ds, payments=ps, budget=pago, method=rng.choice(['snowball', 'avalanche']))
    cnt['estados'] += 1
    try: r = {nm: correr(Mo, c) for nm, Mo in M.items()}
    except Exception as e: continue
    if not r['m6bh3v']['borde']: continue
    cnt['borde'] += 1
    a, b, s = r['m6bh3'], r['m6bh3v'], r['m6bh3v_spec']
    cnt['fin_v_vs_spec'] += b['fin_mes1'] != s['fin_mes1']; cnt['N_v_vs_spec'] += b['N'] != s['N']; cnt['N_viejo_vs_v'] += a['N'] != b['N']
    if b['N'] != s['N'] and len(ej) < 8: ej.append(dict(k=k, caso=c, m6bh3=a, m6bh3v=b, m6bh3v_spec=s))
print(json.dumps(cnt)); json.dump(ej, open(os.path.join(AQUI, 'barrido_medias_ej.json'), 'w'), ensure_ascii=False, indent=1, default=str)
