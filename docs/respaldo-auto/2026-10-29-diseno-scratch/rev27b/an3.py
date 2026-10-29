import sys, numpy as np
from PIL import Image
from itertools import combinations
from collections import Counter
DIA={'ink':(37,43,58),'indigo':(48,77,181),'celeste':(219,229,241),'apricot':(242,169,126),'peach':(248,220,200),'paper':(246,241,231)}
NOCHE={'ink':(246,241,231),'indigo':(45,82,182),'celeste':(49,64,94),'apricot':(245,175,128),'peach':(250,220,194),'paper':(247,242,235)}
def segdist(c,P):
    D=np.array(list(P.values()),float); best=np.full(len(c),1e9)
    for i,j in combinations(range(6),2):
        A,v=D[i],D[j]-D[i]; t=np.clip(((c-A)@v)/(v@v),0,1)[:,None]; r=np.linalg.norm(c-(A+t*v),axis=1); best=np.minimum(best,r)
    return best
for tag in ['cards-C_tarjetero','lamp-B_tenis']:
    d=np.asarray(Image.open(f'{sys.argv[1]}/{tag}.png').convert('RGBA')).astype(float)
    n=np.asarray(Image.open(f'{sys.argv[2]}/{tag}.png').convert('RGBA')).astype(float)
    m=d[...,3]>200
    r=segdist(d[m][:,:3],DIA)
    print(tag,'DAY dist to palette segments: median %.1f p90 %.1f p99 %.1f max %.1f; >30: %.1f%%'%(np.median(r),np.percentile(r,90),np.percentile(r,99),r.max(),100*(r>30).mean()))
    far=d[m][r>30][:,:3].astype(int)
    c=Counter(map(tuple,(far//8*8)))
    print('   far colors (quantized):',[('#%02X%02X%02X'%k,v) for k,v in c.most_common(6)])
    ch=(np.abs(d[...,:3]-n[...,:3]).sum(-1)>0)&m
    rn=segdist(n[ch][:,:3],NOCHE)
    print(tag,'NIGHT changed px dist to NOCHE segments: median %.1f p90 %.1f max %.1f; >30: %.1f%%'%(np.median(rn),np.percentile(rn,90),rn.max(),100*(rn>30).mean()))
    # night full-image: any pixel darker than navy-ish bg on the outer ring? check ring luminance
    from scipy import ndimage as nd
    sil=nd.binary_fill_holes(nd.binary_closing(d[...,3]>128,iterations=6))
    dist=nd.distance_transform_edt(sil)
    ring=m&(dist<=3)
    lum=lambda a:(0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2])
    ln=lum(n[ring]); ld=lum(d[ring])
    print(tag,'outer ring (<=3px) luminance night: median %.0f p10 %.0f min %.0f ; day median %.0f'%(np.median(ln),np.percentile(ln,10),ln.min(),np.median(ld)))
    print(tag,'ring px with night lum<80: %.1f%%'%(100*(ln<80).mean()))
