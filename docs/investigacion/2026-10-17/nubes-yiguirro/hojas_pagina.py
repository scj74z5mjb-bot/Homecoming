# Arma las imágenes de la página: piezas recortadas sobre el cielo de la calle (día o noche) y las dos calles.
# Uso: python3 -I hojas_pagina.py carpeta_piezas carpeta_weave carpeta_img
import sys, glob
from PIL import Image
piezas, weave, img = sys.argv[1], sys.argv[2], sys.argv[3]
DIA, NOCHE = (164, 217, 252), (25, 32, 51)
def hoja(prefijo, fondo, salida, alto=260, por_fila=6):
    ps = sorted(glob.glob(f'{piezas}/{prefijo}-*.png'), key=lambda s: int(s.rsplit('-', 1)[1][:-4]))
    ims = [Image.open(p) for p in ps]
    ims = [i.resize((round(i.width * alto / i.height), alto), Image.LANCZOS) for i in ims]
    filas = [ims[k:k + por_fila] for k in range(0, len(ims), por_fila)]
    W = max(sum(i.width for i in f) + 24 * (len(f) + 1) for f in filas)
    H = len(filas) * (alto + 24) + 24
    c = Image.new('RGBA', (W, H), fondo + (255,))
    y = 24
    for f in filas:
        x = 24
        for i in f:
            c.alpha_composite(i, (x, y)); x += i.width + 24
        y += alto + 24
    c.convert('RGB').save(f'{img}/{salida}.jpg', quality=85)
    print(salida, c.size, len(ims))
hoja('yig-cable2', DIA, 'cable-dia-a', por_fila=3)
hoja('yig-cable3', DIA, 'cable-dia-b', por_fila=3)
hoja('yig-noche', NOCHE, 'cable-noche', por_fila=3)
hoja('yig-posado', DIA, 'posado-dia', por_fila=3)
hoja('yig-vuelo', DIA, 'vuelo-dia', por_fila=3)
hoja('nube-dia', DIA, 'nubes-dia', alto=160, por_fila=3)
hoja('nube-noche', NOCHE, 'nubes-noche', alto=160, por_fila=3)
for m in ('dia', 'noche'):
    im = Image.open(f'{weave}/calle-{m}-prueba.jpg')
    im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS).save(f'{img}/calle-{m}.jpg', quality=86)
    im.crop((600, 60, 1900, 480)).save(f'{img}/calle-{m}-cerca.jpg', quality=88)
