import sys, numpy as np
from PIL import Image
from collections import Counter
PAL={'ink':(0x25,0x2B,0x3A),'indigo':(0x30,0x4D,0xB5),'celeste':(0xDB,0xE5,0xF1),'apricot':(0xF2,0xA9,0x7E),'peach':(0xF8,0xDC,0xC8),'paper':(0xF6,0xF1,0xE7)}
for p in sys.argv[1:]:
    a=np.asarray(Image.open(p).convert('RGBA')).astype(int); op=a[...,3]>128; c=a[...,:3][op]
    dd=np.stack([np.abs(c-np.array(v)).max(-1) for v in PAL.values()],1).min(1)
    far=c[dd>40]; q=(far//20*20)
    print(p.split('/')[-1],'lejos>40: %.3f'%(dd>40).mean(), Counter(map(tuple,q.tolist())).most_common(6))
    g=op&(a[...,1]>a[...,0]+15)&(a[...,1]>a[...,2]+15); print('   verdosos(+15):',int(g.sum()))
