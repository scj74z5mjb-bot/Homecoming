import sys, numpy as np
from PIL import Image
from collections import Counter
d=np.asarray(Image.open(sys.argv[1]).convert('RGBA')).astype(int)
n=np.asarray(Image.open(sys.argv[2]).convert('RGBA')).astype(int)
print('size day',d.shape,'night',n.shape)
print('alpha identical:', np.array_equal(d[...,3],n[...,3]))
a=d[...,3]>0
ys,xs=np.where(a); print('bbox',xs.min(),ys.min(),xs.max(),ys.max(),'of',d.shape[1],d.shape[0])
# edge touching?
print('alpha on borders: top',d[0,:,3].max(),'bot',d[-1,:,3].max(),'left',d[:,0,3].max(),'right',d[:,-1,3].max())
def pal(img,lab):
    m=img[...,3]>200
    c=Counter(map(tuple,img[m][:,:3]))
    tot=sum(c.values())
    print(lab,'opaque px',tot,'distinct',len(c))
    for k,v in c.most_common(14): print('  #%02X%02X%02X %5.1f%%'%(k[0],k[1],k[2],100*v/tot))
pal(d,'DAY'); pal(n,'NIGHT')
# day pixels changed in night
m=d[...,3]>200
ch=(np.abs(d[...,:3]-n[...,:3]).sum(-1)>0)&m
print('changed opaque px %.1f%%'%(100*ch.sum()/m.sum()))
