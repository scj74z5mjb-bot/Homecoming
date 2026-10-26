# Quita el fondo blanco de un arte generado (lo vuelve transparente), como en las ilustraciones aprobadas.
# Solo enmascara: llena desde los bordes los píxeles casi blancos que tocan el borde; no dibuja nada.
# Uso: python3 -I fondo_transparente.py entrada.png salida.png
import sys
import numpy as np
from PIL import Image
from scipy import ndimage
src, dst = sys.argv[1], sys.argv[2]
a = np.asarray(Image.open(src).convert('RGBA')).copy()
rgb = a[..., :3].astype(int)
blanco = (rgb.min(-1) > 222) & ((rgb.max(-1) - rgb.min(-1)) < 30)   # blanco o papel #F6F1E7
lab, _ = ndimage.label(blanco)
borde = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
fondo = np.isin(lab, borde[borde > 0])
# Líneas claras del dibujo pegadas al fondo (p. ej. el borde crema de la ventana) no son fondo:
# lo que una apertura de 6 px quita y forma una tira larga y delgada vuelve a ser opaco.
abierto = ndimage.binary_opening(fondo, iterations=6)
delgado, k = ndimage.label(fondo & ~abierto)
devuelto = 0
for i, (ys, xs) in enumerate(ndimage.find_objects(delgado), 1):
    alto, ancho = ys.stop - ys.start, xs.stop - xs.start
    m = delgado[ys, xs] == i
    if max(alto, ancho) >= 40 and m.sum() / max(alto, ancho) <= 12:   # grosor medio ≤ 12 px: es una línea
        fondo[ys, xs][m] = False; devuelto += int(m.sum())
print('líneas devueltas al dibujo:', devuelto, 'px')
# borde suave: 1 px de transición según qué tan blanco es
cerca = ndimage.binary_dilation(fondo, iterations=1) & ~fondo
alfa = np.where(fondo, 0, 255).astype(float)
claro = (rgb.min(-1) - 200).clip(0, 55) / 55.0
alfa[cerca] = 255 * (1 - 0.6 * claro[cerca])
a[..., 3] = alfa.round().astype('uint8')
# Sin halo: el píxel del borde toma el color del dibujo más cercano (no el blanco del fondo), así sobre la
# tarjeta oscura de noche no queda un pelito claro alrededor. Solo cambia el color de esos píxeles del borde.
_, (iy, ix) = ndimage.distance_transform_edt(fondo | cerca, return_indices=True)
a[..., :3][cerca] = a[..., :3][iy[cerca], ix[cerca]]
Image.fromarray(a, 'RGBA').save(dst)
print(dst, 'fondo transparente:', round(float(fondo.mean()) * 100, 1), '%')
