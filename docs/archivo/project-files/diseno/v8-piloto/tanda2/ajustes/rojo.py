# El peor píxel de «Borrar todo y empezar de cero» en cada captura c-*.png (la misma cuenta de contraste8.py, solo para ese texto). Uso: python3 rojo.py <carpeta>
import json, glob, sys
from collections import Counter
from PIL import Image
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=0.03928 else ((v/255+0.055)/1.055)**2.4
    return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])
def ratio(a,b):
    x,y=lum(a),lum(b); return (max(x,y)+0.05)/(min(x,y)+0.05)
out={}
for f in sorted(glob.glob(sys.argv[1]+'/c-*.png')):
    im=Image.open(f).convert('RGB'); d=json.load(open(f+'.json')); sc=im.size[0]/d['w']
    for it in d['items']:
        if not it['t'].startswith('Borrar todo'): continue
        x0,y0,x1,y1=int(it['x']*sc),int(it['y']*sc),int((it['x']+it['w'])*sc),int((it['y']+it['h'])*sc)
        px=list(im.crop((max(0,x0),max(0,y0),min(im.size[0],x1),min(im.size[1],y1))).getdata()); cnt=Counter(px); cand=[c for c,n in cnt.items() if n>=0.03*len(px)] or [cnt.most_common(1)[0][0]]
        fondo=min(cand,key=lambda c:ratio(it['c'],c)); col=[it['c'][i]*it['a']+fondo[i]*(1-it['a']) for i in range(3)]
        out[f.split('/')[-1][2:-4]]=round(ratio(col,fondo),2)
print(json.dumps(out))
