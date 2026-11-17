# Lee de una foto (con el texto escondido) el color del fondo debajo de cada texto. Entrada (stdin, JSON): [{"png": ruta, "esc": 2, "cajas": [{"i": n, "x":, "y":, "w":, "h":}]}]
# Salida (JSON): {n: {"claro": [r,g,b], "oscuro": [r,g,b]}}: el píxel más claro y el más oscuro de cada caja. La prueba usa el peor de los dos.
import sys, json
from PIL import Image
def lum(c):
    v = [x / 255 for x in c[:3]]; v = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
out = {}
for foto in json.load(sys.stdin):
    im = Image.open(foto['png']).convert('RGB'); e = foto.get('esc', 2)
    for c in foto['cajas']:
        x0, y0 = max(0, int(c['x'] * e)), max(0, int(c['y'] * e)); x1, y1 = min(im.width, int((c['x'] + c['w']) * e + .999)), min(im.height, int((c['y'] + c['h']) * e + .999))
        if x1 <= x0 or y1 <= y0: continue
        px = set(im.crop((x0, y0, x1, y1)).getdata())
        out[str(c['i'])] = {'claro': max(px, key=lum), 'oscuro': min(px, key=lum)}
json.dump(out, sys.stdout)
