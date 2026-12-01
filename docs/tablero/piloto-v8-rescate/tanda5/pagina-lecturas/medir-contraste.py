# Mide el contraste (WCAG 2, razón de luminancias) de la barrita de dos tonos en las capturas c-<caso>-<variante>.png, con las posiciones que guardó ver-lecturas.js en m-<caso>-<variante>.json.
# Toma el color del píxel en la captura (no el color declarado): el del tramo lleno, el del tramo por pagar (o su contorno), el del riel y el del fondo de la fila encima y debajo de la barrita.
# Uso: python3 medir-contraste.py  (escribe medidas-tonos.txt en esta carpeta)
import json, sys, os
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
CASOS = sys.argv[1:] or ['l6-tonos42', 'l6-tonos', 'l6-hueca', 'l6a-tonos', 'l6a-hueca', 'l6n-tonos', 'l6n-hueca', 'l6an-tonos']
def lum(c):
    f = lambda v: (v / 255 / 12.92) if v / 255 <= 0.04045 else ((v / 255 + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])
def razon(a, b):
    la, lb = lum(a), lum(b); return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)
out = []
for k in CASOS:
    m = json.load(open(os.path.join(D, 'm-' + k + '.json'))); im = Image.open(os.path.join(D, 'c-' + k + '.png')).convert('RGB')
    px = lambda x, y: im.getpixel((int(round(x * 2)), int(round(y * 2))))
    t1, t2, riel = m['t1'], m['t2'], m['riel']; cy = (riel[1] + riel[3]) / 2
    lleno = px((t1[0] + t1[2]) / 2, cy); hueca = 'hueca' in k
    claro = px((t2[0] + t2[2]) / 2, t2[1] + 0.5) if hueca else px((t2[0] + t2[2]) / 2, cy)   # en contorno: la raya de arriba
    dentro = px((t2[0] + t2[2]) / 2, cy)
    r = px((t2[2] + riel[2]) / 2, cy); arriba = px((t2[0] + t2[2]) / 2, riel[1] - 3); abajo = px((t2[0] + t2[2]) / 2, riel[3] + 4)
    h = '#%02X%02X%02X'
    s = '%-11s lleno %s · %s %s · riel %s · fondo %s / %s  ||  %s contra riel %.2f · contra fondo %.2f · contra lleno %.2f · lleno contra riel %.2f · riel contra fondo %.2f' % (
        k, h % lleno, 'contorno' if hueca else 'claro', h % claro, h % r, h % arriba, h % abajo, 'contorno' if hueca else 'claro', razon(claro, r), min(razon(claro, arriba), razon(claro, abajo)), razon(claro, lleno), razon(lleno, r), razon(r, arriba))
    if hueca: s += ' · contorno contra su interior (%s) %.2f · ancho del tramo %.1f px' % (h % dentro, razon(claro, dentro), t2[2] - t2[0])
    else: s += ' · ancho del tramo %.1f px' % (t2[2] - t2[0])
    out.append(s); print(s)
open(os.path.join(D, 'medidas-tonos.txt'), 'w', encoding='utf8').write('\n'.join(out) + '\n')
