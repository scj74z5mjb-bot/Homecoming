# Contraste de las tres confirmaciones, con los píxeles de las capturas de confirmaciones.js (conf/*.png + .json).
#  texto: peor píxel (como contraste8.py: el fondo es el color de ≥3 % de la caja que peor contrasta con la letra), mínimo 4,5:1
#  botones: relleno del botón contra el fondo de la confirmación y, si el botón no tiene relleno, su borde; mínimo 3:1. Letra del botón contra su relleno, 4,5:1
#  confirmación contra lo de abajo: 6 px adentro del borde de arriba contra 6 px afuera (en el medio), mínimo 3:1
# Uso: python3 conf-contraste.py [carpeta]   → conf/contraste.json ; sale con 1 si algo no llega al mínimo (solo informa: la decisión es de Wil)
import json, glob, sys, os
from collections import Counter
from PIL import Image
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=0.03928 else ((v/255+0.055)/1.055)**2.4
    return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])
def ratio(a,b):
    x,y=lum(a),lum(b); return (max(x,y)+0.05)/(min(x,y)+0.05)
hx=lambda c:'#%02X%02X%02X'%tuple(int(round(v)) for v in c[:3])
C=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'conf')
out={}; bajos=[]
for f in sorted(glob.glob(C+'/*.png')):
    j=f[:-4]+'.json'
    if not os.path.exists(j): continue
    im=Image.open(f).convert('RGB'); d=json.load(open(j)); sc=im.size[0]/d['vw']
    P=lambda x,y: im.getpixel((min(im.size[0]-1,max(0,int(x*sc))),min(im.size[1]-1,max(0,int(y*sc)))))
    def peor(b,col):
        x0,y0,x1,y1=int(b['x']*sc),int(b['y']*sc),int((b['x']+b['w'])*sc),int((b['y']+b['h'])*sc)
        px=list(im.crop((x0,y0,x1,y1)).get_flattened_data()) if hasattr(Image.Image,'get_flattened_data') else list(im.crop((x0,y0,x1,y1)).getdata()); cnt=Counter(px); cand=[c for c,n in cnt.items() if n>=0.03*len(px) and ratio(col,c)>=1.25] or [c for c,n in cnt.most_common(3) if ratio(col,c)>=1.25] or [cnt.most_common(1)[0][0]]  # los píxeles de la letra misma (ratio < 1,25 contra su color) no cuentan como fondo
        fondo=min(cand,key=lambda c:ratio(col,c)); return round(ratio(col,fondo),2),hx(fondo)
    k=os.path.basename(f)[:-4]; cf=d['conf']; r={}
    r['texto']=peor(d['texto'],d['texto']['c'][:3])
    fondoConf=P(cf['x']+12,cf['y']+cf['h']/2)
    for b in ['no','si']:
        B=d[b]; relleno=P(B['x']+5,B['y']+B['h']/2); afuera=P(B['x']-5,B['y']+B['h']/2) if B['x']-5>cf['x']+2 else P(B['x']+B['w']/2,B['y']+B['h']+5)
        borde=P(B['x']+0.4,B['y']+B['h']/2)
        r['boton-'+b]={'letra':peor(B,B['c'][:3]),'relleno':hx(relleno),'contra':hx(afuera),'relleno-vs-confirmacion':round(ratio(relleno,afuera),2),'borde':hx(borde),'borde-vs-confirmacion':round(ratio(borde,afuera),2)}
    adentro=P(cf['x']+cf['w']/2,cf['y']+6); afuera=P(cf['x']+cf['w']/2,cf['y']-6)
    r['confirmacion-vs-abajo']={'adentro':hx(adentro),'afuera':hx(afuera),'ratio':round(ratio(adentro,afuera),2)}
    out[k]=r
    if r['texto'][0]<4.5: bajos.append(f'{k}: texto {r["texto"][0]}')
    for b in ['no','si']:
        R=r['boton-'+b]; sep=max(R['relleno-vs-confirmacion'],R['borde-vs-confirmacion'])
        if sep<3: bajos.append(f'{k}: botón {b} se separa {sep}:1 (relleno {R["relleno-vs-confirmacion"]}, borde {R["borde-vs-confirmacion"]})')
        if R['letra'][0]<4.5: bajos.append(f'{k}: letra del botón {b} {R["letra"][0]}')
    if r['confirmacion-vs-abajo']['ratio']<3: bajos.append(f'{k}: la confirmación contra lo de abajo {r["confirmacion-vs-abajo"]["ratio"]}:1')
json.dump({'bajos':bajos,'medidas':out},open(os.path.join(C,'contraste.json'),'w'),indent=1,ensure_ascii=False)
for k,v in out.items(): print(k,'texto',v['texto'][0],'| no',v['boton-no']['letra'][0],v['boton-no']['relleno-vs-confirmacion'],v['boton-no']['borde-vs-confirmacion'],'| sí',v['boton-si']['letra'][0],v['boton-si']['relleno-vs-confirmacion'],'| vs abajo',v['confirmacion-vs-abajo']['ratio'])
print('\nBAJO EL MÍNIMO:',len(bajos)); print('\n'.join(bajos))
sys.exit(1 if bajos else 0)
