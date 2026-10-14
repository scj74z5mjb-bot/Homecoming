# Arma las capas de la maqueta del barrio (14 oct). Entradas: las escenas con y sin perro (2400 x 1792) de la carpeta de pruebas.
# Salidas (a 1400 px de ancho): escena-dia/noche.webp (con el perro quitado solo donde estaba), perro-dia/noche.png, estrellas-a/b.png, ventanas-brillo.png
# Uso: python3 -I armar_capas.py <carpeta con las 4 entradas> <carpeta de salida>
import sys, os
from PIL import Image, ImageFilter
import numpy as np
IN, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
K = 1400/2400
import glob
PAT = (('dia','casa-nueva-ronda4-*-edit.png','casa-vacia-dia-*.png'),('noche','casa-nueva-noche-*.png','casa-vacia-noche-*.png'))   # con perro, sin perro
def _gran(pat):   # la de 2400 px de ancho (hay otra corrida de 1440 con nombre parecido)
    return os.path.basename([f for f in sorted(glob.glob(f'{IN}/{pat}')) if Image.open(f).size == (2400, 1792)][0])
SETS = [(n, _gran(a), _gran(b)) for n, a, b in PAT]
full_noche = None
for n, a, b in SETS:
    A = Image.open(f'{IN}/{a}').convert('RGB'); B = Image.open(f'{IN}/{b}').convert('RGB')
    d = np.abs(np.asarray(A).astype(int)-np.asarray(B).astype(int)).sum(2)
    box = np.zeros(d.shape, bool); box[1060:1320,1050:1330] = True
    m = (d > 60) & box
    mi = Image.fromarray((m*255).astype('uint8'))
    mi = mi.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(9))        # quita rayitas de bordes corridos
    mi = mi.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.MinFilter(21))      # cierra los huecos del perro
    mi = mi.filter(ImageFilter.MaxFilter(11))
    mm = np.asarray(mi) > 0; ys, xs = np.where(mm)
    mf = mi.filter(ImageFilter.GaussianBlur(1.5))
    vacia = Image.composite(B, A, mf)
    vacia.resize((1400, int(1792*K)), Image.LANCZOS).save(f'{OUT}/escena-{n}.webp', quality=86)
    pa = np.asarray(A.convert('RGBA')).copy(); pa[..., 3] = np.asarray(mf)
    x0, y0, x1, y1 = xs.min()-6, ys.min()-6, xs.max()+6, ys.max()+6
    if n == 'noche': y1 = min(y1, y0+195)                                            # sin el trozo suelto de abajo
    sp = Image.fromarray(pa).crop((x0, y0, x1, y1)); sp = sp.resize((round(sp.width*K), round(sp.height*K)), Image.LANCZOS)
    sp.save(f'{OUT}/perro-{n}.png'); print(n, 'perro', sp.size, 'en', (round(x0*K), round(y0*K)))
    if n == 'noche': full_noche = np.asarray(vacia).astype(int)
# estrellas de la noche: manchitas aisladas, brillantes, rodeadas de cielo oscuro, arriba de los techos; dos grupos que titilan distinto
a = full_noche; h, w, _ = a.shape
bright = (a[..., 0] > 170) & (a[..., 1] > 150) & (a[..., 2] > 110); bright[430:, :] = False
pts = set(zip(*[v.tolist() for v in np.where(bright)])); seen = set(); stars = []
for p0 in list(pts):
    if p0 in seen: continue
    st = [p0]; seen.add(p0); comp = []
    while st:
        y, x = st.pop(); comp.append((y, x))
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                q = (y+dy, x+dx)
                if q in pts and q not in seen: seen.add(q); st.append(q)
    ys_ = [p[0] for p in comp]; xs_ = [p[1] for p in comp]
    bw = max(xs_)-min(xs_)+1; bh = max(ys_)-min(ys_)+1
    if len(comp) < 500 and bw < 45 and bh < 45:
        y0, y1, x0, x1 = max(0, min(ys_)-10), min(h, max(ys_)+11), max(0, min(xs_)-10), min(w, max(xs_)+11)
        ring = a[y0:y1, x0:x1].sum(2) < 210                                          # cielo de noche: muy oscuro
        inside = np.zeros((y1-y0, x1-x0), bool)
        for y, x in comp: inside[y-y0, x-x0] = True
        if ring[~inside].mean() > 0.9: stars.append(comp)
print('estrellas', len(stars))
for nombre, grupo in (('a', stars[0::2]), ('b', stars[1::2])):
    mk = np.zeros((h, w), np.uint8)
    for c in grupo:
        for y, x in c: mk[y, x] = 255
    g = np.asarray(Image.fromarray(mk).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(6))).astype(float)
    rgba = np.zeros((h, w, 4), np.uint8); rgba[..., 0] = 255; rgba[..., 1] = 240; rgba[..., 2] = 205; rgba[..., 3] = np.clip(g*2.2, 0, 255).astype(np.uint8)
    Image.fromarray(rgba).resize((1400, int(h*K)), Image.LANCZOS).save(f'{OUT}/estrellas-{nombre}.png')
# ventanas encendidas de la noche: solo los píxeles del resplandor (sin ensanchar mucho, para no manchar los barrotes)
win = (a[..., 0] > 225) & (a[..., 1] > 140) & (a[..., 2] < 185) & (a[..., 0]-a[..., 2] > 60); win[1130:, :] = False; win[:560, :] = False
wm = np.asarray(Image.fromarray((win*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(2))).astype(float)
rg = np.zeros((h, w, 4), np.uint8); rg[..., 0] = 255; rg[..., 1] = 190; rg[..., 2] = 120; rg[..., 3] = np.clip(wm, 0, 255).astype(np.uint8)
Image.fromarray(rg).resize((1400, int(h*K)), Image.LANCZOS).save(f'{OUT}/ventanas-brillo.png')
