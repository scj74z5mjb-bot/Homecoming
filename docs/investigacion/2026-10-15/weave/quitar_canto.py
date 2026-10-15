# Quita el canto gris que el modelo de imagen dibuja en el borde de un sticker ya recortado:
# corre el contorno 6 px hacia adentro (achica el alfa), sin pintar nada. Uso: quitar_canto.py entrada.png salida.png [px]
import sys
import numpy as np
from PIL import Image, ImageFilter
src, dst = sys.argv[1], sys.argv[2]
px = int(sys.argv[3]) if len(sys.argv) > 3 else 6
im = Image.open(src).convert('RGBA')
a = np.asarray(im).copy()
alfa = Image.fromarray(a[..., 3]).filter(ImageFilter.MinFilter(2 * px + 1))
a[..., 3] = np.asarray(alfa)
opaco_antes = (np.asarray(im)[..., 3] > 128).sum()
opaco_despues = (a[..., 3] > 128).sum()
assert 0.9 < opaco_despues / opaco_antes < 1.0, 'el recorte del canto quitó demasiado o nada'
Image.fromarray(a, 'RGBA').save(dst)
print(dst, 'opaco antes', int(opaco_antes), 'después', int(opaco_despues))
