# Recorta el fondo verde #00FF00 de una imagen generada (código que integra, no dibuja).
# Uso: python3 -I recortar_verde.py entrada_verde.png salida.png
# 1) alfa según cuánto más verde que rojo y azul es el píxel (20 → opaco, 160 → transparente);
# 2) quita el verde a TODOS los píxeles (g ≤ max(r, b)): la paleta del arte no tiene ningún color con g > max(r, b);
#    NO sirve para imágenes con vegetación verde (la escena del barrio);
# 3) borra las islas sueltas: lo visible que no está pegado al dibujo principal.
# Revisión del 15 oct: la versión anterior solo quitaba el verde a los semitransparentes y dejaba un anillo verde menta opaco.
import sys
import numpy as np
from PIL import Image, ImageDraw
src, dst = sys.argv[1], sys.argv[2]
a = np.asarray(Image.open(src).convert('RGB')).astype(float)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
mx = np.maximum(r, b)
verdor = g - mx
alfa = np.clip(1 - (verdor - 20) / (160 - 20), 0, 1)
g = np.minimum(g, mx)
al8 = (alfa * 255).round().astype('uint8')
m = Image.fromarray(((al8 > 8) * 255).astype('uint8')).copy()
ys, xs = np.nonzero(al8 > 250)
i = np.argmin((xs - m.width / 2) ** 2 + (ys - m.height / 2) ** 2)
ImageDraw.floodfill(m, (int(xs[i]), int(ys[i])), 100)
islas = np.asarray(m) == 255
al8[islas] = 0
out = np.dstack([r, g, b, al8]).round().astype('uint8')
Image.fromarray(out, 'RGBA').save(dst)
assert (al8 == 0).mean() < 0.7, 'quedó casi todo transparente: el recorte falló'
print(dst, 'islas borradas:', int(islas.sum()), 'transparente:', round((al8 == 0).mean() * 100, 1), '%')
