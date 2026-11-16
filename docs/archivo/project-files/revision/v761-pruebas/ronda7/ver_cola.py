# Ronda 7: mira un estado de cola_mes1.py (sin navegador): saldos, pagos, la clave del mes 1 (8e.9) y los saldos al empezar el mes 2.
import os, sys, random, json
from decimal import Decimal as D
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); import modelo as M
exec(open(os.path.join(AQUI, 'cola_mes1.py'), encoding='utf8').read().split('FUENTES =')[0])
nombre, semilla, kk, quit = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4] == '1'
P = cargar(nombre); rng = random.Random(semilla); YM = '2026-10'
for k in range(kk + 1): c = P['generar'](rng)
ds = [dict(d) for d in c['hoy']]; ps = c['ps']; g = P['g_de'](c) if quit else D(0)
print('met', c['met'], 'bud', c['bud'], 'g', g)
for d in ds: print('  ', d['name'], d.get('type'), 'hoy', d['balance'], 'apr', d['apr'], 'min', d['min'], 'ins', d.get('ins', 0))
for p in ps: print('   pago', p)
base = M.base_f5a(ds, ps, YM, c['bud'], c['met'], g); o1 = M.orden1_de(ds, ps, YM)
print('base', [float(d['balance']) for d in base], 'orden1', [float(x) for x in o1] if o1 is not None else None)
r = M.simular(base, c['bud'], c['met'], menos1=g, int1=M.anotado(ds, ps, YM), orden1=o1)
print('o1', [ds[i]['name'] for i in r['o1']], 'hits', [[ds[i]['name'] for i in h] for h in r['hits'][:4]], 'saldos1', [float(x) for x in r['saldos'][0]])
print(json.dumps(mirar(ds, ps, YM, c['bud'], c['met'], g)))
if M.hay_pagos_mes(ps, YM):
    fin = M.fin_mes1_b(ds, ps, YM, c['bud'], c['met'], g); print('fin_mes1_b', [float(x) for x in fin])
    r2 = M.simular([dict(d, balance=f) for d, f in zip(ds, fin)], c['bud'], c['met'], desde=2); print('hits mes2+', [[ds[i]['name'] for i in h] for h in r2['hits'][:8]])
