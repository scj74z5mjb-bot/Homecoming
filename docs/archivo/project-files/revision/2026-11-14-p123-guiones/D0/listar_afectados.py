# D0 · lista (sin navegador) los casos de quitadas_azar y nombres (ronda5), semillas 1-40, con una deuda 0 < saldo < ₡1 y algún pago (6y.2)
import os, re, random, json, importlib.util
from decimal import Decimal as D
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RV = P + '/tree/pruebas/rev761/ronda5'
sp = importlib.util.spec_from_file_location('m', RV + '/modelo.py'); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
def gen(rel):
    src = open(RV + '/' + rel, encoding='utf8').read(); g = {'M': M, 'D': D, 'random': random, 'YM': '2026-10', 'NOMBRES': ['Tarjeta Roja', 'Banco Azul', 'Moto Verde', 'Casa Gris']}
    for n in ('r0', 'generar'):
        exec(re.search(r'^def ' + n + r'\(.*?(?=^\S)', src, re.S | re.M).group(0), g)
    return g['generar']
out = {}
for rel, N in (('quitadas_azar.py', 120), ('nombres.py', 150)):
    G = gen(rel); out[rel] = {}
    for s in range(1, 41):
        rng = random.Random(s); L = []
        for k in range(N):
            c = G(rng)
            if any(0 < d['balance'] < 1 and any(p['debt'] == d['id'] for p in c['ps']) for d in c['hoy']): L.append(k)
        if L: out[rel][s] = L
json.dump(out, open(os.path.dirname(os.path.abspath(__file__)) + '/afectados.json', 'w'))
print({r: sum(len(v) for v in x.values()) for r, x in out.items()})
