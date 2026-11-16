# PM-v · ¿el arreglo sobre el modelo de rev761 (fix_m6bh3) da lo mismo que el arreglo sobre m6bh3v (fix) en los estados del barrido y en los casos N2?
import os, sys, random, json, importlib.util
from decimal import Decimal as D
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import casos as K, casos_v2
src = open('barrido_pm.py', encoding='utf8').read(); src = src[:src.index('async def main')]
g = {'__file__': os.path.abspath('barrido_pm.py')}; exec(compile(src, 'barrido_pm.py', 'exec'), g)
F3 = K.cargar('fix_m6bh3')
rng = random.Random(5); n = igual = 0; difs = []
for k in range(150):
    st = g['generar'](rng)
    if any(0 < d['balance'] < 1 for d in st['debts']): continue
    if not any(p['date'].startswith(K.YM) for p in st['payments']): continue
    a, b = K.modelo(K.FIX, st), K.modelo(F3, st); n += 1
    if a == b: igual += 1
    else: difs.append((k, a, b))
print(json.dumps(dict(estados=n, iguales=igual, difs=difs[:3]), ensure_ascii=False, default=str))
for nm, st in casos_v2.casos().items(): print(nm, K.modelo(F3, st))
