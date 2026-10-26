# Ventana A de noche: tres restos que la revisión encontró fuera de la franja visible (26 oct).
# Solo recolorea al azul del postigo o vuelve transparente un píxel de fondo que se coló. No dibuja nada.
# Uso: python3 -I restos_ventana_a.py hoy-ventana-noche.png salida.png
import sys
import numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('RGBA')).copy()
postigo = np.array([55, 67, 95])
n = 0
for (x0, x1, y0, y1) in [(2124, 2154, 170, 183), (2132, 2163, 1445, 1470)]:   # tapas crema del canto del postigo derecho
    caja = a[y0:y1, x0:x1]
    m = (caja[..., :3].min(-1) > 140) & (caja[..., 3] > 0)
    caja[..., :3][m] = postigo; n += int(m.sum())
caja = a[1406:1420, 1986:1999]                                                    # cuña de fondo blanco entre alféizar y postigo
m = (caja[..., :3].min(-1) > 200) & (caja[..., 3] < 255)
caja[..., 3][m] = 0; n += int(m.sum())
assert 200 < n < 1200, n
Image.fromarray(a, 'RGBA').save(sys.argv[2])
print(sys.argv[2], 'píxeles', n)
