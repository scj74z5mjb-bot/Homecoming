"""v7.91 · spec 6ai · mete los 16 dibujos de la pila de Hoy (día y noche) en WEBP de app/index.html.

Uso: python herramientas/pila_v791.py <carpeta final de Diseño> [app/index.html]
La carpeta final es docs/investigacion/2026-11-01/pila-e-icono/final de la rama claude/investigacion-finerd
(dia/<id>.webp, noche/<id>.webp de 1200x896 y recortes.json). Se puede correr otra vez: reemplaza las claves pila_*.

Cada dibujo entra solo con las filas que la banda puede mostrar (6ai.5): la banda mide 118 px (92 con la densidad compacta),
la tarjeta va de 278 a 398 px por dentro (320 a 440 de pantalla) y el recorte es el object-position vertical de recortes.json.
La banda 118 px solo sale con la tarjeta de 333 px o más (sin compacta, la pantalla es de 375 o más). Margen: 6 filas arriba y abajo.
En la app, la imagen recortada se corre con margin-top: calc((a - p) * 74.6667% + p * alto), con a = primera fila / 896:
así queda en el mismo lugar que el dibujo entero con object-position p (el % del margen es del ancho de la tarjeta).
El código no dibuja (regla 8): solo recorta y comprime (WebP calidad 85, 1200 px de ancho = 3 px por punto a 400 px).
"""
import sys, os, io, json, base64, re
from PIL import Image
SRC = sys.argv[1]; APP = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), '..', 'app', 'index.html')
R = json.load(open(os.path.join(SRC, 'recortes.json'), encoding='utf-8'))
POS = R['recorte_object_position']
def filas(p):
    lo, hi = 1, 0
    for w in range(278, 399):
        for h in ((92, 118) if w >= 333 else (92,)):
            Hd = w * 896 / 1200; off = p * (Hd - h)
            lo = min(lo, off / Hd); hi = max(hi, (off + h) / Hd)
    return max(0, int(lo * 896) - 6), min(896, int(hi * 896 + 0.999) + 6)
ent = {}; total = 0
for cat in ('tarjeta', 'prestamo', 'cuotas'):
    for k in R['categorias'][cat]:
        e = {'cut': {}}
        for tema, nom in (('dia', 'day'), ('noche', 'night')):
            p = float(POS[tema][k].split()[1].rstrip('%')) / 100
            r0, r1 = filas(p)
            im = Image.open(os.path.join(SRC, tema, k + '.webp')).convert('RGB')
            assert im.size == (1200, 896), (k, tema, im.size)
            b = io.BytesIO(); im.crop((0, r0, 1200, r1)).save(b, 'WEBP', quality=85, method=6)
            total += len(b.getvalue())
            e[nom] = 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
            e['cut'][nom] = [p, round(r0 / 896, 6)]
        ent['pila_' + k] = e
s = open(APP, encoding='utf-8').read()
L = s.split('\n'); i = [n for n, x in enumerate(L) if x.lstrip().startswith('const WEBP=')]
assert len(i) == 1; l = L[i[0]]
assert l.endswith('};')
pre = l[:l.index('{')]; W = json.loads(l[len(pre):-1])
for k in [k for k in W if k.startswith('pila_')]: del W[k]
W.update(ent)
L[i[0]] = pre + json.dumps(W, separators=(',', ':'), ensure_ascii=False) + ';'
open(APP, 'w', encoding='utf-8').write('\n'.join(L))
print(json.dumps({'dibujos': len(ent), 'kb_webp': total // 1024, 'kb_base64': total * 4 // 3 // 1024,
                  'cortes': {k: v['cut'] for k, v in ent.items()}}, ensure_ascii=False))
