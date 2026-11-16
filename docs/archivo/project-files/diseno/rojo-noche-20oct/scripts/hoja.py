# Junta hoy, A, B y C lado a lado con la letra encima.
import os,glob
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__));C=os.path.join(H,'..','capturas')
fs=glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)
fb=ImageFont.truetype(fs[0],64) if fs else ImageFont.load_default(64)
fn=ImageFont.truetype(fs[0].replace('-Bold',''),38) if fs else ImageFont.load_default(38)
L=[('HOY','hoy','#F08A82 + blanco: 2,42:1'),('A','a','#E32C1E + blanco: 4,52:1'),('B','b','#F08A82 + tinta #202532: 6,31:1'),('C','c','#B3261E + blanco + borde: 6,54:1')]
ims=[Image.open(os.path.join(C,f+'.png')).convert('RGB') for _,f,_ in L]
w,h=ims[0].size;s=0.5;W,Hh=int(w*s),int(h*s);top=170;gap=24
out=Image.new('RGB',(4*W+5*gap,Hh+top+gap),(14,16,22));d=ImageDraw.Draw(out)
for i,((t,_,sub),im) in enumerate(zip(L,ims)):
    x=gap+i*(W+gap);out.paste(im.resize((W,Hh),Image.LANCZOS),(x,top))
    d.text((x+10,16),t,font=fb,fill=(246,241,231));d.text((x+10,102),sub,font=fn,fill=(207,210,220))
out.save(os.path.join(H,'..','capturas','hoja.png'));print(out.size)
