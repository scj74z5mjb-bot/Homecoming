#!/usr/bin/env python3
"""Propuesta (regla 3 del orden hasta la beta, Wil 25 nov 02:22:37Z, «Las seis"):
toda fila abierta o en curso que diga «Espera:» tiene que decir «La destraba:» después.
Uso: python3 tools/espera-check.py [docs/PENDIENTES.md]. Sale con 1 y lista las filas que fallan.
No está metida en pendientes-check.sh: espera el sí de la directora."""
import sys
ruta = sys.argv[1] if len(sys.argv) > 1 else 'docs/PENDIENTES.md'
fallas, n = [], 0
for l in open(ruta, encoding='utf-8'):
    x = l.rstrip('\n').split(' | ')
    if len(x) < 7 or not x[0].startswith('| ') or x[0][2:3] not in 'PK':
        continue
    if x[5] not in ('abierto', 'en curso'):
        continue
    nota = x[-1]
    i = nota.rfind('Espera:')
    if i < 0:
        continue
    n += 1
    if 'La destraba:' not in nota[i:]:
        fallas.append(x[0][2:].strip())
if fallas:
    print('FALLA: fila con «Espera:» sin «La destraba:»: ' + ', '.join(fallas)); sys.exit(1)
print(f'espera: OK ({n} filas con «Espera:»)')
