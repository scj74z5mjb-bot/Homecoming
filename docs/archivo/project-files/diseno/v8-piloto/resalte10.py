# Ronda 10 (b) · contraste de la fila resaltada (.row-btn.dh-on), con las fotos de resalte10.js. Mismo método que contraste8.py:
# el peor píxel = el color de fondo (de los que ocupan ≥ 3 % de la caja del texto, con el texto transparente) que da menos contraste.
# Además, solo como dato: contraste entre el color más común de la fila resaltada y el de una fila sin resaltar del mismo bloque.
# Uso: python3 resalte10.py <carpeta>  → <carpeta>/resalte10.json; sale con 1 si algún texto no pasa (4,5:1; 3:1 si es grande)
import json, glob, sys
from collections import Counter
from PIL import Image
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=0.03928 else ((v/255+0.055)/1.055)**2.4
    return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])
def ratio(a,b):
    x,y=lum(a),lum(b); return (max(x,y)+0.05)/(min(x,y)+0.05)
hx=lambda c:'#%02X%02X%02X'%tuple(int(round(v)) for v in c[:3])
T=sys.argv[1]; out={}; fallas=0
for f in sorted(glob.glob(T+'/*.png')):
    im=Image.open(f).convert('RGB'); d=json.load(open(f+'.json')); sc=im.size[0]/d['w']; peor=None; malos=[]
    if not d['row']: print(f, 'SIN FILA RESALTADA'); fallas+=1; continue
    for it in d['out']:
        x0,y0,x1,y1=int(it['x']*sc),int(it['y']*sc),int((it['x']+it['w'])*sc),int((it['y']+it['h'])*sc)
        x0,y0=max(0,x0),max(0,y0); x1,y1=min(im.size[0],x1),min(im.size[1],y1)
        if x1<=x0 or y1<=y0: malos.append({'t':it['t'],'ratio':0,'nota':'fuera de la foto'}); continue
        px=list(im.crop((x0,y0,x1,y1)).getdata()); cnt=Counter(px); cand=[c for c,n in cnt.items() if n>=0.03*len(px)] or [cnt.most_common(1)[0][0]]
        fondo=min(cand,key=lambda c:ratio(it['c'],c)); col=[it['c'][i]*it['a']+fondo[i]*(1-it['a']) for i in range(3)]
        r=ratio(col,fondo); grande=it['fs']>=24 or (it['fs']>=18.66 and it['fw']>=700); minimo=3.0 if grande else 4.5
        e={'t':it['t'],'ratio':round(r,2),'minimo':minimo,'texto':hx(col),'fondo':hx(fondo)}
        if peor is None or r/minimo<peor['ratio']/peor['minimo']: peor=e
        if r<minimo: malos.append(e)
    def comun(b):
        x,y,w,h=[int(v*sc) for v in b]; c=Counter(im.crop((max(0,x),max(0,y),min(im.size[0],x+w),min(im.size[1],y+h))).getdata()); return c.most_common(1)[0][0]
    fila=comun(d['row']); otra=comun(d['otra']) if d['otra'] else None
    k=f.split('/')[-1][:-4]; out[k]={'peor':peor,'noPasan':malos,'fila':hx(fila),'bloque':hx(otra) if otra else None,'filaVsBloque':round(ratio(fila,otra),2) if otra else None}
    if malos: fallas+=1
    print(k.ljust(22),'peor %.2f (mín %.1f) «%s» %s/%s'%(peor['ratio'],peor['minimo'],peor['t'][:22],peor['texto'],peor['fondo']),
          '· fila %s vs bloque %s = %s:1'%(out[k]['fila'],out[k]['bloque'],out[k]['filaVsBloque']), '| NO PASAN: '+'; '.join('«%s» %.2f'%(m['t'][:20],m['ratio']) for m in malos) if malos else '')
json.dump(out,open(T+'/resalte10.json','w'),ensure_ascii=False,indent=1)
print('FALLA: %d casos'%fallas if fallas else 'PASA'); sys.exit(1 if fallas else 0)
