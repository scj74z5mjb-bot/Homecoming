# Lee tmp-*.png + .json (de analisis.js) y saca el contraste WCAG de cada texto contra el peor píxel de su fondo.
import json, glob, sys
from PIL import Image
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=0.03928 else ((v/255+0.055)/1.055)**2.4
    r,g,b=c[:3]; return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def ratio(a,b):
    x,y=lum(a),lum(b); return (max(x,y)+0.05)/(min(x,y)+0.05)
hx=lambda c:'#%02X%02X%02X'%tuple(c[:3])
out={}
DIR=sys.argv[1] if len(sys.argv)>1 else '.'
import os
for f in sorted(glob.glob(os.path.join(DIR,'tmp-*.png'))):
    im=Image.open(f).convert('RGB'); W,H=im.size; items=json.load(open(f+'.json')); sc=W/440
    pares={}
    for it in items:
        x0,y0=max(0,int(it['x']*sc)),max(0,int(it['y']*sc)); x1,y1=min(W,int((it['x']+it['w'])*sc)),min(H,int((it['y']+it['h'])*sc))
        if x1<=x0 or y1<=y0: continue
        reg=im.crop((x0,y0,x1,y1)); px=list(reg.getdata())
        # fondo = píxeles de la caja; el peor contra el color del texto (se ignoran trazos de iconos: solo colores que cubren ≥3 % de la caja)
        from collections import Counter
        cnt=Counter(px); tot=len(px); cand=[c for c,n in cnt.items() if n>=0.03*tot] or [cnt.most_common(1)[0][0]]
        t=it['c']; peor=min(cand,key=lambda c:ratio(t,c)); r=ratio(t,peor)
        grande=it['fs']>=24 or (it['fs']>=18.66 and it['fw']>=700)
        k=(hx(t),hx(peor))
        e=pares.setdefault(k,{'texto':hx(t),'fondo':hx(peor),'ratio':round(r,2),'minimo':3.0 if grande else 4.5,'ejemplos':[], 'tam':set()})
        if r<e['ratio']: e['ratio']=round(r,2)
        if grande: e['minimo']=min(e['minimo'],3.0)
        else: e['minimo']=4.5
        e['tam'].add(int(it['fs']))
        if len(e['ejemplos'])<3 and it['t'] not in e['ejemplos']: e['ejemplos'].append(it['t'])
    L=sorted(pares.values(),key=lambda e:e['ratio'])
    for e in L: e['tam']=sorted(e['tam']); e['pasa']=e['ratio']>=e['minimo']
    out[os.path.basename(f)[4:-4]]=L
json.dump(out,open(os.path.join(DIR,'contraste.json'),'w'),ensure_ascii=False,indent=1)
for k,L in out.items():
    print('==',k)
    for e in L: print('  %s sobre %s  %5.2f:1  (mín %.1f, %s px) %s  %s'%(e['texto'],e['fondo'],e['ratio'],e['minimo'],e['tam'],'OK' if e['pasa'] else 'NO PASA',' | '.join(e['ejemplos'])))
