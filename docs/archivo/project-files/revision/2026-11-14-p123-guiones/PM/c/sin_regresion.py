# PM · con pagos enteros (los de las pruebas de rev761/ronda5), el arreglo de fin_mes1_b no cambia nada: fin, «Terminás» y nombres iguales entre m6bh3v y fix.
import os, sys, random, importlib.util, json
from decimal import Decimal as D
R = sys.argv[1]; d5 = R + '/pruebas/rev761/ronda5'; os.environ.setdefault('APP', R + '/app/index.html')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import casos as K
def gen(nombre, modo=None):
    if modo: os.environ['MODO'] = modo
    sys.path.insert(0, d5); s = importlib.util.spec_from_file_location('g_' + nombre + (modo or ''), d5 + '/' + nombre + '.py'); m = importlib.util.module_from_spec(s)
    exec(compile(open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''), s.origin, 'exec'), m.__dict__); sys.path.pop(0); return m
out = {}
for nombre, modo in [('centimos_azar', 'cero'), ('quitadas_azar', None), ('nombres', None)]:
    m = gen(nombre, modo); n = dif = 0; ej = []
    for sem in range(1, 11):
        rng = random.Random(sem)
        for k in range(120):
            c = m.generar(rng); ds = c['hoy']; ps = c['ps']; g = m.g_de(c) if hasattr(m, 'g_de') else D(0); n += 1
            r = []
            for M in (K.VIEJO_V, K.FIX):
                x = [dict(d) for d in ds]
                r.append((M.fin_mes1_b(x, ps, K.YM, c['bud'], c['met'], gone=g), M.terminas_b(x, ps, K.YM, c['bud'], c['met'], gone=g), M.nombres_b(x, ps, K.YM, c['bud'], c['met'], gone=g)))
            if r[0] != r[1]: dif += 1; ej.append((sem, k))
    out[nombre] = dict(estados=n, distintos=dif, ejemplos=ej[:5])
print(json.dumps(out, ensure_ascii=False))
