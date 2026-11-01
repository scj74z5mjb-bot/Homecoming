import sys
from PIL import Image,ImageDraw
names=sys.argv[2:]; out=sys.argv[1]
ims=[Image.open(n).convert('RGB') for n in names]
w=ims[0].width//3;h=ims[0].height//3
c=Image.new('RGB',(len(ims)*(w+16),h),'white')
for i,im in enumerate(ims): c.paste(im.resize((w,h)),(i*(w+16),0))
c.save(out,quality=82)
