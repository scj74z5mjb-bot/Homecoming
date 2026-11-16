# Primera pantalla de la bienvenida · contraste: lee contraste.json y las capturas de contraste.js. El fondo de cada frase se lee en la captura,
# 3 px a la izquierda del primer renglón (a 2x). Pide 4,5 a 1; 3 a 1 si la letra mide 24 px o más, o 18,66 px o más en negrita. Sale con 1 si algo falla.
import json, sys, re
from PIL import Image
d=sys.argv[1].rstrip('/')+'/'; T=json.load(open(d+'contraste.json')); mal=0; n=0
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=0.03928 else ((v/255+0.055)/1.055)**2.4
    return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])
def cr(a,b):
    x,y=sorted([lum(a),lum(b)],reverse=True); return (x+0.05)/(y+0.05)
for t in T:
    im=Image.open(t['f']).convert('RGB'); k=im.size[0]/t['w']
    for nom,e in t['m'].items():
        if not e: continue
        if e['y']<0 or e['y']+e['h']>t['h'] or e['x']<4: continue
        n+=1; px=im.getpixel((int((e['x']-3)*k), int((e['y']+e['h']/2)*k)))
        v=[float(x) for x in re.findall(r'[\d.]+', e['color'])]; a=v[3] if len(v)>3 else 1
        col=[v[i]*a+px[i]*(1-a) for i in range(3)]; r=cr(col,px); pide=3 if (e['px']>=24 or (e['px']>=18.66 and e['peso']>=700)) else 4.5
        ok=r>=pide; mal+=0 if ok else 1
        if not ok or '-v' in sys.argv: print(('   ' if ok else 'MAL'), t['o'], t['w'], t['th'], nom, '%.2f a 1'%r, 'pide', pide, 'letra', [round(x) for x in col], 'fondo', px)
print(f'{n-mal} de {n} frases con contraste suficiente'); print('FALLA' if mal else 'PASA'); sys.exit(1 if mal else 0)
