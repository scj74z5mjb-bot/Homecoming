# Arreglo de la ventana de Hoy de noche (sunrise-night): la cara de adentro del marco derecho
# (la jamba, x 912-942, y 170-666 en la imagen de 1200x900) quedó en durazno de día y se ve
# como una raya gruesa y clara. Este script solo RECOLOREA esa cara al azul de noche; no dibuja nada.
# v2 (26 oct): la v1 mezclaba píxel por píxel y dejaba bordes dentados. Ahora, fila por fila, pinta parejo
# todo lo que hay entre el contorno crema de la izquierda y el de la derecha (durazno y rayas de tinta),
# con esos dos bordes suavizados entre filas (mediana). La mediana puede pisar 1 px del borde de adentro
# de un contorno en algunas filas; a 440 px no se ve. Corre sobre el WEBP de 1200x900 de la app; con la
# PNG de 1448x1086 de arte/aprobadas todavía no está probado.
# Uso: python3 -I jamba_noche.py sunrise-night.webp salida.png [escala]
import sys
import numpy as np
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
k = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
im = Image.open(src).convert('RGBA')
a = np.asarray(im).astype(float)
X0, X1, Y0, Y1 = [round(v * k) for v in (912, 942, 170, 666)]   # 666: abajo empieza la repisa, que de noche sí es durazno (luz)
NOCHE = np.array([0x2A, 0x37, 0x52], float)     # un poco más oscuro que el postigo (#31405F): cara en sombra
caja = a[Y0:Y1, X0:X1, :3]
# Contorno crema: claro y casi neutro. El durazno (r-b > 22) y las rayas grises de tinta no lo son.
claro = (caja.min(-1) > 210) & ((caja[..., 0] - caja[..., 2]) <= 22)
calido = ((caja[..., 0] - caja[..., 2]) > 18) & (caja[..., 0] > 170) & (caja[..., 2] < 215)
izq = np.full(len(caja), -1); der = np.full(len(caja), -1)
for y in range(len(caja)):
    if not calido[y].any(): continue
    xs = np.where(claro[y])[0]
    if len(xs) < 2: continue
    l = xs[0]
    while l + 1 < caja.shape[1] and claro[y, l + 1]: l += 1      # fin del contorno de la izquierda
    r = xs[-1]
    while r - 1 > l and claro[y, r - 1]: r -= 1                  # inicio del contorno de la derecha
    if r - l > 3: izq[y], der[y] = l + 1, r - 1
w = max(3, round(15 * k))
def mediana(v):
    out = v.copy()
    for y in range(len(v)):
        if v[y] < 0: continue
        s = v[max(0, y - w):y + w + 1]; s = s[s >= 0]
        out[y] = int(np.median(s))
    return out
izq, der = mediana(izq), mediana(der)
n = 0
for y in range(len(caja)):
    if izq[y] < 0: continue
    caja[y, izq[y]:der[y] + 1] = NOCHE; n += der[y] + 1 - izq[y]
assert int(4000 * k * k) < n < int(20000 * k * k), f'pintó {n} píxeles: revisar la caja'
Image.fromarray(a.round().clip(0, 255).astype('uint8'), 'RGBA').save(dst)
quedan = int((((caja[..., 0] - caja[..., 2]) > 18) & (caja[..., 0] > 170) & (caja[..., 2] < 215)).sum())
print(dst, 'píxeles pintados:', n, '| cálidos que quedan en la caja:', quedan, '| ancho del tramo (mín, máx):', int((der - izq + 1)[izq >= 0].min()), int((der - izq + 1)[izq >= 0].max()))
