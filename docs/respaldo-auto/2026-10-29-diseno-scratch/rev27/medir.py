import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
PAL={'ink':(0x25,0x2B,0x3A),'indigo':(0x30,0x4D,0xB5),'celeste':(0xDB,0xE5,0xF1),'apricot':(0xF2,0xA9,0x7E),'peach':(0xF8,0xDC,0xC8),'paper':(0xF6,0xF1,0xE7)}
NOCHE={'ink':(246,241,231),'indigo':(45,82,182),'celeste':(49,64,94),'apricot':(245,175,128),'peach':(250,220,194),'paper':(247,242,235)}
for p in sys.argv[1:]:
    im=Image.open(p); a=np.asarray(im.convert('RGBA'))
    al=a[...,3]; rgb=a[...,:3].astype(int)
    H,W=al.shape
    op=al>128
    ys,xs=np.where(op)
    bb=(xs.min(),ys.min(),xs.max(),ys.max()) if len(xs) else None
    # specks: connected components of alpha>24 that are small
    lab,n=nd.label(al>24)
    sizes=nd.sum(np.ones_like(lab),lab,range(1,n+1)) if n else []
    small=[int(s) for s in sizes if s<400]
    # edge touch
    edge=int(op[0].any() or op[-1].any() or op[:,0].any() or op[:,-1].any())
    # green pixels: g dominant, opaque
    g=op&(rgb[...,1]>rgb[...,0]+25)&(rgb[...,1]>rgb[...,2]+25)
    # paper-like pixels opaque (possible leftover paper)
    pap=op&(np.abs(rgb-np.array(PAL['paper'])).max(-1)<14)
    # halo: semi-transparent pixels that are light
    semi=(al>24)&(al<200)
    halo=semi&(rgb.sum(-1)>650)
    # distance of opaque pixels to nearest palette color (day and night)
    c=rgb[op]
    def mind(P):
        d=np.stack([np.abs(c-np.array(v)).max(-1) for v in P.values()],1)
        return d.min(1), np.array(list(P))[d.argmin(1)]
    dd,nd_=mind(PAL); dn,nn=mind(NOCHE)
    far_day=(dd>40).mean(); far_night=(dn>40).mean()
    from collections import Counter
    print(p.split('/')[-1], im.size, im.mode, 'bbox',bb, 'margins L T R B', bb[0],bb[1],W-1-bb[2],H-1-bb[3] if bb else None)
    print('  comps>24:',n,'small(<400px):',len(small), 'edge_touch',edge,'green px',int(g.sum()),'paper-like opaque px',int(pap.sum()),'light semi (halo) px',int(halo.sum()),'semi total',int(semi.sum()))
    print('  frac opaque far from day pal(>40):%.3f  far from night pal:%.3f'%(far_day,far_night))
    print('  day-nearest counts',Counter(nd_.tolist()).most_common(6))
    print('  night-nearest counts',Counter(nn.tolist()).most_common(6))
    # alpha histogram
    print('  alpha: 0:%d 1-24:%d 25-200:%d 201-254:%d 255:%d'%((al==0).sum(),((al>0)&(al<25)).sum(),((al>=25)&(al<=200)).sum(),((al>200)&(al<255)).sum(),(al==255).sum()))
