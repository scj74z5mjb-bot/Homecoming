# Encuadra un arte chico ya con fondo transparente: recorta a lo dibujado y lo centra en 1200x900
# (el tamaño de las de hoy), ocupando como mucho el 88 % del ancho o del alto. Solo recorta y escala; no dibuja.
# Uso: python3 -I encuadrar.py entrada.png salida.png
import sys
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGBA')
a = im.getchannel('A').point(lambda v: 255 if v > 24 else 0)
bb = a.getbbox()
assert bb, 'sin dibujo'
im = im.crop(bb)
W, H, F = 1200, 900, 0.88
s = min(W * F / im.width, H * F / im.height)
im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
out.alpha_composite(im, ((W - im.width) // 2, (H - im.height) // 2))
out.save(dst)
print(dst, bb, im.size)
