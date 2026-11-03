import sys
from PIL import Image
S=sys.argv[1]; D=S+'/shots3'; O=S+'/pag2/img'
def cut(f,y0,y1,w=None):
  im=Image.open(f'{D}/{f}.png').convert('RGB'); c=im.crop((0,y0,im.width,min(y1,im.height)))
  if w: c=c.resize((w,round(c.height*w/c.width)),Image.LANCZOS)
  return c
def pair(name,a,b,y0,y1,HW=520,bg='#d9d4c8'):
  A=cut(a,y0,y1,HW);B=cut(b,y0,y1,HW);g=16;o=Image.new('RGB',(HW*2+g,max(A.height,B.height)),bg);o.paste(A,(0,0));o.paste(B,(HW+g,0));o.save(f'{O}/{name}.jpg',quality=85);print(name,o.size)
def solo(name,a,y0,y1,w=880):
  A=cut(a,y0,y1,w);A.save(f'{O}/{name}.jpg',quality=85);print(name,A.size)
# 1 rótulos a tamaño real (uno arriba del otro)
solo('r-antes','base-tab1-light-440',520,820); solo('r-despues','rotulos-tab1-light-440',520,820); solo('r-15','rotulos15-tab1-light-440',520,820)
solo('r-cajitas','base-tab0-light-440',1290,1440)
# 2 montos centrados
pair('c-deudas','base-tab1-light-440','centrar-tab1-light-440',540,1000)
pair('c-hoy','base-tab0-light-440','centrar-tab0-light-440',600,1000)
pair('c-cajitas','base-tab2-light-440','centrar-tab2-light-440',760,1100)
# 3 ritmo
pair('e-prog','base-tab3-light-440','ritmo-tab3-light-440',1100,1560)
pair('e-plata','base-tab2-light-440','ritmo-tab2-light-440',3300,3760)
# contexto
for v in ('base','ctxA','ctxB','ctxC'): solo('x-'+v,('base-tab0-light-440' if v=='base' else v+'-tab0-light-440'),1280,1880,600)
pair('x-A-noche','base-tab0-dark-440','ctxA-tab0-dark-440',1280,1880,bg='#555')
pair('x-C-noche','base-tab0-dark-440','ctxC-tab0-dark-440',1280,1880,bg='#555')
pair('x-deudas','base-tab1-light-440','ctxdeudas-tab1-light-440',440,1000)
solo('x-A-320','ctxA-tab0-light-320',1100,1900,480); solo('x-C-320','ctxC-tab0-light-320',1100,1900,480)
# juntos
for t in range(4): pair(f'j-tab{t}','base-tab%d-light-440'%t,'juntos-tab%d-light-440'%t,0,4400)
pair('j-tab0-noche','base-tab0-dark-440','juntos-tab0-dark-440',0,4400,bg='#555')
# cajas dentro de tarjetas (3 nov)
pair('s-gastos','base-tab2-light-440','sinbox-tab2-light-440',2600,3340)
pair('s-ahorro','base-tab3-light-440','sinbox-tab3-light-440',1990,2960)
pair('s-ahorro-noche','base-tab3-dark-440','sinbox-tab3-dark-440',1990,2960,bg='#555')
solo('s-ahorro-320','sinbox-tab3-light-320',1900,3000,480)
pair('s2-gastos','base-tab2-light-440','sinborde-tab2-light-440',2600,3340)
pair('s2-ahorro','base-tab3-light-440','sinborde-tab3-light-440',1990,2960)
pair('s2-ahorro-noche','base-tab3-dark-440','sinborde-tab3-dark-440',1990,2960,bg='#555')
