# Compara caso por caso la salida de toggle_v787b.py con el código anterior (2b880849) y el nuevo (2883cd89). Solo lee.
# Del 1 al 15 no tiene que cambiar nada; del 16 en adelante solo la frase (Q.move, Q.short y el texto #pfQPh).
# Uso: python versiones.py <toggle_base.json> <toggle_nuevo.json>
import json, sys
from collections import Counter, defaultdict
A = json.load(open(sys.argv[1], encoding='utf-8')); B = json.load(open(sys.argv[2], encoding='utf-8'))
assert len(A['casos']) == len(B['casos'])
cnt = Counter(); campos = defaultdict(Counter); ej = defaultdict(list)


def plano(x, pre=''):
    out = {}
    if isinstance(x, dict):
        for k, v in x.items(): out.update(plano(v, pre + k + '.'))
    else:
        out[pre[:-1]] = x
    return out


for a, b in zip(A['casos'], B['casos']):
    assert a['reloj'] == b['reloj'] and a['k'] == b['k'] and a['g'] == b['g']
    if 'error' in a or 'error' in b: cnt['error'] += 1; continue
    h = 1 if int(a['reloj'][8:10]) <= 15 else 2
    cnt['casos_h%d' % h] += 1
    for lado in ('off', 'on'):
        if a[lado] is None: continue
        pa, pb = plano(a[lado]), plano(b[lado])
        d = sorted(k for k in set(pa) | set(pb) if pa.get(k) != pb.get(k))
        if d:
            cnt['lados_con_cambio_h%d' % h] += 1
            for k in d: campos['h%d' % h][k] += 1
            if len(ej['h%d' % h]) < 4: ej['h%d' % h].append({'reloj': a['reloj'][:10], 'k': a['k'], 'lado': lado, **{k: [pa.get(k), pb.get(k)] for k in d}})
print(json.dumps({'cuenta': cnt, 'campos_que_cambian': campos, 'ejemplos': ej, 'errores_consola': [len(A['errores']), len(B['errores'])]}, ensure_ascii=False, indent=1))
