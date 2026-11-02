import sys
from PIL import Image, ImageDraw, ImageFont
S=sys.argv[1]; D=S+'/shots2'; O=S+'/pag/img'
HW=520
def half(path,y0,y1):
  im=Image.open(path).convert('RGB'); y1=min(y1,im.height); c=im.crop((0,y0,im.width,y1))
  return c.resize((HW,round(c.height*HW/c.width)),Image.LANCZOS)
def pair(name,tab,y0,y1,var,theme='light'):
  a=half(f'{D}/base-tab{tab}-{theme}.png',y0,y1); b=half(f'{D}/{var}-tab{tab}-{theme}.png',y0,y1)
  g=16; out=Image.new('RGB',(HW*2+g,max(a.height,b.height)),'#8a8a8a' if theme=='dark' else '#d9d4c8')
  out.paste(a,(0,0)); out.paste(b,(HW+g,0)); out.save(f'{O}/{name}.jpg',quality=84); print(name,out.size)
def solo(name,tab,y0,y1,theme='light'):
  a=half(f'{D}/base-tab{tab}-{theme}.png',y0,y1); a.save(f'{O}/{name}.jpg',quality=84); print(name,a.size)
pair('p1-rotulos',2,520,1720,'rotulos')
solo('p2-espacio',0,1140,2320)
pair('p3-radios',3,2040,2920,'radios')
solo('p4-anidadas',2,2600,3320)
pair('p5-pesos',1,160,1080,'pesos')
solo('p5-pro',2,3460,3640)
pair('p6-acento',0,960,1300,'acento')
pair('todo-dia',0,0,2900,'todo')
pair('todo-noche',0,0,2900,'todo','dark')
pair('todo-plata-dia',2,0,3940,'todo')
