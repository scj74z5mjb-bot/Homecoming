# Paso 2: de la casa integrada (casa_canoa.py) se toma SOLO lo que cambió de verdad (canoa, bajante,
# piecita quitada) más un margen; todo lo demás vuelve a ser el píxel original aprobado.
import sys, numpy as np
from PIL import Image
from scipy import ndimage
def hacer(orig, integrada, out, margen=8):
    o=np.asarray(Image.open(orig).convert('RGBA')).astype(float)
    n=np.asarray(Image.open(integrada).convert('RGBA')).astype(float)
    pap=np.array([246,241,231.])
    onp=lambda x: x[...,:3]*x[...,3:]/255+pap*(1-x[...,3:]/255)
    d=np.abs(onp(n)-onp(o)).max(2)
    op=ndimage.binary_opening(d>60,iterations=2)          # piezas con cuerpo, no las líneas corridas 1 px
    lab,k=ndimage.label(op); sz=ndimage.sum(op,lab,range(1,k+1))
    zona=np.isin(lab,1+np.flatnonzero(sz>=150))
    zona=ndimage.binary_dilation(zona,iterations=int(margen))
    zona|=(np.abs(n[...,3]-o[...,3])>40)                  # lo que ganó o perdió recorte (punta de canoa, piecita)
    H,W=o.shape[:2]                                         # la caja de la piecita del alero izquierdo (como en casa_canoa.py)
    zona[round(385*H/900):round(425*H/900),round(60*W/1200):round(107*W/1200)]=True
    zona=ndimage.binary_dilation(zona,iterations=2)
    t=np.clip(ndimage.distance_transform_edt(zona)/3,0,1)[...,None]   # fundido de 3 px en el borde
    r=n*t+o*(1-t)
    # orilla de afuera dentro de la zona: si quedó clara (fondo de Weave mezclado), se vuelve tinta
    # con la misma opacidad, para que sobre el fondo oscuro no se vea un filito gris
    orilla=zona&(r[...,3]>0)&ndimage.binary_dilation(r[...,3]<10,iterations=1)
    lum=r[...,:3].mean(2); clara=orilla&(lum>100)
    r[clara,:3]=[37,43,58]
    print('orilla clara a tinta',int(clara.sum()))
    Image.fromarray(r.clip(0,255).astype(np.uint8),'RGBA').save(out)
    print(out,'zona px',int(zona.sum()))
if __name__=='__main__': hacer(*sys.argv[1:4])
