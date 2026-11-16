# Ronda 7 · contraste del peor píxel de cada texto de la hoja (incluye los % y el centro del anillo). Uso: python3 contraste7.py fase
import json, glob, sys
from collections import Counter
from PIL import Image
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=0.03928 else ((v/255+0.055)/1.055)**2.4
    return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])
def ratio(a,b):
    x,y=lum(a),lum(b); return (max(x,y)+0.05)/(min(x,y)+0.05)
hx=lambda c:'#%02X%02X%02X'%tuple(int(v) for v in c[:3])
fase=sys.argv[1]; out={}
for f in sorted(glob.glob('tmp7/c-%s-*.png'%fase)):
    im=Image.open(f).convert('RGB'); d=json.load(open(f+'.json')); sc=im.size[0]/d['w']; peor=None; malos=[]
    for it in d['items']:
        x0,y0,x1,y1=int(it['x']*sc),int(it['y']*sc),int((it['x']+it['w'])*sc),int((it['y']+it['h'])*sc)
        x0,y0=max(0,x0),max(0,y0); x1,y1=min(im.size[0],x1),min(im.size[1],y1)
        if x1<=x0 or y1<=y0: continue
        px=list(im.crop((x0,y0,x1,y1)).getdata()); cnt=Counter(px); cand=[c for c,n in cnt.items() if n>=0.03*len(px)] or [cnt.most_common(1)[0][0]]
        fondo=min(cand,key=lambda c:ratio(it['c'],c))
        col=[it['c'][i]*it['a']+fondo[i]*(1-it['a']) for i in range(3)] # texto con transparencia: mezclado con su fondo
        r=ratio(col,fondo); grande=it['fs']>=24 or (it['fs']>=18.66 and it['fw']>=700); minimo=3.0 if grande else 4.5
        e={'t':it['t'],'ratio':round(r,2),'minimo':minimo,'texto':hx(col),'fondo':hx(fondo),'fs':it['fs'],'svg':it['svg']}
        if peor is None or r/minimo<peor['ratio']/peor['minimo']: peor=e
        if r<minimo: malos.append(e)
    out[f.split('/')[-1][2:-4]]={'peor':peor,'noPasan':malos}
json.dump(out,open('contraste7-%s.json'%fase,'w'),ensure_ascii=False,indent=1)
for k,v in out.items():
    p=v['peor']; print(k.ljust(34),'peor %.2f (mín %.1f) «%s» %s/%s %spx%s'%(p['ratio'],p['minimo'],p['t'][:26],p['texto'],p['fondo'],p['fs'],' svg' if p['svg'] else ''),'| NO PASAN: '+'; '.join('«%s» %.2f'%(m['t'][:20],m['ratio']) for m in v['noPasan']) if v['noPasan'] else '')
