# Saca la colita de la perrita (VIVA-17) de la edición de Weave de la escena de día y la deja como pieza aparte.
# Código que recorta y ajusta color, no dibuja (regla 8): la cola la dibujó el modelo de imagen sobre la misma escena.
# Entradas: la escena con perro (la de la Q), la misma sin perro, y la edición con cola (2400 × 1792 las tres).
# Salida: cola-{dia,noche}.png (2400 de escala, recortada) y cola-{dia,noche}.json (caja en la escena de 2400 y el pivote, donde la cola sale del cuerpo).
# Uso: python3 -I cola_pieza.py dia|noche edicion.png carpeta-salida
import sys, os, json
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
MODO, ED, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
WP = '/mnt/project-files/diseno/weave-prueba/'   # las escenas de la Q (casa-weave/barrio/armar_capas.py), con perro y sin perro
ESC, VAC = {'dia': (WP + 'casa-nueva-ronda4-nano-edit.png', WP + 'casa-vacia-dia-nano.png'),
            'noche': (WP + 'casa-nueva-noche-nano.png', WP + 'casa-vacia-noche-nano.png')}[MODO]
lee = lambda f: np.asarray(Image.open(f).convert('RGB')).astype(float)
a, o, v = lee(ED), lee(ESC), lee(VAC)
# la perrita de la escena, igual que armar_capas.py del 14 oct (sin el último ensanche)
d0 = np.abs(o - v).sum(2); box = np.zeros(d0.shape, bool); box[1060:1320, 1050:1330] = True
mi = Image.fromarray(((d0 > 60) & box).astype('uint8') * 255)
for f in (ImageFilter.MinFilter(9), ImageFilter.MaxFilter(9), ImageFilter.MaxFilter(21), ImageFilter.MinFilter(21)): mi = mi.filter(f)
perro = np.asarray(mi) > 0
# la cola: lo que cambió, fuera de la perrita, abajo a la izquierda de ella
d = np.abs(a - o).sum(2)
R = np.zeros(d.shape, bool); R[1150:1360, 1040:1220] = True
m = ndimage.binary_opening((d > 90) & R & ~perro, iterations=1)
# donde la cola tapa una raya de tinta del escalón, la diferencia es chica (tinta sobre tinta) y la cola queda partida: se cierra antes
m = ndimage.binary_closing(m, iterations=4) & R & ~perro
lab, n = ndimage.label(m); sz = ndimage.sum(m, lab, range(1, n + 1)); cola = lab == 1 + int(np.argmax(sz))
cola = ndimage.binary_fill_holes(cola)
# borde suave: alfa por cuánto se aparta del fondo de la escena, en un anillo de 2 px alrededor
anillo = ndimage.binary_dilation(cola, iterations=2) & ~perro & R
alfa = np.where(cola, 1.0, np.clip((d - 25) / 110, 0, 1) * anillo)
# color: la edición sale un poco más clara; se lleva a la perrita original con una recta por canal (percentiles 5 y 95 de su pelo)
ap, op = a[perro], o[perro]
col = a.copy()
for c in range(3):
    p5a, p95a = np.percentile(ap[:, c], [5, 95]); p5o, p95o = np.percentile(op[:, c], [5, 95])
    col[..., c] = (a[..., c] - p5a) * (p95o - p5o) / (p95a - p5a) + p5o
# en el borde, quita el fondo mezclado (el escalón de la escena) para que no quede un halo claro
al = alfa[..., None]
col = np.where(al > .05, (col - (1 - al) * o) / np.maximum(al, .05), col)
ys, xs = np.where(alfa > 0); x0, y0, x1, y1 = xs.min() - 2, ys.min() - 2, xs.max() + 3, ys.max() + 3
rgba = np.dstack([col.clip(0, 255), alfa * 255])[y0:y1, x0:x1].astype(np.uint8)
os.makedirs(OUT, exist_ok=True); Image.fromarray(rgba, 'RGBA').save(f'{OUT}/cola-{MODO}.png', optimize=True)
# pivote: donde la cola toca el cuerpo (el borde de la perrita junto a la cola)
toca = cola & ndimage.binary_dilation(perro, iterations=2)
ty, tx = np.where(toca)
piv = [round(float(tx.mean()), 1), round(float(ty.mean()), 1)]
json.dump({'caja': [int(x0), int(y0), int(x1), int(y1)], 'pivote': piv, 'px': int(cola.sum()), 'fuente': os.path.basename(ED)}, open(f'{OUT}/cola-{MODO}.json', 'w'), indent=1)
print('caja', [x0, y0, x1, y1], 'pivote', piv, 'px', int(cola.sum()))
