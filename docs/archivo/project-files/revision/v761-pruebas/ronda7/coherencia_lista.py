# Ronda 7: la lista de casos de coherencia.py (¿Y si…? o «Me cayó plata extra» nombran otra que Tu plan), con lo que dice cada pantalla, para comparar dos salidas.
import sys, json, re
RX = re.compile(r'(?:Esa plata va a|That money goes to) (.+?)\.(?: |$)')
def casos(f):
    out = {}
    for l in open(f, encoding='utf8'):
        if not l.startswith('{"k"'): continue
        o = json.loads(l)
        if not o.get('va'): continue
        ult = o['va'][-1]; m = RX.search(o.get('ysi') or ''); y = m.group(1) if m else None
        if (y and y != ult) or (o.get('extra_marca') and o['extra_marca'] != ult): out[o['k']] = (o['va'], y, o.get('extra_marca'))
    return out
a, b = casos(sys.argv[1]), casos(sys.argv[2])
print('iguales' if a == b else 'DISTINTOS', sorted(a))
for k in sorted(set(a) | set(b)):
    if a.get(k) != b.get(k): print(' ', k, a.get(k), '||', b.get(k))
