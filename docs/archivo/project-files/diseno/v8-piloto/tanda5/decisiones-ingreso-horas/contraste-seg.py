# Mide en la captura (píxeles reales) el selector Semana · Quincena · Mes de la bienvenida: relleno de la opción marcada contra la barra, y cada letra contra su fondo.
# uso: python3 contraste-seg.py   (después de node capturas.js). Fórmula de contraste de WCAG 2. La letra se toma como el píxel más lejano del fondo dentro del botón.
import json, os
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(D+'/posiciones.json'))
def lum(c):
    def f(v):
        v/=255; return v/12.92 if v<=0.03928 else ((v+0.055)/1.055)**2.4
    return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])
def ratio(a,b):
    x,y=sorted((lum(a),lum(b)),reverse=True); return (x+0.05)/(y+0.05)
def letra(im,r,fondo):
    mejor=(1,fondo)
    for y in range(r[1]*2+8,r[3]*2-8,1):
        for x in range(r[0]*2+8,r[2]*2-8,1):
            c=im.getpixel((x,y)); k=ratio(c,fondo)
            if k>mejor[0]: mejor=(k,c)
    return mejor
for k in ('440-dia','320-dia','440-noche'):
    s=P['seg-'+k]; im=Image.open(D+'/capturas/c-bv-ingreso-prop-semana-'+k+'.png').convert('RGB')
    y=s['on'][1]*2+12; on=im.getpixel((s['on'][0]*2+24,y)); off=im.getpixel((s['off'][0]*2+24,y))  # arriba a la izquierda de cada botón, donde no hay letra
    lo,co=letra(im,s['on'],on); lf,cf=letra(im,s['off'],off)
    print(k,'| marcada',on,'| barra',off,'| marcada contra barra %.2f:1'%ratio(on,off),'| letra marcada',co,'%.2f:1'%lo,'| letra sin marcar',cf,'%.2f:1'%lf)
