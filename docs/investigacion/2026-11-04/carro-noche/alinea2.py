# Alinea por bordes (gradiente), no por color: sirve aunque la noche cambie todos los colores.
import sys, numpy as np
from PIL import Image, ImageFilter
def bordes(im):
    a=np.asarray(im.convert('L').filter(ImageFilter.FIND_EDGES)).astype(float)
    return np.clip(a/60,0,1)
def busca(inp,out,box,sxs,sys_,dxs,dys,mask=None):
    I=Image.open(inp).convert('RGB'); O=Image.open(out).convert('RGB'); W,H=I.size; x0,y0,x1,y1=box
    bi=bordes(I)[y0:y1,x0:x1]
    if mask is not None: bi=bi*mask[y0:y1,x0:x1]
    best=None
    for sx in sxs:
      for sy in sys_:
        bo=bordes(O.resize((round(W*sx),round(H*sy)),Image.LANCZOS))
        for dx in dxs:
          for dy in dys:
            a=bo[y0+dy:y1+dy,x0+dx:x1+dx]
            if a.shape!=bi.shape: continue
            s=(a*bi).sum()/np.sqrt((a*a).sum()*(bi*bi).sum())
            if best is None or s>best[0]: best=(round(s,4),round(sx,4),round(sy,4),dx,dy)
    return best
if __name__=='__main__':
    box=[int(v) for v in sys.argv[3].split(',')]
    print(busca(sys.argv[1],sys.argv[2],box,np.arange(0.99,1.0101,0.0025),np.arange(0.985,1.0051,0.0025),range(-8,9),range(-12,7)))
