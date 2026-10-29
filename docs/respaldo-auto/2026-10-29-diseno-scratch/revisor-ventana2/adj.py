import numpy as np
from PIL import Image
from scipy import ndimage
f=np.asarray(Image.open('final-1649.png').convert('RGBA')).astype(int); s=np.asarray(Image.open('/mnt/project-files/diseno/franjas-26oct/hoy-noche/regenerada/noche-4.png').convert('RGB')).astype(int)
d=np.abs(f[...,:3]-s).max(-1)>0; d[:,1816:1886]=False
trans=f[...,3]==0; cerca=ndimage.binary_dilation(trans,iterations=2)
print('cambios fuera de la franja:',d.sum(),'a ≤2 px de transparente:',(d&cerca).sum(),'lejos:',(d&~cerca).sum())
ys,xs=np.where(d&~cerca); print('lejos:',list(zip(ys[:20],xs[:20])))
# y en la franja, fuera de las filas 297-1331 de la jamba
d2=np.abs(f[...,:3]-s).max(-1)>0; d2[:,:1816]=False; d2[:,1886:]=False; d2[297:1332]=False
print('cambios en la franja fuera de filas 297-1331:',d2.sum(),'a ≤2 px de transparente:',(d2&cerca).sum())
