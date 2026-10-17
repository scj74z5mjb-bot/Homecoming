# Recorta el verde #00FF00 de una hoja con varias piezas y guarda cada pieza aparte (código que integra, no dibuja).
# Uso: python3 -I separar_piezas.py hoja_verde.png carpeta_salida prefijo [area_minima]
# Igual que recortar_verde.py (alfa de 20 a 160, quita el verde a todos los píxeles), pero NO borra las piezas
# separadas: cada mancha grande es una pieza; las chicas (menos de area_minima px) se borran como basura.
# Las piezas salen numeradas por fila y luego por columna (de arriba abajo, de izquierda a derecha).
import sys, os
import numpy as np
from PIL import Image
from scipy import ndimage
src, out, pref = sys.argv[1], sys.argv[2], sys.argv[3]
amin = int(sys.argv[4]) if len(sys.argv) > 4 else 2000
os.makedirs(out, exist_ok=True)
a = np.asarray(Image.open(src).convert('RGB')).astype(float)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
mx = np.maximum(r, b)
verde = g - mx
vb = float(np.median(np.concatenate([verde[:20, :20].ravel(), verde[-20:, -20:].ravel()])))
tope = min(160.0, vb * 0.8)  # el verde del fondo no siempre es #00FF00 puro
alfa = np.clip(1 - (verde - 20) / (tope - 20), 0, 1)
g = np.minimum(g, mx)
al8 = (alfa * 255).round().astype('uint8')
vis = al8 > 8
lab, n = ndimage.label(vis, structure=np.ones((3, 3)))
areas = ndimage.sum(vis, lab, range(1, n + 1))
grandes = [i + 1 for i, s in enumerate(areas) if s >= amin]
basura = ~np.isin(lab, grandes) & vis
al8[basura] = 0
rgba = np.dstack([r, g, b, al8]).round().astype('uint8')
cajas = []
for i in grandes:
    ys, xs = np.nonzero(lab == i)
    cajas.append((ys.min(), ys.max(), xs.min(), xs.max(), i))
# filas: agrupar por centro vertical
alto = a.shape[0]
cajas.sort(key=lambda c: (c[0] + c[1]) / 2)
filas, actual = [], []
for c in cajas:
    if actual and (c[0] + c[1]) / 2 - (actual[-1][0] + actual[-1][1]) / 2 > alto * 0.15:
        filas.append(actual); actual = []
    actual.append(c)
if actual: filas.append(actual)
k = 0
for f in filas:
    for (y0, y1, x0, x1, i) in sorted(f, key=lambda c: c[2]):
        k += 1
        m = 8
        y0, x0 = max(0, y0 - m), max(0, x0 - m)
        y1, x1 = min(alto - 1, y1 + m), min(a.shape[1] - 1, x1 + m)
        pieza = rgba[y0:y1 + 1, x0:x1 + 1].copy()
        pieza[..., 3][lab[y0:y1 + 1, x0:x1 + 1] != i] = 0
        p = os.path.join(out, f'{pref}-{k}.png')
        Image.fromarray(pieza, 'RGBA').save(p)
        print(p, f'{x1 - x0 + 1}x{y1 - y0 + 1}', 'en', (int(x0), int(y0)))
print('piezas:', k, 'manchas basura borradas:', n - len(grandes), 'px basura:', int(basura.sum()))
