# Arma las fotos de K007: hoja de colores (hoy y propuesta, 440 y 320) y dorado contra rojo con simulación de deuteranopía.
import numpy as np, os
from PIL import Image, ImageDraw, ImageFont
D=os.path.dirname(os.path.abspath(__file__))
M=np.array([[0.367322,0.860646,-0.227968],[0.280085,0.672501,0.047413],[-0.011820,0.042940,0.968881]])  # Machado 2009, deuteranopía, severidad 1
def deutan(im):
  a=np.asarray(im.convert('RGB')).astype(np.float64)/255
  lin=np.where(a<=0.04045,a/12.92,((a+0.055)/1.055)**2.4); s=np.clip(lin@M.T,0,1)
  return Image.fromarray((np.where(s<=0.0031308,s*12.92,1.055*s**(1/2.4)-0.055)*255).round().astype(np.uint8))
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28)
P=lambda f: Image.open(f'{D}/{f}').convert('RGB')
def tira(items,name,bg=(22,26,36)):
  H=max(i.height for _,i in items)+56; W=sum(i.width for _,i in items)+30*(len(items)-1)
  s=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(s); x=0
  for l,i in items: d.text((x+6,12),l,fill=(236,238,244),font=F); s.paste(i,(x,56)); x+=i.width+30
  s.save(f'{D}/{name}',quality=88); print(name,s.size)
def hoja(f,W):  # la hoja de abajo: desde el título hasta el final
  im=P(f); h=im.height; return im.crop((0,int(h*0.53) if W==440 else int(h*0.40),im.width,h))
tira([('Hoy, de noche',hoja('colores-hoy-dark-440.png',440)),('Propuesta, de noche',hoja('colores-propuesta-dark-440.png',440)),
      ('Propuesta, de día',hoja('colores-propuesta-light-440.png',440)),('Propuesta a 320, de día',hoja('colores-propuesta-light-320.png',320))],'hoja-colores.jpg')
tp=P('tuplata-dark-440.png').crop((60,820,820,1400)); de=P('deudas-dark-440.png').crop((60,900,820,1130)); dc=P('deudas-rojo-claro-440.png').crop((60,900,820,1130))
def col(a,b): c=Image.new('RGB',(a.width,a.height+20+b.height),(22,26,36)); c.paste(a,(0,0)); c.paste(b,(0,a.height+20)); return c
tira([('Así se ve',col(tp,de)),('Deuteranopía (rojo-verde)',col(deutan(tp),deutan(de)))],'dorado-rojo-noche.jpg')
tira([('Rojo de hoy',de),('Rojo más claro (#F47C7C)',dc),('Rojo más claro, deuteranopía',deutan(dc))],'rojo-claro-noche.jpg')
