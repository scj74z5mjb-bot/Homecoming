# Pantalla de inicio de mentira (no es iOS): fondo de día y de noche, íconos grises de relleno y el de Homecoming con máscara redondeada.
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D=os.path.dirname(os.path.abspath(__file__)); O=f'{D}/op'
K=3  # 3 px por punto (iPhone)
W,H=440*K,520*K; ICON=62*K; RAD=int(ICON*0.2237)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; F=ImageFont.truetype(FB,int(11.5*K)); FT=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(15*K))
def fondo(noche):
  im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
  a,b=((24,30,58),(70,52,96)) if noche else ((168,204,232),(246,214,186))
  for y in range(H): t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3)))
  return im
def mask(): m=Image.new('L',(ICON,ICON),0); ImageDraw.Draw(m).rounded_rectangle((0,0,ICON-1,ICON-1),RAD,fill=255); return m
def pantalla(op,noche):
  im=fondo(noche); d=ImageDraw.Draw(im); M=mask()
  gx=[int(W*(i+0.5)/4-ICON/2) for i in range(4)]; gy=[60*K+r*100*K for r in range(4)]
  rel=(110,118,130) if noche else (232,232,236)
  for r in range(4):
    for c in range(4):
      x,y=gx[c],gy[r]
      if (r,c)==(1,1):
        ic=Image.open(f'{O}/{op}-1024.png').resize((ICON,ICON),Image.LANCZOS); im.paste(ic,(x,y),M); lab='Homecoming'
      else:
        im.paste(Image.new('RGB',(ICON,ICON),rel),(x,y),M); lab='App'
      tw=d.textlength(lab,font=F); d.text((x+ICON/2-tw/2,y+ICON+6*K),lab,fill=(255,255,255),font=F)
  return im
for op in ('A','B','C','D','hoy'):
  for n in (0,1): pantalla(op,n).save(f'{O}/casa-{op}-{"noche" if n else "dia"}.png')
# hoja comparativa: por opción, 180 px y las dos pantallas recortadas a las dos primeras filas
lab={'A':'A · La H de la app, fondo papel','B':'B · La H, fondo índigo','C':'C · La H con colores de noche','D':'D · La h con puerta, fondo índigo','hoy':'Hoy · el ícono viejo'}
cols=[]
for op in ('A','B','C','D','hoy'):
  big=Image.open(f'{O}/{op}-180.png')
  dia=Image.open(f'{O}/casa-{op}-dia.png').crop((0,40*K,W,252*K)); noc=Image.open(f'{O}/casa-{op}-noche.png').crop((0,40*K,W,252*K))
  cw=W; ch=60+200+20+dia.height+20+noc.height
  c=Image.new('RGB',(cw,ch),(22,26,36)); dd=ImageDraw.Draw(c); dd.text((10,14),lab[op],fill=(236,238,244),font=FT)
  c.paste(big,(10,70)); dd.text((210,140),'180 px',fill=(170,176,190),font=F)
  c.paste(dia,(0,280)); c.paste(noc,(0,300+dia.height)); cols.append(c)
S=Image.new('RGB',(sum(c.width for c in cols)+30*4,cols[0].height),(22,26,36)); x=0
for c in cols: S.paste(c,(x,0)); x+=c.width+30
S.save(f'{D}/iconos-opciones.jpg',quality=86); print(S.size)
# versión vertical para verla en el teléfono: una fila por opción
filas=[]
for op in ('A','B','C','D','hoy'):
  big=Image.open(f'{O}/{op}-180.png')
  dia=Image.open(f'{O}/casa-{op}-dia.png').crop((0,40*K,W,252*K)); noc=Image.open(f'{O}/casa-{op}-noche.png').crop((0,40*K,W,252*K))
  dia=dia.resize((dia.width//2,dia.height//2),Image.LANCZOS); noc=noc.resize((noc.width//2,noc.height//2),Image.LANCZOS)
  f=Image.new('RGB',(200+dia.width+20+noc.width,60+max(200,dia.height)),(22,26,36)); dd=ImageDraw.Draw(f)
  dd.text((10,12),lab[op],fill=(236,238,244),font=FT); f.paste(big,(10,60)); f.paste(dia,(200,60)); f.paste(noc,(220+dia.width,60)); filas.append(f)
V=Image.new('RGB',(filas[0].width,sum(f.height for f in filas)+20*4),(22,26,36)); y=0
for f in filas: V.paste(f,(0,y)); y+=f.height+20
V.save(f'{D}/iconos-opciones.jpg',quality=88); print(V.size)
