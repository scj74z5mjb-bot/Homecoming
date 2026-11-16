# Contraste del texto por parte del formulario (peor píxel, misma cuenta que contraste8.py), de día y de noche, sobre las fotos c-*.png de medir.js.
# Uso: python3 partes.py tmp-al-lado [tmp-al-lado-enfocado ...]  → imprime la tabla; datos/partes-texto.json
import json, glob, sys, os
from collections import Counter
from PIL import Image
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=0.03928 else ((v/255+0.055)/1.055)**2.4
    return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])
def ratio(a,b):
    x,y=lum(a),lum(b); return (max(x,y)+0.05)/(min(x,y)+0.05)
ROT={'Monto','¿A qué deuda fue?','Fecha','Total pagado','Intereses incluidos','Pólizas y cargos incluidos','¿A dónde va lo que sobra?'}
def parte(t,fs,fw,campo):
    if campo: return 'texto escrito en el campo'
    if t in ROT: return 'rótulo de campo'
    if t in ('Bajó la deuda','Horas a casa'): return 'rótulo de fila (cuenta)'
    if t.startswith('Anotar') and fs>=17 and fw>=700: return 'botón principal'
    if t in ('Anotar un pago extra','Ya pagué'): return 'título'
    if t.startswith('Cambiar intereses'): return 'fila que se toca («Cambiar…»)'
    if t.startswith('Tus deudas suman') or t.startswith('Los intereses y') or 'debe ₡' in t and 'Anotá' in t: return 'aviso de error'
    if fs<=15: return 'frase de ayuda / pequeña'
    return 'otros (montos, nombre)'
peor={}; vistos=set()  # la carpeta de más a la derecha manda: una foto repetida después de un arreglo reemplaza a la vieja
for T in reversed(sys.argv[1:]):
    for f in sorted(glob.glob(os.path.join(T,'c-*.png'))):
        k=os.path.basename(f)[2:-4]
        if k in vistos: continue
        vistos.add(k)
        th='noche' if '-noche' in k else 'día'; im=Image.open(f).convert('RGB'); d=json.load(open(f+'.json')); sc=im.size[0]/d['w']
        for it in d['items']:
            x0,y0,x1,y1=int(it['x']*sc),int(it['y']*sc),int((it['x']+it['w'])*sc),int((it['y']+it['h'])*sc); x0,y0=max(0,x0),max(0,y0); x1,y1=min(im.size[0],x1),min(im.size[1],y1)
            if x1<=x0 or y1<=y0: continue
            px=list(im.crop((x0,y0,x1,y1)).getdata()); cnt=Counter(px); cand=[c for c,n in cnt.items() if n>=0.03*len(px)] or [cnt.most_common(1)[0][0]]
            fondo=min(cand,key=lambda c:ratio(it['c'],c)); col=[it['c'][i]*it['a']+fondo[i]*(1-it['a']) for i in range(3)]; r=ratio(col,fondo)
            p=parte(it['t'],it['fs'],it['fw'],it.get('campo')); key=(p,th)
            if key not in peor or r<peor[key][0]: peor[key]=(round(r,2),it['t'][:40],k)
out={f'{p} · {th}':{'ratio':v[0],'texto':v[1],'caso':v[2]} for (p,th),v in sorted(peor.items())}
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'datos','partes-texto.json'),'w'),ensure_ascii=False,indent=1)
for k,v in out.items(): print(k.ljust(48),v['ratio'],'«'+v['texto']+'»',v['caso'])
