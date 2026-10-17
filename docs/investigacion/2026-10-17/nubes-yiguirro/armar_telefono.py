# Dos muestras a tamaño de teléfono (750 px = 375 px de pantalla a 2x), para ver qué parte de la calle se ve.
# Uso (desde la raíz del repo): python3 -I armar_telefono.py carpeta_piezas carpeta_salida
# A: la calle entera (se ve el cielo). B: la franja que hoy muestra la Q a 375 × 667 (de los techos a la calle,
#    medida a ojo en docs/investigacion/2026-10-17/tanda/img/q6-B-quieta.jpg; filas 630 a 1792 de la escena, medidas por la segunda revisión),
#    con el yigüirro donde sí se ve: en el canal del techo, en la acera y volando más cerca.
import sys
import numpy as np
from PIL import Image
piezas, out = sys.argv[1], sys.argv[2]
W = '/mnt/project-files/diseno/weave-17oct/'
def pieza(nom, ancho, voltear=False):
    p = Image.open(f'{piezas}/{nom}.png')
    if voltear: p = p.transpose(Image.FLIP_LEFT_RIGHT)
    return p.resize((ancho, round(p.height * ancho / p.width)), Image.LANCZOS)
def pies(p):
    al = np.asarray(p)[..., 3]
    return int(np.nonzero(al.max(1) > 128)[0].max())
# A: la muestra de día entera
a = Image.open(W + 'calle-dia-prueba.jpg').convert('RGB')
a.resize((750, round(a.height * 750 / a.width)), Image.LANCZOS).save(f'{out}/telefono-a.jpg', quality=88)
# B: la franja de la Q con pájaros donde se ven
b = Image.open(W + 'calle-dia-sinvuelo.png').convert('RGBA')
for nom, w, x, ypie, volt in [('yig-posado-2', 70, 1210, 722, False),   # en el canal del techo, mirando a la izquierda
                              ('yig-posado-5', 80, 1660, 1372, False)]:  # saltando en la acera
    p = pieza(nom, w, volt)
    b.alpha_composite(p, (x, ypie - pies(p)))
b.alpha_composite(pieza('yig-vuelo-1', 150), (560, 880))  # volando, más cerca
franja = b.crop((0, 630, 2400, 1792)).convert('RGB')
franja.resize((750, round(franja.height * 750 / franja.width)), Image.LANCZOS).save(f'{out}/telefono-b.jpg', quality=88)
print('listo')
