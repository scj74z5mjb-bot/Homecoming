# ARCH para sonda_mes1.py: estados completos del generador de ronda5/centimos_azar.py (semilla 1), sin abrir la app.
import os, sys, json, random, importlib.util
R = sys.argv[1]; d = R + '/pruebas/rev761/ronda5'; sys.path.insert(0, d); os.environ.setdefault('APP', R + '/app/index.html'); os.environ.setdefault('MODO', 'cero')
s = importlib.util.spec_from_file_location('ca', d + '/centimos_azar.py'); C = importlib.util.module_from_spec(s)
exec(compile(open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''), s.origin, 'exec'), C.__dict__)
rng = random.Random(1); out = []
for k in range(int(sys.argv[2])):
    c = C.generar(rng)
    if c['cent']: out.append(dict(k=k, est=C.estado(c['hoy'], c, 'es')))
json.dump(out, open(sys.argv[3], 'w'), ensure_ascii=False)
print(len(out), [x['k'] for x in out])
