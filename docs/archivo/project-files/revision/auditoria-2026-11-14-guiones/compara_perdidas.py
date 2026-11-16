# Compara corridas de pruebas/v8/sinperdidas.cjs (su archivo sinperdidas.json). Solo lee.
# Uso: python3 compara_perdidas.py base.json otra.json [otra2.json ...]
#   base = el v8 solo; otra = la unión. Cuenta como pérdida lo que no es «permitido» ni «movidos».
# Imprime las rutas con pérdida que la otra tiene y la base no, las que cambian, y las que la base tiene y la otra no.
import json, sys
def perdidas(p):
    d = json.load(open(p, encoding='utf-8')); out = {}
    for e in d['perdidas']:
        mal = {k: v for k, v in e.items() if k not in ('ruta', 'hoja', 'permitido', 'movidos')}
        if mal: out[e['ruta']] = mal
    return d['resumen'], out
r0, B = perdidas(sys.argv[1]); print('base:', r0, '·', len(B), 'rutas con pérdida')
for p in sys.argv[2:]:
    r, O = perdidas(p); print('\n' + p + ':', r, '·', len(O), 'rutas con pérdida')
    print('  iguales a la base:', sum(1 for k in B if k in O and O[k] == B[k]), 'de', len(B))
    for k in O:
        if k not in B: print('  + solo aquí:', k[:140], json.dumps(O[k], ensure_ascii=False)[:300])
        elif O[k] != B[k]: print('  ~ cambia:', k[:140], json.dumps(O[k], ensure_ascii=False)[:300])
    for k in B:
        if k not in O: print('  - solo en la base:', k[:140])
