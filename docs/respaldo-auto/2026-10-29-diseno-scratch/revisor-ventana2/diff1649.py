import numpy as np
from PIL import Image
from scipy import ndimage
F='final-1649.png'; SRC='/mnt/project-files/diseno/franjas-26oct/hoy-noche/regenerada/noche-4.png'
f=np.asarray(Image.open(F).convert('RGBA')).astype(int); s=np.asarray(Image.open(SRC).convert('RGB')).astype(int)
d=np.abs(f[...,:3]-s).max(-1)>0
lab,k=ndimage.label(d); print('componentes de cambio RGB vs src:',k)
rows=[]
for i,sl in enumerate(ndimage.find_objects(lab),1):
    m=lab[sl]==i; n=int(m.sum())
    src_c=s[sl][m].mean(0).round(); fin_c=f[sl][m][:,:3].mean(0).round(); al=f[sl][m][:,3].mean().round()
    rows.append((n,sl[0].start,sl[0].stop,sl[1].start,sl[1].stop,tuple(src_c),tuple(fin_c),al))
rows.sort(key=lambda r:-r[0])
for r in rows[:25]: print('  px',r[0],'y',r[1],r[2],'x',r[3],r[4],'src',r[5],'->',r[6],'alfa',r[7])
print('fuera de x1816-1886:',sum(r[0] for r in rows if r[4]<=1816 or r[3]>=1886),'px en',sum(1 for r in rows if r[4]<=1816 or r[3]>=1886),'componentes')
# compare with my old derived crops? not possible; instead list changed px in semi-transparent
semi=(f[...,3]>0)&(f[...,3]<255)&d; ys,xs=np.where(semi); print('semi cambiados',len(ys),'y',ys.min(),ys.max(),'x',xs.min(),xs.max())
