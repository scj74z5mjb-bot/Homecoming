# Canto gris: en el anillo exterior del sticker (hasta 1,5 % del lado hacia adentro desde el contorno),
# cuántos píxeles opacos son grises/oscuros en vez del blanco papel. Más: cuánto del cuadro llena.
import sys, numpy as np
from PIL import Image, ImageFilter
for f in sys.argv[1:]:
    im=Image.open(f).convert('RGBA'); n=im.width
    a=np.asarray(im).astype(int); r,g,b,al=a[...,0],a[...,1],a[...,2],a[...,3]
    k=max(3,int(n*0.015))|1
    m=Image.fromarray(((al>128)*255).astype('uint8'))
    ero=np.asarray(m.filter(ImageFilter.MinFilter(k)))>0
    anillo=(al>=247)&~ero
    L=0.2126*r+0.7152*g+0.0722*b
    gris=anillo&(L<215)
    ys,xs=np.nonzero(al>8)
    w=(xs.max()-xs.min()+1)/n; h=(ys.max()-ys.min()+1)/n
    mg=min(xs.min(),ys.min(),n-1-xs.max(),n-1-ys.max())/n
    print(f.split('/')[-1],'anillo_gris=%.1f%%'%(100*gris.sum()/max(1,anillo.sum())),'ancho=%.0f%%'%(100*w),'alto=%.0f%%'%(100*h),'margen=%.1f%%'%(100*mg))
