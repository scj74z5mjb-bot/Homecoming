# Resume datos/armar*.json (competencia a–e) y datos/medir*.json (casos que pasan). Uso: python3 resumen.py
import json, glob, os
D = os.path.dirname(os.path.abspath(__file__))
A = {}
for f in glob.glob(D + '/datos/armar*.json'): A.update(json.load(open(f)))
print('== competencia (a tamaños · b rellenos · c negritas/color · d acciones · e mayor÷sigue), de día')
est = sorted({k.rsplit('-', 3)[0].replace('-antes', '').replace('-despues', '') for k in A})
for w in (440, 320):
    print('-- %d px' % w)
    for e in est:
        r = []
        for v in ('antes', 'despues'):
            m = A.get('%s-%s-%d-dia' % (e, v, w))
            r.append('—' if not m else '%d·%d·%d·%d·%s' % (m['a'], m['b'], m['c'], m['d'], m['e']))
        print('%-26s %-22s → %s' % (e, r[0], r[1]))
errs = {k: v['errores'] for k, v in A.items() if v.get('errores')}
print('errores de consola en armar:', len(errs), list(errs)[:5])
tams = sorted({t for k, v in A.items() if '-despues-' in k for t in v['tamanos']}, key=lambda s: -float(s[:-2]))
print('tamaños de letra que se ven en la maqueta (todos los estados, anchos y temas):', tams)
M = {'casos': 0, 'pasan': 0, 'fallas': []}
for f in glob.glob(D + '/datos/medir-*.json'):
    if 'falla' in f or 'debug' in f: continue
    j = json.load(open(f)); M['casos'] += j['casos']; M['pasan'] += j['pasan']; M['fallas'] += j['fallas']
print('== medir: %d de %d casos pasan' % (M['pasan'], M['casos']))
for x in M['fallas']: print('  ', x[:300])
