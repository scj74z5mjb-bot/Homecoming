# Corre el modelo independiente de mathcheck.py (sim, rank, rank_x) en los casos de este informe, sin tocar mathcheck.py.
import sys, json
src = open(sys.argv[1], encoding='utf8').read()
cut = src.index('random.seed(7)')
ns = {'__file__': sys.argv[1]}
exec(compile(src[:cut], 'mathcheck_head', 'exec'), ns)
sim = ns['sim']
def d(id, bal, mn, ty='cuotas', apr=0, due=5): return {'id': id, 'name': id, 'type': ty, 'balance': bal, 'apr': apr, 'min': mn, 'due': due, 'ins': 0}
casos = {
 'A sin extra': ([d('Ropa', 60000, 20000), d('Tele', 100000, 50000, due=20)], 70000, 0),
 'A one_time 65,000': ([d('Ropa', 60000, 20000), d('Tele', 100000, 50000, due=20)], 70000, 65000),
 'A con lo que dice ¿Y si…? ya anotado (Ropa 20,000, Tele 75,000)': ([d('Ropa', 20000, 20000), d('Tele', 75000, 50000, due=20)], 70000, 0),
 'B3 one_time 300,000': ([d('Ropa', 60000, 20000), d('Tele', 100000, 50000, due=20), d('Celular', 360000, 40000, due=12)], 110000, 300000),
 'B3 sin extra': ([d('Ropa', 60000, 20000), d('Tele', 100000, 50000, due=20), d('Celular', 360000, 40000, due=12)], 110000, 0),
 'B3 con lo que dice ¿Y si…? ya anotado (Ropa 20,000, Tele 50,000, Celular 150,000)': ([d('Ropa', 20000, 20000), d('Tele', 50000, 50000, due=20), d('Celular', 150000, 40000, due=12)], 110000, 0),
 'G con lo que dice ¿Y si…? ya anotado (Tarjeta 27,000, Ropa 33,000)': ([d('Tarjeta', 27000, 10000, 'card', 36, 15), d('Ropa', 33000, 20000), d('Tele', 100000, 50000, due=20)], 100000, 0),
 'G one_time 100,000': ([d('Tarjeta', 100000, 10000, 'card', 36, 15), d('Ropa', 60000, 20000), d('Tele', 100000, 50000, due=20)], 100000, 100000),
 'G sin extra': ([d('Tarjeta', 100000, 10000, 'card', 36, 15), d('Ropa', 60000, 20000), d('Tele', 100000, 50000, due=20)], 100000, 0),
}
out = {}
for k, (ds, b, o) in casos.items():
    r = sim(ds, b, 'snowball', one_time=o)
    out[k] = {'ok': r[0], 'meses': r[1], 'intereses': r[2], 'payoff': r[3], 'alloc_mes1': r[5], 'target_mes1': r[6]}
print(json.dumps(out, ensure_ascii=False, indent=1))
