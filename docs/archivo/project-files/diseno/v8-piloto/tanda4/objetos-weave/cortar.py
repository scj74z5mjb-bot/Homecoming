# Corta los dos juegos de objetos de Weave (13 nov 2026) en seis piezas con fondo transparente y las achica a 480 px. No dibuja nada
# (regla 8). «suave» = GPT Image 2.6 (ya viene transparente). «brillo» = Nano Banana 2.1 (viene sobre verde puro; se quita el verde).
# «plano» y «plano-capa» = ronda plana, GPT Image 2.6.
# Uso: python3 -I cortar.py   (dentro de tanda4/objetos-weave/)
import numpy as np
from PIL import Image
NOMBRES = [['puerta', 'llave', 'reloj'], ['moneda', 'chanchito', 'casita']]
def sin_verde(im):
    a = np.asarray(im.convert('RGB')).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    sobra = np.clip(g - np.maximum(r, b), 0, 255)            # cuánto verde de fondo trae el píxel
    alfa = np.clip(1 - sobra / 200.0, 0, 1)                  # fondo (0,255,0) -> 0; pieza -> 1
    alfa = np.where(alfa < 0.06, 0, alfa)
    aa = np.maximum(alfa, 1e-3)[..., None]
    fondo = np.array([0, 255, 0], np.float32)
    fg = np.clip((a - (1 - alfa[..., None]) * fondo) / aa, 0, 255)
    fg[..., 1] = np.minimum(fg[..., 1], np.maximum(fg[..., 0], fg[..., 2]) + 4)   # quita el verde que queda en el borde (cambia el canal verde de esos píxeles)
    return Image.fromarray(np.dstack([fg, alfa[..., None] * 255]).astype(np.uint8), 'RGBA')
def cortar(im, carpeta):
    W, H = im.size; al = np.asarray(im)[..., 3]
    for fi in range(2):
        for co in range(3):
            x0, x1, y0, y1 = co * W // 3, (co + 1) * W // 3, fi * H // 2, (fi + 1) * H // 2
            c = al[y0:y1, x0:x1] > 24; ys, xs = np.where(c)
            bx0, bx1, by0, by1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
            toca = bx0 == 0 or by0 == 0 or bx1 == x1 - x0 or by1 == y1 - y0
            m = 6; pieza = im.crop((x0 + max(bx0 - m, 0), y0 + max(by0 - m, 0), x0 + min(bx1 + m, x1 - x0), y0 + min(by1 + m, y1 - y0)))
            pieza.thumbnail((480, 480), Image.LANCZOS); n = NOMBRES[fi][co]
            # «brillo» se guarda sin pérdida: con webp de calidad 90 volvía a salir un filo verdoso de 1 px en el borde (revisión del 13 nov).
            pieza.save(f'{carpeta}/{n}.png'); pieza.save(f'{carpeta}/{n}.webp', **({'lossless': True, 'method': 6, 'exact': True} if carpeta == 'brillo' else {'quality': 90, 'method': 6}))
            print(carpeta, n, pieza.size, 'TOCA EL BORDE DE SU CELDA' if toca else 'ok')
cortar(Image.open('crudo/juego-gpt-image-26.png').convert('RGBA'), 'suave')
cortar(sin_verde(Image.open('crudo/juego-nano-banana-21.png')), 'brillo')
# Ronda plana (13 nov, 16:39Z): las dos vienen de GPT Image 2.6, ya transparentes.
import os
for crudo, carpeta in [('crudo/juego-plano.png', 'plano'), ('crudo/juego-plano-capa.png', 'plano-capa')]:
    os.makedirs(carpeta, exist_ok=True); cortar(Image.open(crudo).convert('RGBA'), carpeta)
