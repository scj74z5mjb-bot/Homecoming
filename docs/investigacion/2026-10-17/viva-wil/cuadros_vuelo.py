# Recorta del verde los cuadros del aleteo (arte de Weave) y mide dónde quedan el pico y el ojo en cada uno,
# para alinearlos. Todos los cuadros tienen que salir del mismo lienzo (ediciones de un mismo cuadro): se recortan con una caja común. Código que integra, no dibuja. Uso: python3 -I cuadros_vuelo.py carpeta_cuadros salida nombre1 nombre2 ...
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage
src, out, nombres = sys.argv[1], sys.argv[2], sys.argv[3:]
os.makedirs(out, exist_ok=True)
info = {}; ims = {}
for n in nombres:
    a = np.asarray(Image.open(f'{src}/{n}.png').convert('RGB')).astype(float)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    verde = g - np.maximum(r, b)                      # cuánto más verde que lo demás
    al = np.clip((160 - verde) / 140, 0, 1)            # 0 en el verde, 1 en el pájaro (como recortar_verde: de 20 a 160)
    rgb = a.copy(); exceso = np.clip(g - np.maximum(r, b), 0, None) * (1 - al)
    rgb[..., 1] = g - exceso                           # quita el verde que se derrama en el borde
    lab, k = ndimage.label(al > .5); tam = ndimage.sum(np.ones_like(al), lab, range(1, k + 1))
    keep = np.isin(lab, 1 + np.flatnonzero(tam >= tam.max() * .02))
    al = al * ndimage.binary_dilation(keep, iterations=2)
    im = Image.fromarray(np.dstack([rgb, al * 255]).clip(0, 255).astype(np.uint8), 'RGBA')
    bb = im.getbbox(); ims[n] = im
    q = np.asarray(im.crop(bb)).astype(int)
    ocre = (q[..., 0] > 170) & (q[..., 1] > 120) & (q[..., 2] < 100) & (q[..., 3] > 128)
    ys, xs = np.nonzero(ocre); xp = int(xs.max()); yp = int(ys[xs >= xp - 3].mean())
    # el ojo: la mancha casi negra más cerca del pico, a la izquierda de él
    neg = (q[..., :3].sum(2) < 120) & (q[..., 3] > 200)
    l2, k2 = ndimage.label(neg); cs = ndimage.center_of_mass(neg, l2, range(1, k2 + 1)); ts = ndimage.sum(neg, l2, range(1, k2 + 1))
    cand = [(abs(c[1] - (xp - 60)) + abs(c[0] - yp), c) for c, t in zip(cs, ts) if 20 < t < 900 and c[1] < xp - 15 and abs(c[0] - yp) < 60]
    ojo = min(cand)[1] if cand else (None, None)
    info[n] = {'caja': bb, 'pico': [xp + bb[0], yp + bb[1]], 'ojo': [round(ojo[1] + bb[0], 1), round(ojo[0] + bb[1], 1)] if cand else None, 'w': bb[2] - bb[0], 'h': bb[3] - bb[1]}
    print(n, info[n])
# todos salen del mismo lienzo de 1024 con el pico en el mismo sitio: se recortan con la misma caja (la unión), así quedan alineados sin mover nada
u = [min(info[n]['caja'][0] for n in nombres), min(info[n]['caja'][1] for n in nombres), max(info[n]['caja'][2] for n in nombres), max(info[n]['caja'][3] for n in nombres)]
for n in nombres:
    ims[n].crop(u).save(f'{out}/{n}.png')
pic = [info[n]['pico'] for n in nombres]
print('caja común', u, 'picos', pic)
json.dump({'caja': u, 'cuadros': info, 'pico': [round(sum(p[0] for p in pic) / len(pic) - u[0], 1), round(sum(p[1] for p in pic) / len(pic) - u[1], 1)], 'cola_x': min(info[n]['caja'][0] for n in nombres) - u[0]}, open(f'{out}/cuadros.json', 'w'), indent=1)
