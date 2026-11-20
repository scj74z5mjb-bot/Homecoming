"""Lee la salida de invariantes.py y falla si algo no está bien (invariantes.py imprime y sale con 0 aunque falle).
  python3 invariantes.py > inv.out; python3 ci/leer_invariantes.py inv.out
Pide: cada i… verdadero, sin textos en inglés en español (i6_leaks vacío), I18N con los dos idiomas iguales, «undo: … ok»,
la confirmación abierta, el recorrido visible y «errors: []»."""
import json, re, sys
t = open(sys.argv[1], encoding='utf-8').read()
mal = []
ini = t.index('{'); fin = t.index('\n}', ini) + 2
inv = json.loads(t[ini:fin])
for k, v in inv.items():
    if isinstance(v, bool) and not v: mal.append(k)
if inv.get('i6_leaks'): mal.append('i6_leaks ' + json.dumps(inv['i6_leaks'], ensure_ascii=False))
if not (inv.get('i18n') or {}).get('ok'): mal.append('i18n ' + json.dumps(inv.get('i18n')))
if not re.search(r"^undo: .* ok$", t, re.M): mal.append('undo')
if not re.search(r"^confirm cancel: \{'open': True", t, re.M): mal.append('confirm cancel')
if not re.search(r"^tour: .*'hidden': False\}$", t, re.M): mal.append('tour')
if not re.search(r"^errors: \[\]$", t, re.M): mal.append('errors')
n = sum(1 for v in inv.values() if isinstance(v, bool)) + 6
print(f'invariantes: {n - len(mal)} de {n}' + ('' if not mal else ' · fallan: ' + ', '.join(mal)))
sys.exit(1 if mal else 0)
