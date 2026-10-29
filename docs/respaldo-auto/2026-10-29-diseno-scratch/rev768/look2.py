import numpy as np, os
from PIL import Image
keys=['mug','tendedero','envelope','receipt','cards','lamp']
def comp(path,bg):
    im=Image.open(path).convert('RGBA'); base=Image.new('RGBA',im.size,bg); base.alpha_composite(im); return base.convert('RGB')
# calendar: old/new night on dark
row=[comp(f'dec/calendar-night-{t}.png',(22,26,38)).resize((800,600)) for t in ('old','new')]
s=Image.new('RGB',(1600,600)); [s.paste(r,(i*800,0)) for i,r in enumerate(row)]; s.save('look/calendar-old-new-night.jpg',quality=85)
# night crops on dark at full res
for k in keys+['calendar']:
    im=Image.open(f'dec/{k}-night-new.png').convert('RGBA'); a=np.asarray(im)[...,3]; ys,xs=np.nonzero(a)
    x0,y0,x1,y1=xs.min(),ys.min(),xs.max(),ys.max()
    base=Image.new('RGBA',im.size,(22,26,38,255)); base.alpha_composite(im)
    base.crop((max(x0-10,0),max(y0-10,0),min(x1+10,1200),min(y1+10,900))).convert('RGB').save(f'look/{k}-night-new-crop.png')
# day vs night diff heat: where do they differ?
for k in keys:
    d=np.asarray(Image.open(f'dec/{k}-day-new.png').convert('RGBA')).astype(int); n=np.asarray(Image.open(f'dec/{k}-night-new.png').convert('RGBA')).astype(int)
    diff=np.abs(d[...,:3]-n[...,:3]).max(axis=2)
    print(k,'day-night rgb diff: px>40',int((diff>40).sum()),'px>100',int((diff>100).sum()),'alpha equal',bool((d[...,3]==n[...,3]).all()))
    Image.fromarray(np.clip(diff*3,0,255).astype('uint8')).resize((600,450)).save(f'look/{k}-daynight-diff.png')
