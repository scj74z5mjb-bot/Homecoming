# Cajas claras · mide con píxeles las cajas que pintan con degradado (background-image): color mediano de la caja (3 px adentro del borde),
# en la captura del tramo donde se ve entera. Lee <carpeta>/c-*.png y su .json («cajas»). Imprime JSON: [{toma, selector, texto, luminancia, fondo, w, h}].
import json, glob, sys
from PIL import Image
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=0.03928 else ((v/255+0.055)/1.055)**2.4
    return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])
out=[]
for f in sorted(glob.glob(sys.argv[1]+'/c-*.png')):
    d=json.load(open(f+'.json'))
    if not d.get('cajas'): continue
    im=Image.open(f).convert('RGB'); sc=im.size[0]/d['w']
    for c in d['cajas']:
        x0,y0,x1,y1=int((c['x']+3)*sc),int((c['y']+3)*sc),int((c['x']+c['w']-3)*sc),int((c['y']+c['h']-3)*sc)
        x0,y0=max(0,x0),max(0,y0); x1,y1=min(im.size[0],x1),min(im.size[1],y1)
        if x1-x0<4 or y1-y0<4: continue
        px=sorted(im.crop((x0,y0,x1,y1)).resize((32,32)).getdata(),key=lum); m=px[len(px)//2]
        out.append({'toma':f.split('/')[-1][2:-4],'selector':c['selector'],'texto':c['texto'],'luminancia':round(lum(m),3),'fondo':'#%02X%02X%02X'%m,'w':c['w'],'h':c['h'],'medido':'píxeles (mediana)'})
print(json.dumps(out,ensure_ascii=False))
