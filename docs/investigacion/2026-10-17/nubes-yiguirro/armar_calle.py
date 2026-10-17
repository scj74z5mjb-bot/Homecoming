# Arma una muestra de la calle con nubes y yigüirros recortados (código que integra, no dibuja).
# Uso: python3 -I armar_calle.py dia|noche carpeta_piezas salida.png
# Las escenas base son copias de la calle aprobada (día: casa-lado-final.png de 2026-10-14; noche: la versión de noche de la Q).
# Las nubes van DETRÁS de cables, postes y techos: solo se pintan donde la escena es cielo
# (color parecido al del cielo, más las estrellas: manchas chicas sueltas). Los pájaros van encima.
import sys
import numpy as np
from PIL import Image
from scipy import ndimage
modo, piezas, salida = sys.argv[1], sys.argv[2], sys.argv[3]
ESC = {'dia': '/mnt/project-files/diseno/weave-17oct/calle-dia-base.png',
       'noche': '/mnt/project-files/diseno/weave-17oct/calle-noche-base.png'}
esc = Image.open(ESC[modo]).convert('RGB')
a = np.asarray(esc).astype(int)
cielo_c = a[30, 1500]
dist = np.abs(a - cielo_c).sum(2)
# de noche el contorno de tinta se parece al cielo: corte más estricto y 2 px de margen alrededor de lo que no es cielo
cielo = dist < (40 if modo == 'dia' else 15)
# las estrellas (y otras manchas chicas sueltas) cuentan como cielo, para que la nube las tape
otros, n = ndimage.label(~cielo)
areas = ndimage.sum(~cielo, otros, range(1, n + 1))
chicas = np.isin(otros, [i + 1 for i, s in enumerate(areas) if s < 600])
cielo = cielo | chicas
if modo == 'noche':
    cielo = ~ndimage.binary_dilation(~cielo, iterations=2)
# ojo: la luna no está protegida; hoy ninguna nube cae sobre ella
mascara = Image.fromarray((cielo * 255).astype('uint8'))
if modo == 'noche':
    from PIL import ImageFilter
    mascara = mascara.filter(ImageFilter.GaussianBlur(0.8))  # borde suave junto a los cables claros
base = esc.convert('RGBA')
pre = 'nube-dia' if modo == 'dia' else 'nube-noche'

def pieza(nombre, ancho, voltear=False):
    p = Image.open(f'{piezas}/{nombre}.png')
    if voltear:
        p = p.transpose(Image.FLIP_LEFT_RIGHT)
    h = round(p.height * ancho / p.width)
    return p.resize((ancho, h), Image.LANCZOS)

capa = Image.new('RGBA', base.size, (0, 0, 0, 0))
# nubes: (pieza, ancho, x, y)
for nom, w, x, y in [(f'{pre}-1', 620, 640, 40), (f'{pre}-4', 260, 260, 150), (f'{pre}-5', 560, 1500, 330),
                     (f'{pre}-2', 380, 2050, 40)]:
    capa.alpha_composite(pieza(nom, w), (x, y))
al = np.asarray(capa)[..., 3].astype(float) * (np.asarray(mascara) / 255)
capa_np = np.asarray(capa).copy(); capa_np[..., 3] = al.round().astype('uint8')
base.alpha_composite(Image.fromarray(capa_np, 'RGBA'))
# pájaros encima. En el cable: (pieza, ancho, x, cable n.º 0 o 1 contando desde arriba). En vuelo: (pieza, ancho, x, y)
import json, math
def cable_y(x, n):
    col = a[:560, x]
    d = np.abs(col - cielo_c).sum(1)
    filas = [i for i in range(140, 560) if d[i] > 60]
    grupos = []
    for f in filas:
        if grupos and f - grupos[-1][-1] <= 2: grupos[-1].append(f)
        else: grupos.append([f])
    return sum(grupos[n]) / len(grupos[n])
def en_cable(nom, w, x, n):
    p = Image.open(f'{piezas}/{nom}.png')
    info = json.load(open(f'{piezas}/{nom}.json'))
    esc_ = w / p.width
    p = p.resize((w, round(p.height * esc_)), Image.LANCZOS)
    cx, cy = p.width / 2, info['cable_y_centro'] * esc_
    real = math.degrees(math.atan((cable_y(x + 30, n) - cable_y(x - 30, n)) / 60))
    th = info['grados'] - real
    q = p.rotate(th, resample=Image.BICUBIC, expand=True)
    t = math.radians(th)
    dx, dy = cx - p.width / 2, cy - p.height / 2
    nx = q.width / 2 + dx * math.cos(t) + dy * math.sin(t)
    ny = q.height / 2 - dx * math.sin(t) + dy * math.cos(t)
    yc = cable_y(x, n)
    base.alpha_composite(q, (round(x - nx), round(yc - ny)))
    print(nom, 'cable', n, 'en y', round(yc, 1), 'giro', round(th, 1))
if modo == 'dia':
    for nom, w, x, n in [('yig-cable2-4', 84, 1300, 0), ('yig-cable3-2', 88, 760, 1)]:
        en_cable(nom, w, x, n)
    import os
    for nom, w, x, y in ([] if os.environ.get('SIN_VUELO') else [('yig-vuelo-1', 110, 1120, 360)]):
        base.alpha_composite(pieza(nom, w), (x, y))
else:
    for nom, w, x, n in [('yig-noche-6', 80, 1300, 0), ('yig-noche-5', 84, 1450, 1)]:
        en_cable(nom, w, x, n)
base.convert('RGB').save(salida, quality=92)
print(salida)
