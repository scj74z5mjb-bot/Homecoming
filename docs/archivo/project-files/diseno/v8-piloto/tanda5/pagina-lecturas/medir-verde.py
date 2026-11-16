# Contraste (WCAG 2) del «Pagado ✓» verde de la lectura 3 contra el fondo de su fila, y del «Por pagar» gris de la fila vecina, para comparar.
# El color de la letra es el que calcula el navegador (m-n3-*.json); el fondo se toma del píxel de la captura, a la izquierda del texto. Uso: python3 medir-verde.py
import json, os, re
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
def lum(c):
    f = lambda v: (v / 255 / 12.92) if v / 255 <= 0.04045 else ((v / 255 + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])
def razon(a, b):
    la, lb = lum(a), lum(b); return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)
rgb = lambda s: tuple(int(x) for x in re.findall(r'\d+', s)[:3]); h = lambda c: '#%02X%02X%02X' % c
out = []
for k in ('n3-esta', 'n3-pagado'):
    m = json.load(open(os.path.join(D, 'm-' + k + '.json'))); im = Image.open(os.path.join(D, 'c-' + k + '.png')).convert('RGB')
    px = lambda p: im.getpixel((int(round(p[0] * 2)), int(round(p[1] * 2))))
    c, f = rgb(m['color']), px(m['fondoEn']); out.append('%-10s letra %s (%s) sobre fondo %s: %.2f a 1' % (k, h(c), m['letra'], h(f), razon(c, f)))
    if 'porPagar' in m: c2, f2 = rgb(m['porPagar']['color']), px(m['porPagar']['fondoEn']); out.append('%-10s «Por pagar» de la fila vecina: letra %s sobre fondo %s: %.2f a 1' % (k, h(c2), h(f2), razon(c2, f2)))
print('\n'.join(out)); open(os.path.join(D, 'medidas-verde.txt'), 'w', encoding='utf8').write('\n'.join(out) + '\n')
