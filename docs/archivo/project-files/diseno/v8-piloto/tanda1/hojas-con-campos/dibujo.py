# Parte 2 · contraste del dibujo contra el fondo oscuro de la hoja (datos de dibujo.js).
# Para cada foto: «con» (con el dibujo) y «sin» (el mismo recuadro con el dibujo escondido) → píxeles del dibujo = los que cambian.
# Por cada píxel del dibujo: contraste entre el color que se ve y el fondo que tiene detrás. Se reporta qué parte del dibujo llega a 3:1
# (lo que no es texto) y el contraste de su línea de tinta (el 10 % más oscuro de los píxeles del dibujo, que en la versión de día es la tinta #252B3A).
# Aparte (solo como dato, no se usa en ninguna opción): la versión de noche del dibujo puesta sobre la hoja oscura de día.
# Uso: python3 dibujo.py   → datos/dibujo-contraste.json
import json, glob, os
from PIL import Image
B = os.path.dirname(os.path.abspath(__file__)); DD = os.path.join(B, 'datos', 'dibujo')
def lum(c):
    f = lambda v: (v/255/12.92) if v/255 <= 0.03928 else ((v/255+0.055)/1.055)**2.4
    return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])
def ratio(a, b):
    x, y = lum(a), lum(b); return (max(x, y)+0.05)/(min(x, y)+0.05)
def medir(con, sin):
    A = list(con.getdata()); F = list(sin.getdata()); P = [(a, f) for a, f in zip(A, F) if sum(abs(a[i]-f[i]) for i in range(3)) > 30]
    if not P: return None
    rs = sorted(ratio(a, f) for a, f in P); n = len(rs)
    osc = sorted(P, key=lambda p: lum(p[0]))[:max(1, n//10)]; ro = sorted(ratio(a, f) for a, f in osc)
    cla = sorted(P, key=lambda p: -lum(p[0]))[:max(1, n//10)]; rc = sorted(ratio(a, f) for a, f in cla)
    return {'pixeles': n, 'llegan3': round(sum(r >= 3 for r in rs)/n*100, 1), 'llegan1_5': round(sum(r >= 1.5 for r in rs)/n*100, 1), 'mediana': round(rs[n//2], 2),
            'tinta_mediana': round(ro[len(ro)//2], 2), 'claros_mediana': round(rc[len(rc)//2], 2)}
out = {}
for con in sorted(glob.glob(os.path.join(DD, '*-con.png'))):
    k = os.path.basename(con)[:-8]; sin = con[:-8]+'-sin.png'
    a = Image.open(con).convert('RGB'); f = Image.open(sin).convert('RGB'); out[k] = medir(a, f)
    # la versión de noche sobre el mismo fondo (solo en las fotos de día)
    if k.endswith('-dia') and os.path.exists(os.path.join(DD, 'wings-noche.webp')):
        nw = Image.open(os.path.join(DD, 'wings-noche.webp')).convert('RGBA'); dw = Image.open(os.path.join(DD, 'wings-dia.webp')).convert('RGBA')
        # el dibujo se pinta con object-fit:contain dentro del recuadro: se escala entero al recuadro, centrado
        def poner(src):
            W, H = f.size; s = min(W/src.size[0], H/src.size[1]); im = src.resize((max(1, round(src.size[0]*s)), max(1, round(src.size[1]*s))), Image.LANCZOS)
            c = f.convert('RGBA'); c.alpha_composite(im, ((W-im.size[0])//2, (H-im.size[1])//2)); return c.convert('RGB')
        out[k+' (versión de noche, solo como dato)'] = medir(poner(nw), f)
        out[k+' (versión de día recompuesta, control)'] = medir(poner(dw), f)
json.dump(out, open(os.path.join(B, 'datos', 'dibujo-contraste.json'), 'w'), ensure_ascii=False, indent=1)
for k, v in out.items(): print(k.ljust(70), v)
