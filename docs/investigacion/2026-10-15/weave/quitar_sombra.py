# Quita la sombra que el modelo deja afuera del sticker (bajo una esquina levantada): todo lo que queda
# a más de 3 px de la parte opaca pasa a transparente. No pinta nada. Uso: quitar_sombra.py entrada.png salida.png
import sys
import numpy as np
from PIL import Image, ImageFilter
src, dst = sys.argv[1], sys.argv[2]
a = np.asarray(Image.open(src).convert('RGBA')).copy()
solido = Image.fromarray(((a[..., 3] > 200) * 255).astype('uint8')).filter(ImageFilter.MaxFilter(7))
fuera = np.asarray(solido) == 0
quitados = int((fuera & (a[..., 3] > 8)).sum())
a[..., 3][fuera] = 0
assert quitados < 0.01 * a.shape[0] * a.shape[1], 'quitó demasiado: revisar'
Image.fromarray(a, 'RGBA').save(dst)
print(dst, 'píxeles quitados', quitados)
