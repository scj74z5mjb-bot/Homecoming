# Lámina de la puerta abierta nueva (forma de la puerta original) en dos colores, sobre tres fondos, y al lado de la puerta original. Solo pega las piezas: no dibuja ni retoca.
# Uso: python3 -I lamina-puertas.py
from PIL import Image, ImageDraw, ImageFont
O = '/mnt/project-files/diseno/v8-piloto/tanda4/objetos-weave/'
FP = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; FS = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
NOCHE, DIA, CREMA, TINTA, INDIGO = (14, 19, 40), (48, 77, 181), (246, 241, 231), (37, 43, 58), (48, 77, 181)
def centro(d, x, y, w, txt, fnt, col):
    l, t, r, b = d.textbbox((0, 0), txt, font=fnt); d.text((x + (w - (r - l)) / 2 - l, y - t), txt, font=fnt, fill=col)
def panel(rot, colbanda, filas, W=430, alto=300, cab=92):
    # filas: [(ruta, fondo, letra, nombre)]
    H = cab + len(filas) * (alto + 64); L = Image.new('RGBA', (W, H), CREMA + (255,)); d = ImageDraw.Draw(L)
    d.rectangle([0, 0, W, cab], fill=colbanda); centro(d, 0, 26, W, rot, ImageFont.truetype(FP, 34), CREMA)
    for k, (ruta, fondo, letra, nom) in enumerate(filas):
        y0 = cab + k * (alto + 64); d.rectangle([0, y0, W, y0 + alto + 64], fill=fondo)
        p = Image.open(ruta).convert('RGBA'); p.thumbnail((W - 60, alto - 40), Image.LANCZOS)
        L.alpha_composite(p, ((W - p.width) // 2, y0 + 24 + (alto - 40 - p.height) // 2))
        centro(d, 0, y0 + alto + 8, W, nom, ImageFont.truetype(FS, 24), letra)
    return L
def junta(sal, *ps, g=20):
    Wt = sum(p.width for p in ps) + g * (len(ps) - 1); Ht = max(p.height for p in ps); c = Image.new('RGB', (Wt, Ht), (255, 255, 255)); x = 0
    for p in ps: c.paste(p.convert('RGB'), (x, 0)); x += p.width + g
    c.save(sal); print(sal, c.size)
A = O + 'claros/puertas/puerta-abierta-albaricoque.png'; I = O + 'claros/puertas/puerta-abierta-indigo.png'
F = [(CREMA, TINTA, 'En hoja clara'), (NOCHE, CREMA, 'De noche'), (DIA, CREMA, 'Sobre el índigo de día')]
junta('p-1-dos-colores.png', panel('Hoja albaricoque', INDIGO, [(A, f, l, n) for f, l, n in F]), panel('Hoja índigo', INDIGO, [(I, f, l, n) for f, l, n in F]))
junta('p-2-antes-despues.png', panel('La de antes', TINTA, [('/home/user/Homecoming/arte/aprobadas/1-nuevas-11-dia/door-day.png', CREMA, TINTA, 'Dibujo de tinta')], alto=420), panel('La nueva', INDIGO, [(A, CREMA, TINTA, 'Plana, de Weave')], alto=420))
