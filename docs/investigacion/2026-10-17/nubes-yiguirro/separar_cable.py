# Hoja de yigüirros sobre un cable de marcador magenta #FF00FF y fondo verde #00FF00 (código que integra, no dibuja).
# Uso: python3 -I separar_cable.py hoja.png carpeta prefijo
# Quita el verde y el magenta. Cada pájaro sale aparte con un .json que dice a qué altura (en la pieza)
# y con qué inclinación iba el cable, para apoyarlo sobre el cable real de la calle.
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage
src, out, pref = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
a = np.asarray(Image.open(src).convert('RGB')).astype(float)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = g - np.maximum(r, b)
magenta = np.minimum(r, b) - g
# el verde del fondo no siempre es #00FF00 puro: la escala sale del verde real de las esquinas
vb = float(np.median(np.concatenate([verde[:20, :20].ravel(), verde[-20:, -20:].ravel()])))
tope = min(160.0, vb * 0.8)
a_v = np.clip(1 - (verde - 20) / (tope - 20), 0, 1)
a_m = np.clip(1 - (magenta - 40) / 100, 0, 1)
alfa = np.minimum(a_v, a_m)
linea = magenta > 120
# el borde del cable (mezcla de magenta y verde: rojo igual a azul) se va también, hasta 6 px del cable
banda = ndimage.binary_dilation(linea, iterations=6) & ~linea
G = np.median(a[verde > tope], axis=0)   # verde real del fondo
M = np.median(a[linea], axis=0)          # magenta real del cable
t = np.clip((G[1] - g) / (G[1] - M[1]), 0, 1)
pred = G + t[..., None] * (M - G)
mezcla = banda & (np.abs(a - pred).max(2) < 28)
alfa[mezcla] = 0
g2 = np.minimum(g, np.maximum(r, b))
al8 = (alfa * 255).round().astype('uint8')
vis = al8 > 8
lab, n = ndimage.label(vis, structure=np.ones((3, 3)))
areas = ndimage.sum(vis, lab, range(1, n + 1))
grandes = [i + 1 for i, s in enumerate(areas) if s >= 20000]
al8[~np.isin(lab, grandes)] = 0
rgba = np.dstack([r, g2, b, al8]).round().astype('uint8')
lab_l, _ = ndimage.label(linea, structure=np.ones((3, 3)))
cajas = []
for i in grandes:
    ys, xs = np.nonzero(lab == i)
    cajas.append((ys.min(), ys.max(), xs.min(), xs.max(), i))
cajas.sort(key=lambda c: (round((c[0] + c[1]) / 2 / (a.shape[0] / 2.2)), c[2]))
for k, (y0, y1, x0, x1, i) in enumerate(cajas, 1):
    # el cable de este pájaro: los píxeles magenta debajo de sus patas, dentro de su ancho y algo más
    # el cable de este pájaro es la mancha magenta que más se cruza con su caja
    caja = lab_l[y0:min(a.shape[0], y1 + 40), x0:x1 + 1]
    ids, cuenta = np.unique(caja[caja > 0], return_counts=True)
    if len(ids) == 0:
        print('sin cable', k); continue
    yy, xx = np.nonzero(lab_l == ids[np.argmax(cuenta)])
    pend, corte = np.polyfit(xx, yy, 1)  # y = pend*x + corte, en la hoja
    m = 10
    Y0, X0 = max(0, y0 - m), max(0, x0 - m)
    Y1, X1 = min(a.shape[0] - 1, y1 + m), min(a.shape[1] - 1, x1 + m)
    pieza = rgba[Y0:Y1 + 1, X0:X1 + 1].copy()
    pieza[..., 3][lab[Y0:Y1 + 1, X0:X1 + 1] != i] = 0
    # centro del cable en coordenadas de la pieza, en el centro horizontal de la pieza
    cx = (X1 - X0) / 2
    cy = pend * (cx + X0) + corte - Y0
    grados = float(np.degrees(np.arctan(pend)))
    p = os.path.join(out, f'{pref}-{k}.png')
    Image.fromarray(pieza, 'RGBA').save(p)
    json.dump({'cable_y_centro': round(float(cy), 1), 'grados': round(grados, 1), 'ancho': int(X1 - X0 + 1)}, open(p[:-4] + '.json', 'w'))
    print(p, f'{X1 - X0 + 1}x{Y1 - Y0 + 1}', 'cable y', round(float(cy), 1), 'grados', round(grados, 1))
