# Arma UNA imagen con varios paneles lado a lado, cada uno con su banda y su nombre completo.
# uso: python3 paneles.py salida.png "Rótulo|color|ruta[|y0,y1]" ...   color: a (tinta, antes) o d (índigo, después/opción); y0,y1 en px de CSS para recortar
import sys
from PIL import Image, ImageDraw, ImageFont
FP='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; CREMA=(246,241,231); COL={'a':(37,43,58),'d':(48,77,181)}
out=sys.argv[1]; P=[]
for a in sys.argv[2:]:
    x=a.split('|'); im=Image.open(x[2]).convert('RGB')
    if len(x)>3:
        y0,y1=[int(float(v)*2) for v in x[3].split(',')]; im=im.crop((0,y0,im.width,min(y1,im.height)))
    P.append((x[0],COL[x[1]],im))
import os,sys as _s; _s.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import banda
G=20; W=sum(p[2].width for p in P)+G*(len(P)-1)
_d=ImageDraw.Draw(Image.new('RGB',(10,10))); BL=[banda.partir(_d,p[0],p[2].width) for p in P]; B=banda.alto(max(len(b[1]) for b in BL)); H=B+max(p[2].height for p in P)
c=Image.new('RGB',(W,H),CREMA); d=ImageDraw.Draw(c); x=0
for (t,col,im),(f,L) in zip(P,BL):
    banda.pintar(d,x,im.width,B,col,f,L); c.paste(im,(x,B))
    if B+im.height<H: c.paste(im.crop((0,im.height-2,im.width,im.height-1)).resize((im.width,H-B-im.height)),(x,B+im.height))  # el panel más corto sigue con su propio fondo, no con crema
    x+=im.width+G
c.save(out); print(out,c.size)
