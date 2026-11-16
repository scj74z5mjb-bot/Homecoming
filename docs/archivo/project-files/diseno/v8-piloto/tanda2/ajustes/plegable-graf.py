# Ajustes plegable · contraste de lo que no es texto (≥ 3:1): la flecha de cada encabezado y el anillo de foco.
# Por cada par a-K.png (con la cosa) y b-K.png (sin ella, misma ventana) y su caja en a-K.png.json: los píxeles que cambian son la cosa;
# cada uno se compara con el mismo píxel sin ella (el fondo que toca). Pasa si al menos 8 píxeles y al menos el 20 % de los que cambian llegan a 3:1
# (el trazo pleno; el resto es borde suavizado). Imprime JSON. Uso: python3 plegable-graf.py <carpeta>
import json, glob, sys
from PIL import Image
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=0.03928 else ((v/255+0.055)/1.055)**2.4
    return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])
def ratio(a,b):
    x,y=lum(a),lum(b); return (max(x,y)+0.05)/(min(x,y)+0.05)
hx=lambda c:'#%02X%02X%02X'%tuple(c[:3])
out={}
for f in sorted(glob.glob(sys.argv[1]+'/a-*.png')):
    k=f.split('/')[-1][2:-4]; con=Image.open(f).convert('RGB'); sin=Image.open(f.replace('/a-','/b-')).convert('RGB'); d=json.load(open(f+'.json')); sc=con.size[0]/d['w']; res=[]
    for c in d['cajas']:
        x0,y0,x1,y1=int(c['x']*sc),int(c['y']*sc),int((c['x']+c['w'])*sc),int((c['y']+c['h'])*sc)
        rs=[]
        for y in range(max(0,y0),min(con.size[1],y1)):
            for x in range(max(0,x0),min(con.size[0],x1)):
                p,q=con.getpixel((x,y)),sin.getpixel((x,y))
                if max(abs(p[i]-q[i]) for i in range(3))>8: rs.append((ratio(p,q),p,q))
        if not rs: res.append({'que':c['que'],'pixeles':0,'pasa':False,'nota':'no se ve: ningún píxel cambia'}); continue
        rs.sort(key=lambda r:-r[0]); buenos=[r for r in rs if r[0]>=3]; top=rs[0]
        res.append({'que':c['que'],'pixeles':len(rs),'a3':len(buenos),'ratio':round(top[0],2),'color':hx(top[1]),'fondo':hx(top[2]),'pasa':len(buenos)>=8 and len(buenos)>=0.2*len(rs)})
    out[k]=res
print(json.dumps(out))
