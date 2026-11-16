# Hojas con campos · contraste de lo que no es texto (≥ 3:1): el borde de cada campo contra la hoja de afuera (y, como dato, contra su relleno),
# el borde del campo enfocado y del campo con error, y los iconos del control (flecha del menú, calendario de la fecha).
# Lee b-*.png + .json de recorrido.js (fotos normales, con texto). Uso: python3 bordes.py <carpeta>  → <carpeta>/bordes.json
import json, glob, sys, os
from PIL import Image
def lum(c):
    f = lambda v: (v/255/12.92) if v/255 <= 0.03928 else ((v/255+0.055)/1.055)**2.4
    return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])
def ratio(a, b):
    x, y = lum(a), lum(b); return (max(x, y)+0.05)/(min(x, y)+0.05)
hx = lambda c: '#%02X%02X%02X' % tuple(c[:3])
T = sys.argv[1]; out = {}
for f in sorted(glob.glob(os.path.join(T, 'b-*.png'))):
    im = Image.open(f).convert('RGB'); d = json.load(open(f+'.json')); sc = im.size[0]/d['w']; W, H = im.size
    px = lambda x, y: im.getpixel((min(W-1, max(0, int(round(x*sc)))), min(H-1, max(0, int(round(y*sc))))))
    res = []
    for c in d['campos']:
        y = c['y']
        # borde izquierdo: el píxel más distinto de afuera entre x−1 y x+borde+1 (en px de dispositivo), en 5 alturas cerca del medio
        peor_afuera = None; peor_adentro = None
        for dy in (-8, -4, 0, 4, 8):
            yy = y+dy; afuera = px(c['x']-4, yy); adentro = px(c['x']+10, yy)
            x0 = int((c['x']-1)*sc); x1 = int((c['x']+c['borde']+1)*sc)
            borde = max((im.getpixel((xx, min(H-1, int(yy*sc)))) for xx in range(max(0, x0), min(W, x1+1))), key=lambda p: ratio(p, afuera))
            ra, ri = ratio(borde, afuera), ratio(borde, adentro)
            if peor_afuera is None or ra < peor_afuera[0]: peor_afuera = (ra, hx(borde), hx(afuera))
            if peor_adentro is None or ri < peor_adentro[0]: peor_adentro = (ri, hx(borde), hx(adentro))
        e = {'id': c['id'], 'tipo': c['tipo'], 'estado': c['estado'], 'borde_vs_hoja': round(peor_afuera[0], 2), 'borde': peor_afuera[1], 'hoja': peor_afuera[2], 'borde_vs_relleno': round(peor_adentro[0], 2), 'pasa': peor_afuera[0] >= 3}
        # icono del control: los últimos 40 px del campo, la franja del medio; el píxel que más se distingue del relleno
        if c['tipo'] in ('menu', 'fecha'):
            rel = px(c['der']-48, y-14); mejor = None
            for xx in range(int((c['der']-40)*sc), int((c['der']-8)*sc)):
                for yy in range(int((y-10)*sc), int((y+10)*sc)):
                    p = im.getpixel((min(W-1, xx), min(H-1, yy))); r = ratio(p, rel)
                    if mejor is None or r > mejor[0]: mejor = (r, hx(p))
            e['icono_vs_relleno'] = round(mejor[0], 2); e['icono'] = mejor[1]; e['relleno'] = hx(rel); e['pasa'] = e['pasa'] and mejor[0] >= 3
        res.append(e)
    out[os.path.basename(f)[2:-4]] = res
json.dump(out, open(os.path.join(T, 'bordes.json'), 'w'), ensure_ascii=False, indent=1)
mal = [(k, e) for k, v in out.items() for e in v if not e['pasa']]
print('bordes medidos:', sum(len(v) for v in out.values()), 'en', len(out), 'fotos · no pasan:', len(mal))
for k, e in mal[:40]: print('  NO', k, e)
