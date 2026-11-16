# Arma las láminas con nombre de la ronda plana (13 nov 2026). Solo pega las piezas recortadas sobre un fondo y escribe el nombre: no dibuja ni retoca.
# Uso: python3 -I lamina.py
from PIL import Image, ImageDraw, ImageFont
O = '/mnt/project-files/diseno/v8-piloto/tanda4/objetos-weave/'
N = ['puerta', 'llave', 'reloj', 'moneda', 'chanchito', 'casita']
FP = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
NOCHE, DIA, CREMA, BARRA = (14, 19, 40), (48, 77, 181), (246, 241, 231), (37, 43, 58)
f = lambda s: ImageFont.truetype(FP, s)
def pieza(j, n, caja):
    im = Image.open(f'{O}{j}/{n}.png').convert('RGBA'); im.thumbnail((caja, caja), Image.LANCZOS); return im
def centro(d, xy, w, txt, fnt, col):
    l, t, r, b = d.textbbox((0, 0), txt, font=fnt); d.text((xy[0] + (w - (r - l)) / 2 - l, xy[1] - t), txt, font=fnt, fill=col)
def juego(j, nombre, sal):
    W, cab, sub, celda, caja = 880, 112, 72, 293, 216
    alto = cab + 2 * (sub + 2 * celda + 24)
    L = Image.new('RGBA', (W, alto), NOCHE + (255,)); d = ImageDraw.Draw(L)
    d.rectangle([0, 0, W, cab], fill=BARRA); centro(d, (0, 34), W, nombre, f(52), CREMA)
    y = cab
    for fondo, rot in [(NOCHE, 'De noche'), (DIA, 'De día')]:
        d.rectangle([0, y, W, y + sub + 2 * celda + 24], fill=fondo); centro(d, (0, y + 24), W, rot, f(32), CREMA)
        for i, n in enumerate(N):
            p = pieza(j, n, caja); cx = (i % 3) * celda + (celda - p.width) // 2; cy = y + sub + (i // 3) * celda + (celda - p.height) // 2
            L.alpha_composite(p, (cx, cy))
        y += sub + 2 * celda + 24
    L.convert('RGB').save(sal); print(sal, L.size)
def comparar(sal):
    cols = [('suave', ['Juego suave', '(el que escogiste)']), ('plano', ['Juego plano', '']), ('plano-capa', ['Juego plano', 'con una capa'])]
    W, cab, fila, caja = 880, 124, 236, 188; cw = W // 3
    L = Image.new('RGBA', (W, cab + fila * 6 + 16), NOCHE + (255,)); d = ImageDraw.Draw(L)
    d.rectangle([0, 0, W, cab], fill=BARRA)
    for c, (j, rot) in enumerate(cols):
        centro(d, (c * cw, 26), cw, rot[0], f(34), CREMA)
        if rot[1]: centro(d, (c * cw, 74), cw, rot[1], f(26 if rot[1].startswith('(') else 34), CREMA)
        if c: d.rectangle([c * cw - 1, 0, c * cw + 1, L.height], fill=(60, 68, 96))
        for i, n in enumerate(N):
            p = pieza(j, n, caja); L.alpha_composite(p, (c * cw + (cw - p.width) // 2, cab + i * fila + (fila - p.height) // 2 + 8))
    L.convert('RGB').save(sal); print(sal, L.size)
comparar('p-0-comparar.png'); juego('plano', 'Juego plano', 'p-1-plano.png'); juego('plano-capa', 'Juego plano con una capa', 'p-2-capa.png')
