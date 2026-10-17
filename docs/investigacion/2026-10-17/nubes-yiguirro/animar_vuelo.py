# Muestra animada: el yigüirro cruza el cielo de la calle aleteando con los cuadros 1 a 4 de la hoja de vuelo
# (código que integra y mueve el arte generado, no dibuja). Uso: python3 -I animar_vuelo.py base.png piezas salida.gif
# Los cuadros se alinean por la punta del pico: queda en la misma altura en todos.
import sys
import numpy as np
from PIL import Image
base_p, piezas, salida = sys.argv[1], sys.argv[2], sys.argv[3]
base = Image.open(base_p).convert('RGBA')
import os
caja = (500, 120, 1900, 560)
fondo = base.crop(caja)
ancho = int(os.environ.get('ANCHO', 110))
if os.environ.get('PRUEBA'):
    # para chk_vuelo.py: pájaro grande sobre fondo liso, sin nada más que tenga color ocre
    fondo = Image.new('RGBA', (3000, 1400), (200, 220, 255, 255))
cuadros = []
for k in (1, 2, 3, 4):
    p = Image.open(f'{piezas}/yig-vuelo-{k}.png')
    q = np.asarray(p).astype(int)
    # punta del pico: el píxel ocre más a la derecha (la columna más a la derecha a veces es la punta del ala)
    ocre = (q[..., 0] > 170) & (q[..., 1] > 120) & (q[..., 2] < 100) & (q[..., 3] > 128)
    ys, xs = np.nonzero(ocre)
    xp = xs.max()
    yp = int(ys[xs >= xp - 3].mean())
    cuadros.append((p, xp, yp))
# misma escala para todos: el cuerpo mide parecido; escala por el ancho del cuadro 1
esc = ancho / cuadros[0][0].width
orden = [0, 1, 2, 1, 0, 3, 3]  # arriba, medio, abajo, medio, arriba, planeo, planeo
frames = []
n = 48
for i in range(n):
    c = cuadros[orden[i % len(orden)]]
    p = c[0].resize((round(c[0].width * esc), round(c[0].height * esc)), Image.LANCZOS)
    x = -120 + i * (fondo.width + 160) / n
    y = (700 if os.environ.get('PRUEBA') else 300) - 50 * np.sin(i / n * np.pi) + (6 if orden[i % len(orden)] == 3 else 0)
    f = fondo.copy()
    f.alpha_composite(p, (round(x - c[1] * esc), round(y - c[2] * esc)))
    frames.append(f.convert('RGB').quantize(colors=200, method=Image.Quantize.MEDIANCUT))
frames[0].save(salida, save_all=True, append_images=frames[1:], duration=70, loop=0, optimize=True)
print(salida, len(frames), 'cuadros')
