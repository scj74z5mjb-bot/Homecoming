import json, hashlib
from PIL import Image, ImageChops
d=json.load(open('medir.json'))
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=0.03928 else ((v/255+0.055)/1.055)**2.4
    return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])
def ratio(a,b):
    x,y=lum(a),lum(b); return (max(x,y)+0.05)/(min(x,y)+0.05)
res={}
for n in ['dia-crema','dia-sincrema','noche']:
    its=d[n]['items']; peor={}
    for f in d[n]['frames']:
        im=Image.open(f).convert('RGB')
        for i,it in enumerate(its):
            box=(int(it['x']),int(it['y']),int(it['x']+it['w'])+1,int(it['y']+it['h'])+1)
            px=sorted(set(im.crop(box).getdata()), key=lambda c: ratio(it['c'],c))
            r=ratio(it['c'],px[0])
            if i not in peor or r<peor[i][0]: peor[i]=(r,f,'#%02X%02X%02X'%px[0])
    filas=[]
    for i,it in enumerate(its):
        grande=it['fs']>=24 or (it['fs']>=18.66 and it['fw']>=700)
        filas.append((round(peor[i][0],2),3.0 if grande else 4.5,it['tx'],int(it['fs']),'#%02X%02X%02X'%tuple(int(v) for v in it['c']),peor[i][2],peor[i][1].split('/')[-1]))
    filas.sort()
    fallan=[x for x in filas if x[0]<x[1]]
    print(n,'| textos',len(filas),'| cuadros',len(d[n]['frames']),'| fallan',len(fallan),'| peor',filas[0])
    for x in filas[:4]: print('   ',x)
    res[n]={'peores':filas[:6],'fallan':fallan}
    # ¿se mueve? diferencia entre el cuadro 0 y el 30 s
    a=Image.open(d[n]['frames'][0]).convert('RGB'); b=Image.open(d[n]['frames'][15]).convert('RGB')
    bb=ImageChops.difference(a,b).getbbox(); print('    se mueve (caja de diferencia 0 s vs 30 s):',bb)
    # la zona del texto de la franja (y<470) no cambia salvo la luz: máximo cambio por canal
    dz=ImageChops.difference(a.crop((0,150,440,470)),b.crop((0,150,440,470))); print('    cambio máximo por canal en la zona del texto de la franja:',max(m[1] for m in dz.getextrema()))
h=lambda f: hashlib.md5(open(f,'rb').read()).hexdigest()
print('reducir movimiento: dos capturas con 3 s de diferencia iguales =',h('cuadros/reducir-a.png')==h('cuadros/reducir-b.png'))
json.dump(res,open('contraste.json','w'),ensure_ascii=False,indent=1)
