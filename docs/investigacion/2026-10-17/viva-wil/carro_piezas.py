# Piezas del carro (VIVA-17): carrocería sin ruedas y las dos ruedas, del arte de Weave sobre verde.
# carro-b.png = el carro entero; carro-c.png = la misma imagen editada sin ruedas (mismo lienzo, así calzan sin mover nada).
# Código que recorta (regla 8): la carrocería sale de carro-c; cada rueda, de carro-b, recortada en un círculo.
# El arco del guardabarros tapa la parte de arriba de cada llanta en carro-b: ese pedazo de llanta (el anillo de caucho, no el aro)
# se completa con la misma rueda girada media vuelta (copia de píxeles del arte; la llanta es pareja alrededor). Así la rueda puede girar.
# Uso: python3 -I carro_piezas.py carpeta   (lee carro-b.png y carro-c.png, escribe carro-cuerpo.png, carro-pozo.png (misma caja), carro-rueda-{tras,del}.png y carro.json)
# Orden de las capas: pozo, ruedas, cuerpo.
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage
D = sys.argv[1]
lee = lambda f: np.asarray(Image.open(os.path.join(D, f)).convert('RGB')).astype(float)
def alfa_verde(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    verde = g - np.maximum(r, b); al = np.clip((160 - verde) / 140, 0, 1)
    rgb = a.copy(); rgb[..., 1] = g - np.clip(verde, 0, None) * (1 - al)
    return rgb, al
B, C = lee('carro-b.png'), lee('carro-c.png')
rgbC, alC = alfa_verde(C); rgbB, alB = alfa_verde(B)
# la carrocería: carro-c sin el verde, la pieza más grande
lab, n = ndimage.label(alC > .5); sz = ndimage.sum(alC > .5, lab, range(1, n + 1)); cuerpo = ndimage.binary_dilation(lab == 1 + int(np.argmax(sz)), iterations=2)
alC = alC * cuerpo
# ruedas: el caucho gris oscuro de carro-b, las dos manchas grandes de abajo; el círculo se ajusta al borde de abajo (que no tapa el arco)
r, g, b = B[..., 0], B[..., 1], B[..., 2]
gris = (abs(r - g) < 14) & (abs(g - b) < 18) & (r > 35) & (r < 90); gris[:B.shape[0] // 2] = False
lab, n = ndimage.label(gris); sz = ndimage.sum(gris, lab, range(1, n + 1))
ruedas = []
for i in sorted(np.argsort(sz)[-2:], key=lambda i: ndimage.center_of_mass(gris, lab, i + 1)[1]):
    m = lab == i + 1; ys, xs = np.where(m)
    # borde de afuera del caucho + la raya de tinta: lo opaco de carro-b alrededor, en la mitad de abajo de la llanta
    cx0, cy0 = (xs.min() + xs.max()) / 2, ys.max() - (xs.max() - xs.min()) / 2
    op = alB > .5; borde = op & ~ndimage.binary_erosion(op)
    yy, xx = np.where(borde); sel = (yy > cy0 + 20) & (abs(xx - cx0) < (xs.max() - xs.min()) * .6) & (yy < ys.max() + 40)
    X, Y = xx[sel].astype(float), yy[sel].astype(float)
    A = np.c_[2 * X, 2 * Y, np.ones_like(X)]; sol = np.linalg.lstsq(A, X ** 2 + Y ** 2, rcond=None)[0]
    cx, cy = sol[0], sol[1]; R = float(np.sqrt(sol[2] + cx ** 2 + cy ** 2))
    ruedas.append((cx, cy, R))
info = {'lienzo': [B.shape[1], B.shape[0]], 'ruedas': []}
H, W = B.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]
for nom, (cx, cy, R) in zip(('tras', 'del'), ruedas):
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    circ = d <= R + 1.5
    # lo que en carro-b tapa la llanta: la carrocería azul (y su raya de tinta) dentro del círculo, solo en el anillo de caucho
    # (más afuera del 70 % del radio: el aro y sus tuercas nunca se tocan)
    azul = (B[..., 2] > B[..., 0] + 40) & (B[..., 2] > 120)
    tapado = circ & ndimage.binary_dilation(azul, iterations=5) & (d > .7 * R)
    # media vuelta alrededor del centro: el píxel opuesto
    ox = np.clip(np.round(2 * cx - xx).astype(int), 0, W - 1); oy = np.clip(np.round(2 * cy - yy).astype(int), 0, H - 1)
    rueda = rgbB.copy(); rueda[tapado] = rgbB[oy[tapado], ox[tapado]]
    al = np.clip(R + 1.5 - d, 0, 1) * np.maximum(alB, tapado)   # borde del círculo suave, sin el verde de afuera de la llanta
    x0, y0, x1, y1 = int(cx - R - 3), int(cy - R - 3), int(cx + R + 4), int(cy + R + 4)
    Image.fromarray(np.dstack([rueda, al * 255])[y0:y1, x0:x1].clip(0, 255).astype(np.uint8), 'RGBA').save(os.path.join(D, f'carro-rueda-{nom}.png'), optimize=True)
    info['ruedas'].append({'nom': nom, 'centro': [round(cx, 1), round(cy, 1)], 'radio': round(R, 1), 'caja': [x0, y0, x1, y1], 'completado_px': int(tapado.sum())})
# la carrocería va en dos capas: el pozo oscuro de cada arco (detrás de la rueda) y el resto (delante), así la rueda se ve
# dentro del arco y, si baja, detrás sigue el pozo oscuro
hueco = ndimage.binary_opening((C[..., :3].sum(2) < 150) & (alC > .5), iterations=2)
dentro = np.zeros_like(hueco)
for cx, cy, R in ruedas:
    dentro |= np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) <= R * 1.25
pozo = hueco & dentro
lab, n = ndimage.label(pozo); sz = ndimage.sum(pozo, lab, range(1, n + 1)); pozo = np.isin(lab, 1 + np.flatnonzero(sz > 2000))
# el borde del pozo (píxeles a medio camino entre la sombra y el verde) también va al pozo; si no, queda una rayita sobre la rueda
azulC = (C[..., 2] > C[..., 0] + 40) & (C[..., 2] > 120)
pozo = ndimage.binary_dilation(pozo, iterations=4) & dentro & (alC > 0) & ~ndimage.binary_dilation(azulC, iterations=1)
alPozo = alC * pozo; alC = alC * ~pozo
ys, xs = np.where((alC + alPozo) > 0); x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
Image.fromarray(np.dstack([rgbC, alPozo * 255])[y0:y1, x0:x1].clip(0, 255).astype(np.uint8), 'RGBA').save(os.path.join(D, 'carro-pozo.png'), optimize=True)
# el piso: lo más bajo de las dos ruedas
info['cuerpo'] = {'caja': [int(x0), int(y0), int(x1), int(y1)]}
info['piso_y'] = round(max(c[1] + c[2] for c in ruedas), 1)
Image.fromarray(np.dstack([rgbC, alC * 255])[y0:y1, x0:x1].clip(0, 255).astype(np.uint8), 'RGBA').save(os.path.join(D, 'carro-cuerpo.png'), optimize=True)
json.dump(info, open(os.path.join(D, 'carro.json'), 'w'), indent=1)
print(json.dumps(info))
