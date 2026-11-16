# Hoja de contacto: dos columnas con banda arriba (antes | después) y una fila por hoja.
# uso: python3 filas.py salida.png "RótuloA|RótuloB" "rutaA|rutaB|alto_css" ...   (recorta cada panel desde arriba hasta alto_css)
import sys
from PIL import Image, ImageDraw, ImageFont
FP='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; CREMA=(246,241,231); TINTA=(37,43,58); IND=(48,77,181)
out=sys.argv[1]; la,lb=sys.argv[2].split('|'); R=[]
for a in sys.argv[3:]:
    pa,pb,h=a.split('|'); h=int(float(h)*2); A=Image.open(pa).convert('RGB'); B=Image.open(pb).convert('RGB')
    R.append((A.crop((0,0,A.width,min(h,A.height))),B.crop((0,0,B.width,min(h,B.height))),h))
import os,sys as _s; _s.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','t1')); import banda
W=880; G=20; GF=24
_d=ImageDraw.Draw(Image.new('RGB',(10,10))); BL=[banda.partir(_d,t,W) for t in (la,lb)]; B_=banda.alto(max(len(b[1]) for b in BL))
H=B_+sum(r[2] for r in R)+GF*(len(R)-1)
c=Image.new('RGB',(W*2+G,H),CREMA); d=ImageDraw.Draw(c)
for (x,col),(f,L) in zip(((0,TINTA),(W+G,IND)),BL): banda.pintar(d,x,W,B_,col,f,L)
y=B_
for A,B,h in R:
    c.paste(A,(0,y)); c.paste(B,(W+G,y)); y+=h+GF
c.save(out); print(out,c.size)
