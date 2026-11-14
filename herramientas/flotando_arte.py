#!/usr/bin/env python3
"""Arma v8/js/14-flotando-arte.js con los 33 íconos del juego de la v8 (v8/arte/juego/*.webp) para «Objetos flotando»
(spec 6v8.1 fila 28, PASE fila 29). Regla 8: el arte es de Weave; esto solo lo mete en la app, sin tocar un píxel.
«casita-grande» va con el nombre «casita» (como en la maqueta). El colchón no está: Wil lo sacó (13 nov 23:07:33Z). El dominó tampoco: Wil lo sacó (14 nov 16:21:13Z, «quita el dominó de los íconos»; spec 6v8.20).
Uso: python3 herramientas/flotando_arte.py   (después: python3 herramientas/armar_v8.py)
No imprime el base64."""
import os, glob, base64, json
from PIL import Image
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARPETA = os.path.join(RAIZ, 'v8', 'arte', 'juego')
SALIDA = os.path.join(RAIZ, 'v8', 'js', '14-flotando-arte.js')
arte, nat = {}, {}
for f in sorted(glob.glob(os.path.join(CARPETA, '*.webp'))):
    n = os.path.basename(f)[:-5]
    if n == 'casita-grande': n = 'casita'
    if n in ('colchon', 'domino'): continue
    with Image.open(f) as im: nat[n] = list(im.size)
    arte[n] = base64.b64encode(open(f, 'rb').read()).decode()
assert len(arte) == 33, f'{len(arte)} íconos; tienen que ser 33'
assert 'cuadro' in arte and 'perrita' in arte
with open(SALIDA, 'w', encoding='utf-8') as o:
    o.write('/* spec 6v8.1 fila 28 · los 33 íconos de «Objetos flotando» (v8/arte/juego, de Weave). Lo arma herramientas/flotando_arte.py: no editar a mano */\n')
    o.write('window.__V8_FLOTA_NAT = ' + json.dumps(nat, sort_keys=True) + ';\n')
    o.write('window.__V8_FLOTA_ARTE = ' + json.dumps(arte, sort_keys=True) + ';\n')
print(f'{len(arte)} íconos, {sum(len(v) for v in arte.values()):,} caracteres de base64 → {os.path.relpath(SALIDA, RAIZ)}')
