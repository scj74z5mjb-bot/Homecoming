# PM · ¿las pruebas de rev761/ronda5 generan pagos normales de este mes con céntimos? Corre sus generadores (sin abrir la app) y cuenta.
import os, sys, random, importlib.util, json
from decimal import Decimal as D
R = sys.argv[1]; d5 = R + '/pruebas/rev761/ronda5'; os.environ.setdefault('APP', R + '/app/index.html')
def gen(nombre, modo=None):
    if modo: os.environ['MODO'] = modo
    sys.path.insert(0, d5); s = importlib.util.spec_from_file_location('g_' + nombre + (modo or ''), d5 + '/' + nombre + '.py'); m = importlib.util.module_from_spec(s)
    src = open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''); exec(compile(src, s.origin, 'exec'), m.__dict__); sys.path.pop(0); return m
out = {}
for nombre, modo, campo_ps in [('centimos_azar', 'cero', 'ps'), ('centimos_azar', 'sinpago', 'ps'), ('quitadas_azar', None, 'ps'), ('nombres', None, 'ps')]:
    m = gen(nombre, modo); n = tot = cent = cent50 = 0
    for sem in range(1, 41):
        rng = random.Random(sem)
        for k in range(150):
            c = m.generar(rng); n += 1
            for p in c[campo_ps]:
                if p.get('extra') or not p['date'].startswith('2026-10'): continue
                tot += 1; f = D(str(p['total'])) % 1
                if f: cent += 1
                if f >= D('0.5'): cent50 += 1
    out[nombre + ('/' + modo if modo else '')] = dict(estados=n, pagos_normales_del_mes=tot, con_centimos=cent, con_50_o_mas=cent50)
print(json.dumps(out, ensure_ascii=False, indent=1))
