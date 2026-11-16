# Láminas de los íconos rehechos sin crema y de los seis nuevos (13 nov 2026). Solo pega las piezas recortadas sobre un fondo y escribe los nombres: no dibuja ni retoca.
# Uso: python3 -I lamina.py
from PIL import Image, ImageDraw, ImageFont
O = '/mnt/project-files/diseno/v8-piloto/tanda4/objetos-weave/'
FP = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; FS = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
NOCHE, DIA, CREMA, TINTA, INDIGO = (14, 19, 40), (48, 77, 181), (246, 241, 231), (37, 43, 58), (48, 77, 181)
VIEJO = {'llave': 'plano', 'reloj': 'plano', 'casita': 'plano', 'calendario': 'iconos/tiempo', 'reloj-de-arena': 'iconos/tiempo', 'domino': 'iconos/tiempo',
         'recibo': 'iconos/plata', 'sobre': 'iconos/plata', 'lampara': 'iconos/casa', 'ventana': 'iconos/casa', 'taza': 'iconos/casa', 'tendedero': 'iconos/casa',
         'sombrilla': 'iconos/tiempo', 'balanza': 'iconos/tiempo', 'mapa': 'iconos/camino', 'paracaidas': 'iconos/camino', 'eslabon': 'iconos/camino', 'colchon': 'iconos/camino'}
H = [('clara-1', [('llave', 'Llave'), ('reloj', 'Reloj'), ('casita', 'Casita'), ('calendario', 'Calendario'), ('reloj-de-arena', 'Reloj de arena'), ('domino', 'Dominó')]),
     ('clara-2', [('recibo', 'Recibo'), ('sobre', 'Sobre'), ('lampara', 'Lámpara'), ('ventana', 'Ventana'), ('taza', 'Taza'), ('tendedero', 'Tendedero')]),
     ('clara-3', [('sombrilla', 'Sombrilla'), ('balanza', 'Balanza'), ('mapa', 'Mapa'), ('paracaidas', 'Paracaídas'), ('eslabon', 'Eslabón roto'), ('colchon', 'Colchón')])]
NUEVOS = [('chorreador', 'Chorreador'), ('cuadro', 'Cuadro'), ('perrita', 'Perrita'), ('avioncito', 'Avioncito de billete'), ('bolsa', 'Bolsa del súper'), ('mano', 'Mano con moneda')]
def centro(d, x, y, w, txt, fnt, col):
    l, t, r, b = d.textbbox((0, 0), txt, font=fnt); d.text((x + (w - (r - l)) / 2 - l, y - t), txt, font=fnt, fill=col)
def pieza(c, n, caja):
    im = Image.open(f'{O}{c}/{n}.png').convert('RGBA'); im.thumbnail((caja, caja), Image.LANCZOS); return im
def panel(rot, colbanda, fondo, letra, items, W=430, cols=2, caja=150, pie=44, cab=92):
    celda = W // cols; filas = -(-len(items) // cols); baja = 10 if celda < 200 else 0   # en celdas chicas el nombre baja 10 px: quedan 8 px o más en el teléfono
    L = Image.new('RGBA', (W, cab + filas * (celda + pie - 30) + 40), fondo + (255,)); d = ImageDraw.Draw(L)
    d.rectangle([0, 0, W, cab], fill=colbanda); centro(d, 0, 26, W, rot, ImageFont.truetype(FP, 40 if len(rot) < 14 else 30), CREMA)
    for k, (carp, n, nom) in enumerate(items):
        p = pieza(carp, n, caja); x0 = (k % cols) * celda; y0 = cab + (k // cols) * (celda + pie - 30) + 6
        L.alpha_composite(p, (x0 + (celda - p.width) // 2, y0 + 10 + (celda - 30 - p.height) // 2))
        centro(d, x0, y0 + celda - 14 + baja, celda, nom, ImageFont.truetype(FS, (24 if len(nom) < 15 else 20) if celda > 200 else (19 if len(nom) < 13 else 16)), letra)
    return L
def junta(sal, *ps, g=20):
    Wt = sum(p.width for p in ps) + g * (len(ps) - 1); Ht = max(p.height for p in ps); c = Image.new('RGB', (Wt, Ht), (255, 255, 255)); x = 0
    for p in ps: c.paste(p.convert('RGB'), (x, 0)); x += p.width + g
    c.save(sal); print(sal, c.size)
for i, (h, its) in enumerate(H):
    junta(f'c-{i+1}-{h}.png', panel('Antes', TINTA, CREMA, TINTA, [(VIEJO[n], n, nom) for n, nom in its]), panel('Después', INDIGO, CREMA, TINTA, [(f'claros/{h}', n, nom) for n, nom in its]))
nv = [('claros/nuevos', n, nom) for n, nom in NUEVOS]
junta('c-4-nuevos.png', panel('En hoja clara', INDIGO, CREMA, TINTA, nv), panel('En hoja oscura', INDIGO, NOCHE, CREMA, nv))
tres = nv[:3]
junta('c-5-tres.png', panel('Los tres que pediste', INDIGO, CREMA, TINTA, tres, W=880, cols=3, caja=196, pie=48))
junta('c-8-nuevos-dia.png', panel('Los seis nuevos, de día', INDIGO, DIA, CREMA, nv, W=880, cols=6, caja=104, pie=54))
todos = [(f'claros/{h}', n, nom) for h, its in H for n, nom in its]
junta('c-6-oscuro.png', panel('Rehechos, de noche', INDIGO, NOCHE, CREMA, todos, cols=3, caja=104, pie=54), panel('Rehechos, de día', INDIGO, DIA, CREMA, todos, cols=3, caja=104, pie=54))
viejos = [(VIEJO[n], n, nom) for h, its in H for n, nom in its]
junta('c-7-noche-antes-despues.png', panel('Antes, de noche', TINTA, NOCHE, CREMA, viejos, cols=3, caja=104, pie=54), panel('Después, de noche', INDIGO, NOCHE, CREMA, todos, cols=3, caja=104, pie=54))
