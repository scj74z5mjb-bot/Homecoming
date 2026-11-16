# Ronda 6 · (d) contraste del «?» y del engranaje contra la franja: peor píxel del fondo (foto sin los iconos) bajo la caja del icono.
import json
from PIL import Image
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=0.03928 else ((v/255+0.055)/1.055)**2.4
    return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])
def ratio(a,b):
    x,y=lum(a),lum(b); return (max(x,y)+0.05)/(min(x,y)+0.05)
d=json.load(open('prueba6.json')); out={}
for it in d['d']:
    im=Image.open(it['f']).convert('RGB'); sc=im.size[0]/it['w']; c=[int(x) for x in it['color'][4:-1].split(',')[:3]]; r={}
    for n in ('svgQ','svgGear'):
        x,y,w,h=it[n]; px=list(im.crop((int(x*sc),int(y*sc),int((x+w)*sc),int((y+h)*sc))).getdata())
        peor=min(set(px),key=lambda p:ratio(c,p)); r[n]=(round(ratio(c,peor),2),'#%02X%02X%02X'%peor)
    out[it['k']]=r; print(it['k'].ljust(28),'?',r['svgQ'],' engranaje',r['svgGear'],' color','#%02X%02X%02X'%tuple(c))
json.dump(out,open('contraste6.json','w'),indent=1)
