# Saca las piezas de noche del carro de las salidas de Weave, con el recorte (alfa) de las piezas de día.
# No dibuja: solo reescala, alinea y recorta lo que dibujó Weave.
# Uso: python piezas_noche.py carpeta_dia salida_carro.png salida_ruedas.png salida_salpica.png carpeta_out "sx,sy,dx,dy" x3
import sys, os, json, numpy as np
from PIL import Image
dia, wc, wr, ws, out = sys.argv[1:6]
al = [tuple(float(v) for v in a.split(',')) for a in sys.argv[6:9]]
os.makedirs(out, exist_ok=True)
W, H = 2400, 1350
def lienzo(f, a):
    sx, sy, dx, dy = a
    O = Image.open(f).convert('RGB').resize((round(W*sx), round(H*sy)), Image.LANCZOS)
    A = np.asarray(O).astype(float)
    # pixel (x,y) del lienzo de entrada = A[y+dy, x+dx]
    C = np.zeros((H, W, 3)) + A[min(int(dy)+H//2, A.shape[0]-1), 5]
    ys = slice(max(0, -int(dy)), min(H, A.shape[0]-int(dy))); xs = slice(max(0, -int(dx)), min(W, A.shape[1]-int(dx)))
    C[ys, xs] = A[ys.start+int(dy):ys.stop+int(dy), xs.start+int(dx):xs.stop+int(dx)]
    return C
def pieza(C, x, y, w, h, alfa_png, nombre, tam):
    reg = Image.fromarray(C[y:y+h, x:x+w].clip(0,255).astype(np.uint8)).resize(tam, Image.LANCZOS)
    a = np.asarray(Image.open(alfa_png).convert('RGBA'))[..., 3]
    im = np.dstack([np.asarray(reg), a])
    Image.fromarray(im, 'RGBA').save(os.path.join(out, nombre)); return im
info = {}
# carro: la caja del carro (683x310, con las ruedas donde las pone la app) va en X0=120, Y0=520, escala 2
X0, Y0, HC = 120, 520, 310
Cc = lienzo(wc, al[0])
cuerpo = pieza(Cc, X0, Y0, 1366, 524, f'{dia}/barrio-carro-cuerpo.png', 'barrio-carro-cuerpo-noche.png', (683, 262))
# ruedas: tras en (400,375) 600px -> 120; del en (1400,375) 600px -> 118
Cr = lienzo(wr, al[1])
pieza(Cr, 400, 375, 600, 600, f'{dia}/barrio-carro-rueda-tras.png', 'barrio-carro-rueda-tras-noche.png', (120, 120))
pieza(Cr, 1400, 375, 600, 600, f'{dia}/barrio-carro-rueda-del.png', 'barrio-carro-rueda-del-noche.png', (118, 118))
# salpicada: cuadro i en (80+i*580, 490) 506x370 -> 253x185
Cs = lienzo(ws, al[2])
for i in range(4):
    pieza(Cs, 80+i*580, 490, 506, 370, f'{dia}/barrio-carro-salpica-{i+1}.png', f'barrio-carro-salpica-{i+1}-noche.png', (253, 185))
# luz: lo que Weave pintó fuera del carro (haz, brillo del foco y del stop), como capa con alfa
bg = np.median(np.concatenate([Cc[:40].reshape(-1,3), Cc[-40:].reshape(-1,3)]), axis=0)
sil = np.zeros((H, W), bool)
caja = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'carro_dia_caja.png')).convert('RGBA')
sil[Y0:Y0+2*HC, X0:X0+1366] = np.asarray(caja.resize((1366, 2*HC), Image.LANCZOS))[..., 3] > 128
from scipy import ndimage
sil = ndimage.binary_dilation(sil, iterations=3)
lum = lambda c: c @ np.array([0.299, 0.587, 0.114])
d = lum(Cc) - lum(bg)
calido = np.array([255, 214, 150.])
al_ = np.clip(d / (lum(calido) - lum(bg)), 0, 1)
al_[sil] = 0; al_[al_ < 0.03] = 0
lab, n = ndimage.label(al_ > 0.08); tam = ndimage.sum(al_ > 0.08, lab, range(1, n+1))
grandes = ndimage.binary_dilation(np.isin(lab, 1+np.flatnonzero(tam >= 3000)), iterations=6)   # haz, charco de luz y brillos; fuera motitas y orillas de llanta
al_[~grandes] = 0
print('piezas de luz', sorted(int(t) for t in tam if t >= 3000))
rgb = np.where(al_[..., None] > 0, (Cc - (1 - al_[..., None]) * bg) / np.maximum(al_[..., None], 1e-3), 0).clip(0, 255)
ys, xs = np.nonzero(al_ > 0)
x0, x1, y0, y1 = xs.min(), xs.max()+1, ys.min(), ys.max()+1
luz = np.dstack([rgb, al_*255])[y0:y1, x0:x1]
# a la escala de las piezas (÷2), posición relativa a la caja del cuerpo (683x262 en 0,0)
L = Image.fromarray(luz.astype(np.uint8), 'RGBA').resize(((x1-x0)//2, (y1-y0)//2), Image.LANCZOS)
L.save(os.path.join(out, 'barrio-carro-luz-noche.png'))
info['luz'] = {'px_en_caja': [(x0-X0)/2, (y0-Y0)/2], 'tamano_px': list(L.size),
               'css_en_caja_bz_carro': {'left': f"{round((x0-X0)/1366*100, 3)}%", 'top': f"{round((y0-Y0)/(2*HC)*100, 3)}%", 'width': f"{round(L.size[0]/683*100, 3)}%"},
               'nota': 'left y width en % del ancho de .bz-carro; top en % del alto de .bz-carro (aspect-ratio 2509/1140 = 683x310)'}
info['fondo_weave'] = bg.round(1).tolist(); info['alineacion'] = al
json.dump(info, open(os.path.join(out, 'colocacion.json'), 'w'), indent=1)
print(json.dumps(info))
