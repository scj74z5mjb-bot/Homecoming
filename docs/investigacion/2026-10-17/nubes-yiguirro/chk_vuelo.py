# Chequeo del GIF del vuelo: la punta del pico no puede saltar entre cuadros seguidos.
# Uso: PRUEBA=1 ANCHO=700 python3 -I animar_vuelo.py base.png piezas prueba.gif, después python3 -I chk_vuelo.py prueba.gif [tope_px].
# El tope por defecto es 15 px con el pájaro a 700 px de ancho (salto legítimo: ~3,3 px de camino + 6 de planeo).
# Solo corre a 700 px sobre fondo liso: en el GIF de 110 px no encuentra el ocre del pico; ese se revisa a ojo. Sale con error si algún salto pasa el tope.
import sys
import numpy as np
from PIL import Image
g = Image.open(sys.argv[1]); tope = float(sys.argv[2]) if len(sys.argv) > 2 else 15
pos = []
for i in range(g.n_frames):
    g.seek(i); f = np.asarray(g.convert('RGB')).astype(int)
    ocre = (f[..., 0] > 170) & (f[..., 1] > 120) & (f[..., 2] < 100)
    ys, xs = np.nonzero(ocre)
    if len(xs) == 0: pos.append(None); continue
    xp = xs.max(); pos.append(float(ys[xs >= xp - 2].mean()))
saltos = [abs(b - a) for a, b in zip(pos, pos[1:]) if a is not None and b is not None]
print('cuadros con pico:', sum(p is not None for p in pos), 'salto máximo:', round(max(saltos), 1), 'px')
assert max(saltos) <= tope, 'el pájaro salta entre cuadros'
