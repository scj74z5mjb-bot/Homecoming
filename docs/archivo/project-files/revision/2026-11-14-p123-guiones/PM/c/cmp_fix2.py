# PM-v · el arreglo con la precedencia de DEUDA_EN_CERO (fix2) contra la app en todos los estados ya corridos (salidas de las sondas) y el barrido (contra fix, que = app en 146/146)
import os, sys, json, random
from decimal import Decimal as D
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import casos as K, casos_v, casos_v2, casos_v3
F2, F23 = K.cargar('fix2'), K.cargar('fix2_m6bh3')
q = lambda L: [str(D(str(x)).quantize(D('0.01'))) for x in L]
def app_de(archivo):
    t = open(archivo).read(); i = t.rfind('RESUMEN'); return {n: r['app'] for n, r in json.loads(t[:i]).items()}
res = []
for mod, arch in [(K, '../sonda.out'), (casos_v2, '../sonda_v2.out'), (casos_v3, '../sonda_v3.out')]:
    A = app_de(arch)
    for n, st in mod.casos().items():
        for nm, M in [('fix2', F2), ('fix2_m6bh3', F23)]:
            m = K.modelo(M, st); a = A[n]
            res.append((n, nm, a['fin'] == q(m['fin']), a['meses_tuplan'] == m['terminas'] - 1))
ui = json.load(open('../ui_v3.out'))['int=0']
for nm, M in [('fix2', F2), ('fix2_m6bh3', F23)]:
    st = K.estado([K.deuda(0, 'Tarjeta Roja', 'card', 50000, 36, 5000), dict(K.deuda(1, 'Banco Azul', 'card', 0, 24, 12000.90))], ui['pagos'], 27001, 'avalanche')
    res.append(('ui_v3', nm, q(ui['fin_app']) == q(K.modelo(M, st)['fin']), None))
for r in res: print(r)
src = open('barrido_pm.py', encoding='utf8').read(); src = src[:src.index('async def main')]; g = {'__file__': os.path.abspath('barrido_pm.py')}; exec(compile(src, 'barrido_pm.py', 'exec'), g)
rng = random.Random(5); n = ig = 0
for k in range(150):
    st = g['generar'](rng)
    if any(0 < d['balance'] < 1 for d in st['debts']) or not any(p['date'].startswith(K.YM) for p in st['payments']): continue
    n += 1; ig += K.modelo(K.FIX, st) == K.modelo(F2, st) == K.modelo(F23, st)
print('barrido', n, 'iguales fix = fix2 = fix2_m6bh3:', ig)
