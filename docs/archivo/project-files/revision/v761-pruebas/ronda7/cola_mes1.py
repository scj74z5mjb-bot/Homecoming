# Prueba del revisor, ronda 7 (17 oct): ¿cuántas veces la cola del recorrido de 17c (¿Y si…?, «Me cayó plata extra») sigue un orden distinto
# del que usa el plan desde el mes 2, cuando el mes 1 del plan no reparte lo de más? Solo el modelo (modelo.py, escrito desde el spec); sin la app.
# Uso: APP=... CHROME=... python3 cola_mes1.py   (los generadores de las pruebas necesitan esas variables, pero aquí no se abre el navegador)
import os, sys, random, json
from decimal import Decimal as D
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); import modelo as M

def cargar(nombre):
    p = os.path.join(AQUI, nombre); ls = open(p, encoding='utf8').read().split('\n')
    ls = [l for l in ls if l.strip() not in ('asyncio.run(main())', "G['asyncio'].run(G['main']())")]   # sin correr la prueba (sin navegador)
    P = {'__name__': 'x', '__file__': p}; exec(compile('\n'.join(ls), p, 'exec'), P); return P

def mirar(ds, ps, ym, bud, met, g):
    base = M.base_f5a(ds, ps, ym, bud, met, g)
    r = M.simular(base, bud, met, menos1=g, int1=M.anotado(ds, ps, ym), orden1=M.orden1_de(ds, ps, ym))
    if not r['ok']: return None
    m1 = [i for i in (r['hits'][0] if r['hits'] else []) if M.nombrable(ds[i], ps, ym)]
    nm = M.nombres_b(ds, ps, ym, bud, met, g); rec, prim = M.recorrido_b(ds, ps, ym, bud, met, g)
    cola = [i for i in rec if i not in nm]
    if not M.hay_pagos_mes(ps, ym): hs = r['hits'][1:]
    else:
        fin = M.fin_mes1_b(ds, ps, ym, bud, met, g)
        if fin is None: return None
        hs = M.simular([dict(d, balance=f) for d, f in zip(ds, fin)], bud, met, desde=2)['hits']
    seq = []
    for h in hs:
        for i in h:
            if i not in seq and i not in nm and ds[i].get('type') != 'cuotas' and M.nombrable(ds[i], ps, ym): seq.append(i)
    rs = M.simular(base, bud, met, menos1=g, int1=M.anotado(ds, ps, ym))            # el mismo mes 1 sin la clave de 8e.9 (los saldos de hoy después del mes 1)
    cola_sin = [i for i in rs['o1'] if i in cola] + [i for i in cola if i not in rs['o1']]
    return dict(m1_vacio=not m1, cola=cola, seq=seq, nm=nm, distinta=bool(cola and seq and cola[0] != seq[0]), clave=bool(cola and cola[0] != cola_sin[0]), cola_sin=cola_sin)

FUENTES = [('nombres.py', 1, 1000, False), ('nombres.py', 20261015, 1000, False), ('recorrido_azar.py', 1, 150, False), ('recorrido_azar.py', 2, 150, False),
           ('quitadas_azar.py', 1, 120, True), ('quitadas_azar.py', 2, 150, True)]
tot = {}; ejemplos = []
for nombre, semilla, n, quit in FUENTES:
    P = cargar(nombre); rng = random.Random(semilla); YM = '2026-10'; t = dict(estados=0, mes1_vacio=0, distinta_mes1_vacio=0, distinta_mes1_con=0, clave_mes1_vacio=0, clave_mes1_con=0)
    for k in range(n):
        c = P['generar'](rng); ds = [dict(d) for d in c['hoy']]; g = P['g_de'](c) if quit else D(0)
        x = mirar(ds, c['ps'], YM, c['bud'], c['met'], g)
        if x is None: continue
        t['estados'] += 1
        if x['distinta']: t['distinta_mes1_vacio' if x['m1_vacio'] else 'distinta_mes1_con'] += 1
        if x['m1_vacio']: t['mes1_vacio'] += 1
        if x['clave']:
            t['clave_mes1_vacio' if x['m1_vacio'] else 'clave_mes1_con'] += 1
            if x['m1_vacio'] and len(ejemplos) < 12: ejemplos.append(dict(prueba=nombre, semilla=semilla, k=k, nombra=[ds[i]['name'] for i in x['nm']], cola=[ds[i]['name'] for i in x['cola']], cola_sin_clave=[ds[i]['name'] for i in x['cola_sin']], plan_mes2=[ds[i]['name'] for i in x['seq']], g=float(g)))
        if False and x['distinta']:
            pass
            if x['m1_vacio'] and len(ejemplos) < 12: ejemplos.append(dict(prueba=nombre, semilla=semilla, k=k, nombra=[ds[i]['name'] for i in x['nm']], cola=[ds[i]['name'] for i in x['cola']], plan_mes2=[ds[i]['name'] for i in x['seq']], g=float(g)))
    tot['%s s%d' % (nombre, semilla)] = t; print(nombre, semilla, t, flush=True)
print('RESUMEN', json.dumps(tot, ensure_ascii=False)); print(json.dumps(ejemplos, ensure_ascii=False, indent=1))
