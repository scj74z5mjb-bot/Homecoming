# Opciones de ícono para la pantalla de inicio. A y B: la marca del encabezado de la app (CSS .brand i), dibujada con sus mismas medidas.
# D: el logo 01 de hoy con los colores invertidos (fondo índigo), recoloreado por mezcla de los 3 colores del PNG aprobado.
import numpy as np, os
from PIL import Image, ImageDraw
D=os.path.dirname(os.path.abspath(__file__)); O=f'{D}/op'
PAPEL=(0xF6,0xF1,0xE7); INDIGO=(0x30,0x4D,0xB5); APRI=(0xF1,0xB3,0x8C)
N=1024
def marca(fondo, barra, puerta, escala=0.62):
  # .brand i: barra 12×30 radio 3; puerta en x=12,y=12, 12×18, radios 3 3 8 3. Conjunto 24×30.
  ss=4; W=N*ss; im=Image.new('RGB',(W,W),fondo); d=ImageDraw.Draw(im)
  u=W*escala/30; x0=(W-24*u)/2; y0=(W-30*u)/2
  d.rounded_rectangle((x0,y0,x0+12*u,y0+30*u),radius=3*u,fill=barra)
  px,py=x0+12*u,y0+12*u; w,h=12*u,18*u
  m=Image.new('L',(W,W),0); dm=ImageDraw.Draw(m)
  dm.rounded_rectangle((px,py,px+w,py+h),radius=3*u,fill=255)
  # esquina de abajo a la derecha más redonda (8): se recorta y se vuelve a redondear
  dm.rectangle((px+w-8*u,py+h-8*u,px+w,py+h),fill=0); dm.pieslice((px+w-16*u,py+h-16*u,px+w,py+h),0,90,fill=255)
  dm.rectangle((px+w-8*u,py+h-8*u-0.5,px+w-8*u+1,py+h),fill=255); dm.rectangle((px,py+h-8*u,px+w-8*u,py+h-3*u),fill=255)
  im.paste(Image.new('RGB',(W,W),puerta),(0,0),m)
  return im.resize((N,N),Image.LANCZOS)
def recolor(src, nuevo):  # mezcla baricéntrica de papel, índigo y albaricoque
  a=np.asarray(Image.open(src).convert('RGB')).astype(float)
  C=np.array([PAPEL,INDIGO,APRI],float).T; Ci=np.linalg.pinv(np.vstack([C,np.ones(3)]))
  px=a.reshape(-1,3).T; w=Ci@np.vstack([px,np.ones(px.shape[1])]); w=np.clip(w,0,None); w/=w.sum(0)
  out=(np.array(nuevo,float).T@w).T.reshape(a.shape)
  return Image.fromarray(out.round().clip(0,255).astype(np.uint8)).resize((N,N),Image.LANCZOS)
NOCHE=(0x20,0x25,0x32); CTA_N=(0xB5,0xC6,0xFF)
# A, B y C salen de css_marca.py (el dibujo a mano de marca() dejaba una rayita; ver rayita.py)
ops={'D':recolor(f'{D}/hoy/icon-512.png',[INDIGO,PAPEL,APRI]),
     'hoy':Image.open(f'{D}/hoy/icon-512.png').convert('RGB').resize((N,N),Image.LANCZOS)}
for k,im in ops.items():
  im.save(f'{O}/{k}-1024.png'); im.resize((180,180),Image.LANCZOS).save(f'{O}/{k}-180.png')
print('ok')
