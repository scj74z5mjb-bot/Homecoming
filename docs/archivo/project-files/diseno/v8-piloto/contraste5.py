# Ronda 5 · contraste del peor píxel por categoría: (a) texto de la franja, (b) etiquetas de los accesos, (c) primer bloque.
import json, glob, sys
from collections import Counter
from PIL import Image
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=0.03928 else ((v/255+0.055)/1.055)**2.4
    return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])
def ratio(a,b):
    x,y=lum(a),lum(b); return (max(x,y)+0.05)/(min(x,y)+0.05)
hx=lambda c:'#%02X%02X%02X'%tuple(c[:3])
fase=sys.argv[1]; out={}
for f in sorted(glob.glob('tmp5/c-%s-*.png'%fase)):
    im=Image.open(f).convert('RGB'); d=json.load(open(f+'.json')); sc=im.size[0]/d['w']; res={}
    for it in d['items']:
        x0,y0,x1,y1=int(it['x']*sc),int(it['y']*sc),int((it['x']+it['w'])*sc),int((it['y']+it['h'])*sc)
        if y1>im.size[1] or x1<=x0 or y1<=y0: continue
        px=list(im.crop((x0,y0,x1,y1)).getdata()); cnt=Counter(px); cand=[c for c,n in cnt.items() if n>=0.03*len(px)] or [cnt.most_common(1)[0][0]]
        peor=min(cand,key=lambda c:ratio(it['c'],c)); r=ratio(it['c'],peor)
        e=res.get(it['cat'])
        if e is None or r<e['ratio']: res[it['cat']]={'ratio':round(r,2),'texto':it['t'],'color':hx(it['c']),'fondo':hx(peor),'fs':it['fs'],'bloque':it['b1']}
    out[f.split('/')[-1][2:-4]]=res
json.dump(out,open('contraste5-%s.json'%fase,'w'),ensure_ascii=False,indent=1)
for k,v in out.items():
    print(k.ljust(30),' | '.join('%s %.2f «%s» %s/%s'%(c,e['ratio'],e['texto'][:22],e['color'],e['fondo']) for c,e in sorted(v.items())))
