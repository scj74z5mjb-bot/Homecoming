# Copia de ../reacomodo-tu-plata/contraste-tp.py (que es ../../contraste8.py con un cambio) más un cambio para texto sobre degradado (marcado abajo). Uso: python3 contraste-rp.py <carpeta>
# Ronda 8 · (1) contraste del peor píxel de cada texto; (2) cada color del anillo y cada punto contra el fondo que lo toca (≥ 3:1);
# (3) división arriba de noche. Uso: python3 contraste8.py [tmp8|tmp8-falla]  → <carpeta>/contraste8.json
import json, glob, sys
from collections import Counter
from PIL import Image
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=0.03928 else ((v/255+0.055)/1.055)**2.4
    return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])
def ratio(a,b):
    x,y=lum(a),lum(b); return (max(x,y)+0.05)/(min(x,y)+0.05)
hx=lambda c:'#%02X%02X%02X'%tuple(int(round(v)) for v in c[:3])
T=sys.argv[1] if len(sys.argv)>1 else 'tmp8'; out={'texto':{},'graficos':{},'costura':{}}
for f in sorted(glob.glob(T+'/c-*.png')):
    im=Image.open(f).convert('RGB'); d=json.load(open(f+'.json')); sc=im.size[0]/d['w']; peor=None; malos=[]
    for it in d['items']:
        x0,y0,x1,y1=int(it['x']*sc),int(it['y']*sc),int((it['x']+it['w'])*sc),int((it['y']+it['h'])*sc)
        x0,y0=max(0,x0),max(0,y0); x1,y1=min(im.size[0],x1),min(im.size[1],y1)
        if x1<=x0 or y1<=y0: continue
        px=list(im.crop((x0,y0,x1,y1)).getdata()); cnt=Counter(px); cand=[c for c,n in cnt.items() if n>=0.03*len(px)] or [cnt.most_common(1)[0][0]]
        # cambio único frente a contraste8.py: en un bloque liso a 2×, la tinta de la letra pasa del 3 % de los píxeles y
        # contraste8 la toma como fondo (1,0 en todo, también en la v8 de hoy). Aquí no cuenta como fondo un color a menos de 1,3:1 de la tinta.
        cand=[c for c in cand if ratio(it['c'],c)>=1.3] or [cnt.most_common(1)[0][0]]
        # cambios de esta carpeta (dos casos en que contraste-tp cae en «el color más común», que es la tinta misma, y da 1,0 también en la v8 de hoy):
        # (a) un texto muy angosto (el «1» de la ficha de «Tu lista»): dentro de su caja casi todo es tinta y borde suavizado, y el fondo no llega al 3 %.
        #     Se mira otra vez con 3 px más de cada lado, donde el fondo sí se ve.
        # (b) un texto sobre degradado (el bloque de vidrio sobre el resplandor de la franja): ningún color exacto llega al 3 %. Los colores se agrupan
        #     de 16 en 16 por canal y el fondo es el grupo (su color medio) con 3 % o más que peor contrasta; la tinta queda fuera.
        if len(cand)==1 and ratio(it['c'],cand[0])<1.3:
            m=int(3*sc); bx=(max(0,x0-m),max(0,y0-m),min(im.size[0],x1+m),min(im.size[1],y1+m))
            px=list(im.crop(bx).getdata()); cnt=Counter(px)
            c1=[c for c,n in cnt.items() if n>=0.03*len(px) and ratio(it['c'],c)>=1.3]
            if c1: cand=c1
            else:
                gr={}
                for c,n in cnt.items():
                    k=(c[0]//16,c[1]//16,c[2]//16); g=gr.setdefault(k,[0,0,0,0]); g[0]+=n; g[1]+=c[0]*n; g[2]+=c[1]*n; g[3]+=c[2]*n
                med=[((g[1]/g[0],g[2]/g[0],g[3]/g[0]),g[0]) for g in gr.values()]
                c2=[q for q,n in med if n>=0.03*len(px) and ratio(it['c'],q)>=1.3] or [q for q,n in sorted(med,key=lambda z:-z[1]) if ratio(it['c'],q)>=1.3][:1]
                if c2: cand=c2
        # (c) el borde suavizado de un trazo recto (el palo del «1» blanco sobre la ficha azul de «Tu lista») repite un mismo color en toda una columna
        #     y pasa del 3 %: contraste8 lo toma como fondo (2,17:1; el fondo de verdad, #5277C7, da 4,35:1). Un color que es una mezcla de la tinta
        #     con OTRO candidato más abundante (misma proporción en los tres canales, ±6) es borde suavizado, no fondo, y no cuenta.
        if len(cand)>1:
            def mezcla(c):
                for b in cand:
                    if b==c or cnt[b]<=cnt[c]: continue
                    al=[]
                    for i in range(3):
                        dd=it['c'][i]-b[i]
                        if abs(dd)>=24: al.append((c[i]-b[i])/dd)
                    if not al: continue
                    a0=sum(al)/len(al)
                    if 0.08<a0<0.92 and all(abs(c[i]-(a0*it['c'][i]+(1-a0)*b[i]))<=6 for i in range(3)): return True
                return False
            cand=[c for c in cand if not mezcla(c)] or cand
        fondo=min(cand,key=lambda c:ratio(it['c'],c))
        col=[it['c'][i]*it['a']+fondo[i]*(1-it['a']) for i in range(3)]
        r=ratio(col,fondo); grande=it['fs']>=24 or (it['fs']>=18.66 and it['fw']>=700); minimo=3.0 if grande else 4.5
        e={'t':it['t'],'ratio':round(r,2),'minimo':minimo,'texto':hx(col),'fondo':hx(fondo),'fs':it['fs']}
        if peor is None or r/minimo<peor['ratio']/peor['minimo']: peor=e
        if r<minimo: malos.append(e)
    out['texto'][f.split('/')[-1][2:-4]]={'peor':peor,'noPasan':malos}
for f in sorted(glob.glob(T+'/g-*.png')):
    im=Image.open(f).convert('RGB'); d=json.load(open(f+'.json')); sc=im.size[0]/d['w']; res=[]
    px=lambda p:im.getpixel((min(im.size[0]-1,max(0,int(p[0]*sc))),min(im.size[1]-1,max(0,int(p[1]*sc)))))
    for g in d['graficos']:
        peor=None
        for pt in g['pts']:
            if not all(0<=pt[k][1]*sc<im.size[1]-1 for k in ('trazo','afuera','hueco')): continue  # fuera de la vista: no se mide
            tr=px(pt['trazo'])  # el color que se ve (lo pintado), no el declarado
            for lado in ('afuera','hueco'):
                fo=px(pt[lado]); r=ratio(tr,fo)
                if peor is None or r<peor['ratio']: peor={'ratio':round(r,2),'color':hx(tr),'fondo':hx(fo),'lado':lado}
        if peor is None: res.append({'que':g['que'],'ratio':None,'pasa':None,'nota':'fuera de la vista'}); continue
        res.append({'que':g['que'],**peor,'pasa':peor['ratio']>=3})
    out['graficos'][f.split('/')[-1][2:-4]]=res
for f in sorted(glob.glob(T+'/costura-*.png')):
    im=Image.open(f).convert('RGB'); W,H=im.size; sc=W/(440 if '-440-' in f else 320); filas=[]
    for y in range(0,int(140*sc)):
        p=sorted([im.getpixel((x,y)) for x in range(int(2*sc),int(16*sc))],key=sum); filas.append(p[len(p)//2])
    s=[(sum(abs(a-b) for a,b in zip(filas[i],filas[i+1])),round(i/sc)) for i in range(len(filas)-1)]; m=max(s)
    # también un cambio repartido en 20 px (el borde de la barra se desvanece en 14 px: un salto ahí no se ve fila por fila)
    k=int(20*sc); v=[(sum(abs(a-b) for a,b in zip(filas[i],filas[i+k])),round(i/sc)) for i in range(len(filas)-k)]; m2=max(v)
    out['costura'][f.split('/')[-1][8:-4]]={'saltoMax':m[0],'en_y':m[1],'cambioEn20px':m2[0],'en_y20':m2[1],'division':m[0]>6 or m2[0]>12}
json.dump(out,open(T+'/contraste8.json','w'),ensure_ascii=False,indent=1)
print('== texto (peor de cada caso)')
for k,v in out['texto'].items():
    p=v['peor']; print(k.ljust(70),'%.2f (mín %.1f) «%s» %s/%s'%(p['ratio'],p['minimo'],p['t'][:24],p['texto'],p['fondo']),'| NO PASAN: '+'; '.join('«%s» %.2f'%(m['t'][:20],m['ratio']) for m in v['noPasan']) if v['noPasan'] else '')
print('== colores del anillo y puntos (≥ 3:1)')
for k,v in out['graficos'].items():
    if v: print(k.ljust(70),' · '.join(('%s %.2f%s'%(g['que'],g['ratio'],'' if g['pasa'] else ' NO')) if g['ratio'] is not None else g['que']+' (fuera de la vista)' for g in v))
print('== división arriba de noche')
for k,v in out['costura'].items(): print(k.ljust(70),v)
