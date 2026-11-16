# Prueba del revisor, ronda 6 (16 oct): el recorrido de ¿Y si…? (17c) con 8e.9. Estados al azar con sesgo: una deuda chica que el plan deja en cero
# este mes con lo de más (sobra para la siguiente), y plata extra o un pago de más (F5 A) a otra deuda que la vuelve más chica que la siguiente del mes.
# Compara, como nombres.py, Tu plan («Lo de más va a»), el paso 5, ¿Y si…? y «Me cayó plata extra» con modelo.py (nombres_b y recorrido_b).
# Uso: CHROME=... APP=/ruta/index.html N=150 SEMILLA=1 python3 recorrido_azar.py
import os, sys, random
from decimal import Decimal as D
sys.argv = sys.argv[:1]
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nombres.py'); G = {'__file__': _p, '__name__': 'nom'}
exec(compile(open(_p, encoding='utf8').read().replace('asyncio.run(main())', ''), _p, 'exec'), G)
M = G['M']; r0 = G['r0']

def generar(rng):
    n = rng.choice([3, 3, 4]); met = rng.choice(['snowball', 'snowball', 'avalanche']); apr0 = rng.choice([18, 24, 30, 36])
    base = []
    for k in range(n):
        bal = rng.randrange(15, 60) * 1000 if k == 0 else rng.randrange(80, 400) * 1000
        apr = apr0 if met == 'avalanche' else rng.choice([12, 18, 24, 30, 36])
        mn = max(5000, round(bal * rng.choice([.03, .05]) / 1000) * 1000); tipo = rng.choice(['card', 'loan'])
        base.append(dict(id='d%d' % k, onb=False, name=G['NOMBRES'][k], type=tipo, balance=bal, apr=apr, min=mn, due=15, ins=0))
    mins = sum(int(M.minimo_visible(d, d['balance'])) for d in base)
    bud = mins + base[0]['balance'] + rng.choice([5000, 20000, 60000, 100000])
    r = M.simular(base, bud, met); partes = r['pagos'][0] if r['pagos'] else {}
    hoy = [dict(d) for d in base]; ps = []
    for k, d in enumerate(base):
        it = M.interes(d['balance'], d['apr']); parte = partes.get(k, D(0)); modo = rng.choice(['nada', 'justo']) if k else rng.choice(['nada', 'nada', 'justo'])
        if modo == 'justo' and parte > 0:
            tot = min(r0(parte), r0(D(str(d['balance'])) + it)); cap = max(D(0), D(tot) - it)
            hoy[k]['balance'] = float(max(D(0), D(str(d['balance'])) - cap)); ps.append(dict(id='p%d' % len(ps), debt=d['id'], date='2026-10-05', total=tot, interest=float(it), ins=0, extra=False))
    # a una deuda que no es la primera ni la segunda del mes: plata extra o un pago de más que la deja más chica que la segunda
    o = M.orden(base, [D(str(d['balance'])) for d in base], met); otras = [i for i in o[2:]] or [i for i in o[1:]]
    j = rng.choice(otras); seg = o[1] if len(o) > 1 else None
    if seg is not None and j != seg:
        falta = D(str(hoy[j]['balance'])) - D(str(hoy[seg]['balance'])) + rng.choice([1000, 10000, 30000])
        x = int(min(max(falta, D(1000)), D(str(hoy[j]['balance'])) - 1000))
        if x > 0:
            if rng.random() < .5: hoy[j]['balance'] -= x; ps.append(dict(id='p%d' % len(ps), debt=base[j]['id'], date='2026-10-08', total=x, interest=0, extra=True, ins=0))
            else:   # pago de más con «Ya pagué» (F5 A): la parte del mes más x
                it = M.interes(base[j]['balance'], base[j]['apr']); tot = r0(partes.get(j, D(0))) + x; cap = max(D(0), D(tot) - it)
                if not any(p['debt'] == base[j]['id'] and not p['extra'] for p in ps):
                    hoy[j]['balance'] = float(max(D(0), D(str(base[j]['balance'])) - cap)); ps.append(dict(id='p%d' % len(ps), debt=base[j]['id'], date='2026-10-06', total=tot, interest=float(it), ins=0, extra=False))
    return dict(hoy=hoy, ps=ps, bud=bud, met=met, monto=rng.choice([1000, 10000, 30000]))
G['generar'] = generar
G['asyncio'].run(G['main']())
