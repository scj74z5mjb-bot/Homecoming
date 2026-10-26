# Arreglo de la ventana de Hoy de noche (sunrise-night): la cara de adentro del marco derecho
# (la jamba, x 912-942, y 170-666 en la imagen de 1200x900) quedó en durazno de día y se ve
# como una raya gruesa y clara. Este script solo RECOLOREA esa cara al azul de noche; no dibuja nada.
# Las líneas de contorno (crema) y lo que está fuera de la caja no se tocan.
# Uso: python3 -I jamba_noche.py sunrise-night.webp salida.png
import sys
import numpy as np
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGBA')
a = np.asarray(im).astype(float)
X0, X1, Y0, Y1 = 912, 942, 170, 666   # 666: abajo empieza la repisa, que de noche sí es durazno (luz)
NOCHE = np.array([0x2A, 0x37, 0x52], float)     # un poco más oscuro que el postigo (#31405F): cara en sombra
DURAZNO = np.array([0xF9, 0xE5, 0xC7], float)   # el relleno que quedó de día
caja = a[Y0:Y1, X0:X1, :3]
dist = np.sqrt(((caja - DURAZNO) ** 2).sum(-1))
calido = (caja[..., 0] - caja[..., 2]) > 18       # el contorno crema es casi neutro (r-b pequeño); el durazno no
t = np.clip(1 - (dist - 25) / 60, 0, 1) * calido   # 1 = durazno puro, baja en los bordes suavizados
caja[:] = caja * (1 - t[..., None]) + NOCHE * t[..., None]
n = int((t > 0.5).sum())
assert 4000 < n < 20000, f'recoloreó {n} píxeles: revisar la caja'
Image.fromarray(a.round().clip(0, 255).astype('uint8'), 'RGBA').save(dst)
print(dst, 'píxeles recoloreados (t>0.5):', n)
