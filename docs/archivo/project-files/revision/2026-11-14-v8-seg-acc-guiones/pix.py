import json,glob,os,sys
from PIL import Image
def lin(c):
    c=c/255; return c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
def L(p): return 0.2126*lin(p[0])+0.7152*lin(p[1])+0.0722*lin(p[2])
def cr(a,b):
    x,y=L(a),L(b); return (max(x,y)+0.05)/(min(x,y)+0.05)
res=[]
for j in sorted(glob.glob((sys.argv[1] if len(sys.argv)>1 else 'pix')+'/*.json')):
    d=json.load(open(j)); base=j[:-5]
    A=Image.open(base+'-A.png').convert('RGB'); B=Image.open(base+'-B.png').convert('RGB')
    for t in d['rects']:
        best=None
        for (x,y,w,h) in t['r']:
            box=(int(x*2),int(y*2),int((x+w)*2),int((y+h)*2))
            if box[2]-box[0]<3 or box[3]-box[1]<3: continue
            a=list(A.crop(box).getdata()); b=list(B.crop(box).getdata())
            if not a: continue
            # píxeles donde el texto cambió la imagen = tinta
            diff=[(pa,pb) for pa,pb in zip(a,b) if sum(abs(pa[i]-pb[i]) for i in range(3))>30]
            if len(diff)<6: continue
            # tinta: el 10 % de píxeles que más se alejan del fondo; contraste de cada uno contra su propio fondo
            cs=sorted(cr(pa,pb) for pa,pb in diff)
            k=cs[int(len(cs)*0.9)]  # tinta plena (núcleo del trazo)
            best=k if best is None else min(best,k)
        if best is None: continue
        need=3.0 if t['large'] else 4.5
        if best<need: res.append((round(best,2),need,d['etq'],t['sel'],t['t'],t['fs'],t['fw'],t['ah'],t['dis']))
res.sort()
seen=set()
for r in res:
    k=(r[3],r[4],r[2].split(' ')[0])
    if k in seen: continue
    seen.add(k); print(r)
print('total',len(res),'únicos',len(seen))
