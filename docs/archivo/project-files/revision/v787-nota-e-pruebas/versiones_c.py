# Compara caso por caso la salida de toggle_v787c.py en 2883cd89 (base) y ce596867 (nota E). Solo lee.
# Del 1 al 15 no tiene que cambiar nada (salvo los campos nuevos G1, G2 y O1, que la base no tiene).
# Desde el 16 con G1 = 0 tampoco (G2 = G, como antes). Desde el 16 con G1 > 0 cambian las cajitas, la frase y la hoja.
# Uso: python versiones.py <toggle_base.json> <toggle_nuevo.json>
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modelo_v787c import modelo  # noqa: E402
NUEVOS = ('Q.G1', 'Q.G2', 'Q.O1')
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
        x = b[lado]; Q = x['Q']
        G1 = modelo(b['g'], x['hoy'], x['payLast'], x['free']).get('G1') if Q else None
        grupo = 'h1' if h == 1 else ('h2_sin_quincena' if not Q else ('h2_G1_cero' if G1 == 0 else 'h2_G1_mayor_0'))
        cnt['lados_' + grupo] += 1
        pa, pb = plano(a[lado]), plano(b[lado])
        d = sorted(k for k in set(pa) | set(pb) if pa.get(k) != pb.get(k) and k not in NUEVOS)
        if d:
            cnt['lados_con_cambio_' + grupo] += 1
            for k in d: campos[grupo][k] += 1
            if len(ej[grupo]) < 4: ej[grupo].append({'reloj': a['reloj'][:10], 'k': a['k'], 'lado': lado, **{k: [pa.get(k), pb.get(k)] for k in d}})
print(json.dumps({'cuenta': cnt, 'campos_que_cambian': campos, 'ejemplos': ej, 'errores_consola': [len(A['errores']), len(B['errores'])]}, ensure_ascii=False, indent=1))
