# Láminas de los seis íconos suaves rehechos, los dos chorreadores, las piezas grandes y el juego completo (13 nov 2026). Solo pega las piezas recortadas sobre un fondo y escribe los nombres: no dibuja ni retoca.
# Uso: python3 -I lamina2.py
from PIL import Image, ImageDraw, ImageFont
O = '/mnt/project-files/diseno/v8-piloto/tanda4/objetos-weave/'
FP = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; FS = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
NOCHE, DIA, CREMA, TINTA, INDIGO = (14, 19, 40), (48, 77, 181), (246, 241, 231), (37, 43, 58), (48, 77, 181)
def centro(d, x, y, w, txt, fnt, col):
    l, t, r, b = d.textbbox((0, 0), txt, font=fnt); d.text((x + (w - (r - l)) / 2 - l, y - t), txt, font=fnt, fill=col)
def pieza(c, n, caja):
    im = Image.open(f'{O}{c}/{n}.png').convert('RGBA'); im.thumbnail((caja, caja), Image.LANCZOS); return im
def panel(rot, colbanda, fondo, letra, items, W=430, cols=2, caja=150, pie=44, cab=92, fnom=None):
    celda = W // cols; filas = -(-len(items) // cols); baja = 10 if celda < 200 else 0
    L = Image.new('RGBA', (W, cab + filas * (celda + pie - 30) + 40), fondo + (255,)); d = ImageDraw.Draw(L)
    d.rectangle([0, 0, W, cab], fill=colbanda); centro(d, 0, 26, W, rot, ImageFont.truetype(FP, 40 if len(rot) < 14 else (30 if len(rot) < 22 else 26)), CREMA)
    for k, (carp, n, nom) in enumerate(items):
        p = pieza(carp, n, caja); x0 = (k % cols) * celda; y0 = cab + (k // cols) * (celda + pie - 30) + 6
        L.alpha_composite(p, (x0 + (celda - p.width) // 2, y0 + 10 + (celda - 30 - p.height) // 2))
        centro(d, x0, y0 + celda - 14 + baja, celda, nom, ImageFont.truetype(FS, (fnom(nom) if callable(fnom) else fnom) or ((24 if len(nom) < 15 else 20) if celda > 200 else (19 if len(nom) < 13 else 16))), letra)
    return L
def junta(sal, *ps, g=20):
    Wt = sum(p.width for p in ps) + g * (len(ps) - 1); Ht = max(p.height for p in ps); c = Image.new('RGB', (Wt, Ht), (255, 255, 255)); x = 0
    for p in ps: c.paste(p.convert('RGB'), (x, 0)); x += p.width + g
    c.save(sal); print(sal, c.size)
CINCO = [('planta', 'Planta', 'iconos/casa'), ('tarjetas', 'Tarjetas', 'iconos/plata'), ('calculadora', 'Calculadora', 'iconos/plata'), ('tarrito', 'Tarrito', 'iconos/plata'), ('chanchito', 'Chanchito', 'plano')]
junta('c-9-suaves.png', panel('Antes', TINTA, CREMA, TINTA, [(v, n, nom) for n, nom, v in CINCO]), panel('Después', INDIGO, CREMA, TINTA, [('claros/suaves', n, nom) for n, nom, v in CINCO]))
junta('c-10-chorreador.png', panel('Primer chorreador', TINTA, CREMA, TINTA, [('claros/nuevos', 'chorreador', 'Sobre crema')], cols=1, caja=300, pie=48), panel('Segundo chorreador', INDIGO, CREMA, TINTA, [('claros/suaves', 'chorreador-2', 'Sobre crema')], cols=1, caja=300, pie=48))
junta('c-11-chorreador-noche.png', panel('Primer chorreador', TINTA, NOCHE, CREMA, [('claros/nuevos', 'chorreador', 'De noche')], cols=1, caja=300, pie=48), panel('Segundo chorreador', INDIGO, NOCHE, CREMA, [('claros/suaves', 'chorreador-2', 'De noche')], cols=1, caja=300, pie=48))
junta('c-14-grandes.png', panel('Casita grande', INDIGO, NOCHE, CREMA, [('claros/grandes', 'casita-grande', 'Igual a la chica')], cols=1, caja=330, pie=48, fnom=24), panel('Puerta grande', TINTA, NOCHE, CREMA, [('claros/grandes', 'puerta-grande', 'Salió cerrada')], cols=1, caja=330, pie=48))
JUEGO = [('puerta', 'Puerta'), ('puerta-entreabierta', 'Puerta entreabierta'), ('casita', 'Casita'), ('llave', 'Llave'), ('ventana', 'Ventana'), ('lampara', 'Lámpara'), ('mecedora', 'Mecedora'), ('planta', 'Planta'), ('taza', 'Taza'), ('chorreador', 'Chorreador'), ('tendedero', 'Tendedero'), ('colchon', 'Colchón'), ('cuadro', 'Cuadro'), ('perrita', 'Perrita'),
         ('moneda', 'Moneda'), ('billetera', 'Billetera'), ('tarjetas', 'Tarjetas'), ('recibo', 'Recibo'), ('calculadora', 'Calculadora'), ('sobre', 'Sobre'), ('tarrito', 'Tarrito'), ('chanchito', 'Chanchito'), ('mano', 'Mano con moneda'), ('bolsa', 'Bolsa del súper'), ('avioncito', 'Avioncito'),
         ('reloj', 'Reloj'), ('calendario', 'Calendario'), ('reloj-de-arena', 'Reloj de arena'), ('sol', 'Sol'), ('sombrilla', 'Sombrilla'), ('balanza', 'Balanza'), ('domino', 'Dominó'), ('mapa', 'Mapa'), ('paracaidas', 'Paracaídas'), ('eslabon', 'Eslabón roto')]
assert len(JUEGO) == 35 and len(set(n for n, _ in JUEGO)) == 35
jg = [('juego-v8', n, nom) for n, nom in JUEGO]
junta('c-12-juego-crema.png', panel('Los 35, en hoja clara', INDIGO, CREMA, TINTA, jg, W=880, cols=3, caja=190, pie=56, fnom=lambda n: 28 if len(n) < 13 else (24 if len(n) < 16 else 21)))
junta('c-13-juego-noche.png', panel('Los 35, en hoja oscura', INDIGO, NOCHE, CREMA, jg, W=880, cols=3, caja=190, pie=56, fnom=lambda n: 28 if len(n) < 13 else (24 if len(n) < 16 else 21)))
