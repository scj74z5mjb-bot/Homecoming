import sys
from PIL import Image
pre=sys.argv[1]; ids=sys.argv[2].split(','); out=sys.argv[3]
ims=[Image.open(f'{pre}-{i}.png') for i in ids]
W=sum(i.width for i in ims)+20*(len(ims)-1); H=max(i.height for i in ims)
o=Image.new('RGB',(W,H),'white'); x=0
for i in ims: o.paste(i,(x,0)); x+=i.width+20
o.resize((W//2,H//2)).save(out)
