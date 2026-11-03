# Casa de la bienvenida con canoa: usa el dibujo de Weave entero (alineado 0,0 con la casa aprobada),
# con el color igualado al original. El recorte (alfa) es el del original, más lo que Weave dibujó
# por fuera (la punta de la canoa), menos la piecita suelta del alero que Weave quitó. No dibuja nada.
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
TINTA=np.array([37,43,58.])                               # línea tinta del arte (#252B3A)
def hacer(orig, weave, out, fondo='246,241,231'):
    o=np.asarray(Image.open(orig).convert('RGBA')).astype(float); H,W=o.shape[:2]
    w=np.asarray(Image.open(weave).convert('RGB').resize((W,H),Image.LANCZOS)).astype(float)
    ok=(o[...,3]>250)&(np.abs(w-o[...,:3]).max(2)<40)
    wc=w.copy()
    for c in range(3):
        A=np.vstack([w[...,c][ok],np.ones(ok.sum())]).T
        k,b=np.linalg.lstsq(A,o[...,c][ok],rcond=None)[0]; wc[...,c]=w[...,c]*k+b
    papel=np.array([float(v) for v in fondo.split(',')])  # fondo sobre el que se le dio la casa a Weave
    dist=np.abs(w-papel).max(2)
    # fondo de Weave = lo que se llega desde la orilla sin cruzar una línea de tinta
    linea=dist>60
    lab,_=ndimage.label(~linea)
    orilla=np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])); orilla=orilla[orilla>0]
    fuera=np.isin(lab,orilla)
    cerca=ndimage.binary_dilation(o[...,3]>0,iterations=20)
    dentro=cerca&~fuera                                    # lo que Weave dibujó, cerrado por su línea
    # fuera del recorte original solo entran piezas con cuerpo (la punta de la canoa), no la rayita de 1 px
    # donde la línea de Weave queda corrida un pixel
    # y solo por el lado de afuera de la casa: los huecos del recorte (el corredor) siguen transparentes
    lab0,_=ndimage.label(o[...,3]<230)
    b0=np.unique(np.concatenate([lab0[0],lab0[-1],lab0[:,0],lab0[:,-1]])); b0=b0[b0>0]
    afuera=ndimage.binary_dilation(np.isin(lab0,b0),iterations=3)
    nuevo=dentro&(o[...,3]<230)&afuera
    cuerpo=ndimage.binary_dilation(ndimage.binary_opening(nuevo,iterations=2),iterations=3)&nuevo
    dentro=(dentro&(o[...,3]>=230))|cuerpo
    a=o[...,3].copy(); rgb=o[...,:3].copy()
    usar=((o[...,3]>=230)&~fuera)|dentro                  # aquí manda el dibujo de Weave; donde Weave muestra fondo, queda el original
    rgb[usar]=wc[usar]; a[dentro]=255
    # orilla suave de lo nuevo (fuera del recorte original): tinta con alfa, sin halo del fondo
    halo=cerca&fuera&(o[...,3]==0)&(dist>12)&ndimage.binary_dilation(dentro&(o[...,3]==0),iterations=2)
    al=np.clip(np.abs(w-papel).sum(2)/np.abs(TINTA-papel).sum(),0,1)
    a[halo]=255*al[halo]; rgb[halo]=TINTA
    # la piecita suelta del alero izquierdo: donde Weave ya la quitó (ahí muestra fondo), se quita
    y0,y1,x0,x1=[round(v*f) for v,f in zip((385,425,60,107),(H/900,H/900,W/1200,W/1200))]
    caja=np.zeros((H,W),bool); caja[y0:y1,x0:x1]=True
    a=np.where(caja&fuera,0,a)
    caja2=caja.copy(); caja2[:round(389*H/900)]=False         # sin tocar el sofito gris de arriba
    gris=caja2&~fuera&(w.mean(2)>60)                       # la orilla de la pared donde estaba la pieza: tinta con alfa
    a[gris]=255*al[gris]; rgb[gris]=TINTA
    Image.fromarray(np.dstack([rgb,a]).clip(0,255).astype(np.uint8),'RGBA').save(out)
    print(out,'ajuste',int(ok.sum()),'nuevos',int((dentro&(o[...,3]==0)).sum()),'halo',int(halo.sum()))
if __name__=='__main__': hacer(*sys.argv[1:5])
