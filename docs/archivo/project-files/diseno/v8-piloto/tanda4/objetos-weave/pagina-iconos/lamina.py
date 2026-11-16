# Láminas con nombre de los 30 íconos planos (13 nov 2026). Solo pega las piezas recortadas sobre un fondo y escribe los nombres: no dibuja ni retoca.
# Uso: python3 -I lamina.py
from PIL import Image, ImageDraw, ImageFont
O = '/mnt/project-files/diseno/v8-piloto/tanda4/objetos-weave/'
FP = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; FS = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
NOCHE, DIA, CREMA, BARRA = (14, 19, 40), (48, 77, 181), (246, 241, 231), (37, 43, 58)
G = [
 ('Los seis primeros', 'plano', [('puerta', 'Puerta'), ('llave', 'Llave'), ('reloj', 'Reloj'), ('moneda', 'Moneda'), ('chanchito', 'Chanchito'), ('casita', 'Casita')]),
 ('Plata', 'iconos/plata', [('billetera', 'Billetera'), ('tarjetas', 'Tarjetas'), ('recibo', 'Recibo'), ('calculadora', 'Calculadora'), ('sobre', 'Sobre'), ('tarrito', 'Tarrito')]),
 ('Casa', 'iconos/casa', [('lampara', 'Lámpara'), ('ventana', 'Ventana'), ('mecedora', 'Mecedora'), ('planta', 'Planta'), ('taza', 'Taza de café'), ('tendedero', 'Tendedero')]),
 ('Tiempo', 'iconos/tiempo', [('calendario', 'Calendario'), ('reloj-de-arena', 'Reloj de arena'), ('sol', 'Sol saliendo'), ('sombrilla', 'Sombrilla'), ('balanza', 'Balanza'), ('domino', 'Dominó')]),
 ('Camino', 'iconos/camino', [('puerta-entreabierta', 'Puerta entreabierta'), ('mapa', 'Mapa'), ('alas', 'Alas'), ('paracaidas', 'Moneda en paracaídas'), ('eslabon', 'Eslabón roto'), ('colchon', 'Colchón')]),
]
def centro(d, x, y, w, txt, fnt, col):
    l, t, r, b = d.textbbox((0, 0), txt, font=fnt); d.text((x + (w - (r - l)) / 2 - l, y - t), txt, font=fnt, fill=col)
def pieza(c, n, caja):
    im = Image.open(f'{O}{c}/{n}.png').convert('RGBA'); im.thumbnail((caja, caja), Image.LANCZOS); return im
def grupo(i, titulo, carpeta, piezas):
    W, cab, celda, caja, pie = 880, 104, 293, 204, 56
    L = Image.new('RGBA', (W, cab + 2 * (celda + pie) + 16), NOCHE + (255,)); d = ImageDraw.Draw(L)
    d.rectangle([0, 0, W, cab], fill=BARRA); centro(d, 0, 32, W, titulo, ImageFont.truetype(FP, 48), CREMA)
    for k, (n, rot) in enumerate(piezas):
        p = pieza(carpeta, n, caja); x0 = (k % 3) * celda; y0 = cab + (k // 3) * (celda + pie)
        L.alpha_composite(p, (x0 + (celda - p.width) // 2, y0 + (celda - p.height) // 2 + 6))
        f = ImageFont.truetype(FS, 28 if len(rot) < 17 else 24); centro(d, x0, y0 + celda + 4, celda, rot, f, CREMA)
    s = f'i-{i}-{carpeta.split("/")[-1]}.png'; L.convert('RGB').save(s); print(s, L.size)
def todos(fondo, rot, sal):
    W, cab, celda, caja = 880, 104, 146, 112
    L = Image.new('RGBA', (W, cab + 5 * celda + 20), fondo + (255,)); d = ImageDraw.Draw(L)
    d.rectangle([0, 0, W, cab], fill=BARRA); centro(d, 0, 32, W, rot, ImageFont.truetype(FP, 44), CREMA)
    for r, (_, carpeta, piezas) in enumerate(G):
        for k, (n, _) in enumerate(piezas):
            p = pieza(carpeta, n, caja); L.alpha_composite(p, (2 + k * celda + (celda - p.width) // 2, cab + 10 + r * celda + (celda - p.height) // 2))
    L.convert('RGB').save(sal); print(sal, L.size)
for i, g in enumerate(G): grupo(i + 1, *g)
todos(DIA, 'Los 30, sobre el índigo de día', 'i-6-dia.png'); todos(CREMA, 'Los 30, sobre crema', 'i-7-crema.png')
