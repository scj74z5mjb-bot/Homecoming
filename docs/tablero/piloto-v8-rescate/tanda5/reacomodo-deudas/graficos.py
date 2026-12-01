# Contraste de lo que no es texto en «El camino a casa» (3:1): puntos, línea y las dos piezas de la marca.
# Lee g-*.png y su .json (chequeos.js itemsGraficos). El color que se ve se lee de la captura, no del CSS.
# Línea punteada: se mide solo en las rayas (en cada punto se toma, en ±8 px de alto = un período de raya y hueco, el píxel que más se aparta del fondo).
# Marca: la puerta toca el tallo y el fondo; pasa si llega a 3:1 contra uno de los dos (se informa el peor y el mejor).
import json, glob, sys
from PIL import Image
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=0.03928 else ((v/255+0.055)/1.055)**2.4
    return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])
def ratio(a,b):
    x,y=lum(a),lum(b); return (max(x,y)+0.05)/(min(x,y)+0.05)
T=sys.argv[1]; out={}
for f in sorted(glob.glob(T+'/g-*.png')):
    im=Image.open(f).convert('RGB'); d=json.load(open(f+'.json')); sc=im.size[0]/d['w']; res=[]
    px=lambda p:im.getpixel((min(im.size[0]-1,max(0,int(p[0]*sc))),min(im.size[1]-1,max(0,int(p[1]*sc)))))
    for g in d['graficos']:
        rs=[]
        for pt in g['pts']:
            fo=px(pt['afuera'])
            if g.get('raya'):
                cands=[px((pt['trazo'][0],pt['trazo'][1]+dy/sc)) for dy in range(-int(8*sc),int(8*sc)+1)]; tr=max(cands,key=lambda c:ratio(c,fo))
                if ratio(tr,fo)<1.3: continue  # cayó en un hueco entre rayas
            else: tr=px(pt['trazo'])
            a=ratio(tr,fo); b=ratio(tr,px(pt['hueco']))
            rs.append(max(a,b) if g['que']=='marca: puerta' else min(a,b))
        if not rs: res.append({'que':g['que'],'ratio':None,'pasa':False,'nota':'sin rayas medibles'}); continue
        r=min(rs); res.append({'que':g['que'],'ratio':round(r,2),'pasa':r>=3})
    out[f.split('/')[-1][2:-4]]=res
json.dump(out,open(T+'/graficos.json','w'),ensure_ascii=False,indent=1)
for k,v in out.items(): print(k.ljust(40),' · '.join('%s %s%s'%(g['que'],g['ratio'],'' if g['pasa'] else ' NO') for g in v))
