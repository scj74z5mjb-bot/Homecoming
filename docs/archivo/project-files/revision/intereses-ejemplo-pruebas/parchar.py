#!/usr/bin/env python3
"""Copia la carpeta de la app y cambia textos exactos en index.html (cada uno tiene que aparecer una sola vez)."""
import shutil, sys, json
src, dst, cambios = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
shutil.rmtree(dst, ignore_errors=True); shutil.copytree(src, dst)
f = dst + '/index.html'; h = open(f, encoding='utf-8').read()
for a, b in cambios:
    n = h.count(a)
    if n != 1: sys.exit(f'«{a}» aparece {n} veces')
    h = h.replace(a, b)
open(f, 'w', encoding='utf-8').write(h); print('ok', dst, len(cambios), 'cambios')
