import numpy as np
from PIL import Image
from scipy import ndimage
D='/mnt/project-files/diseno/audio-27oct/tarjeteros/'
for k in ['E_librito','F_parado','G_elastico']:
    a=np.array(Image.open(D+'cards-%s.png'%k).convert('RGBA')).astype(int); al=a[...,3]
    holes,hn=ndimage.label(al==0)
    border=set(np.unique(np.concatenate([holes[0],holes[-1],holes[:,0],holes[:,-1]])))
    sizes=ndimage.sum(np.ones_like(al),holes,range(1,hn+1))
    out=[]
    for i,s in enumerate(sizes,1):
        if i in border or s<15: continue
        ys,xs=np.where(holes==i); out.append((int(s),int(xs.mean()),int(ys.mean())))
    out.sort(reverse=True); print(k,'holes>=15px',len(out),out[:10])
