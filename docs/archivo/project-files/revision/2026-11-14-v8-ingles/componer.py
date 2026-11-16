from PIL import Image, ImageDraw, ImageFont
import sys
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def F(p,s): return ImageFont.truetype(p,s)
TINTA=(37,43,58); PAPEL=(246,241,231); INDIGO=(48,77,181); GRIS=(120,120,130)
def componer(salida, titulo, cols, filas):
    # cols: [(letra, rotulo)], filas: [(rotulo_fila, [png por columna])]
    W=880; gap=40; m=40
    ims=[[Image.open(p) for p in f[1]] for f in filas]
    alto_hdr=200; alto=m+90+alto_hdr
    for f,row in zip(filas,ims): alto+=60+max(i.height for i in row)+gap
    ancho=m*2+len(cols)*W+(len(cols)-1)*gap
    c=Image.new('RGB',(ancho,alto),PAPEL); d=ImageDraw.Draw(c)
    d.text((m,m),titulo,font=F(B,52),fill=TINTA)
    y=m+90
    for j,(L,rot) in enumerate(cols):
        x=m+j*(W+gap)
        d.rounded_rectangle([x,y,x+W,y+alto_hdr-20],radius=28,fill=INDIGO if j else TINTA)
        d.text((x+30,y+10),L,font=F(B,150),fill=(255,255,255))
        d.text((x+190,y+60),rot,font=F(B,54),fill=(255,255,255))
    y+=alto_hdr
    for (rf,_),row in zip(filas,ims):
        d.text((m,y+5),rf,font=F(R,40),fill=GRIS); y+=60
        h=max(i.height for i in row)
        for j,im in enumerate(row):
            x=m+j*(W+gap); c.paste(im,(x,y)); d.rectangle([x-2,y-2,x+im.width+1,y+im.height+1],outline=(200,195,185),width=3)
        y+=h+gap
    c.save(salida); print(salida,c.size)
D='fotos-t/'
componer('tarjeta1-textos-cortos.png','Textos en inglés más cortos (440 px)',[('R','Hoy'),('S','Propuesta')],
 [('Deudas · due on the 15th → due the 15th',[D+'t1-camino-hoy.png',D+'t1-camino-nuevo.png']),
  ('Hoy · See the 4 payments… → This month’s 4 payments',[D+'t1-focus-hoy.png',D+'t1-focus-nuevo.png']),
  ('Ajustes · What comes in each month → Money in each month',[D+'t1-salary-hoy.png',D+'t1-salary-nuevo.png']),
  ('Editar tarjeta · Minimum payment a month → Monthly minimum',[D+'t1-min-hoy.png',D+'t1-min-nuevo.png']),
  ('Armá tu plan · pregunta del ahorro',[D+'t1-wz3-hoy.png',D+'t1-wz3-nuevo.png']),
  ('Ya pagué · Is that everything… → Is that all…',[D+'t1-paq-hoy.png',D+'t1-paq-nuevo.png']),
  ('Gasto del año · The one that passed → The last one',[D+'t1-yv-hoy.png',D+'t1-yv-nuevo.png'])])
componer('tarjeta2-sin-marcas.png','Nombres sin marca en los ejemplos',[('T','Hoy (con marca)'),('U','Propuesta 1'),('V','Propuesta 2')],
 [('Ejemplo de siempre · Deudas',[D+'t2-base-hoy.png',D+'t2-base-u.png',D+'t2-base-v.png']),
  ('Ejemplo con compras a cuotas · Deudas',[D+'t2-cuotas-hoy.png',D+'t2-cuotas-u.png',D+'t2-cuotas-v.png']),
  ('Ejemplo con compras a cuotas · hoja «Tus cuotas»',[D+'t2-hoja-hoy.png',D+'t2-hoja-u.png',D+'t2-hoja-v.png'])])
componer('tarjeta3-ejemplos-ingles.png','Nombres de los ejemplos con la app en inglés',[('Y','Hoy (en español)'),('X','Traducidos')],
 [('Deudas',[D+'t3-deudas-hoy.png',D+'t3-deudas-x.png']),('Gastos del año (Marchamo y Riteve se quedan)',[D+'t3-anuales-hoy.png',D+'t3-anuales-x.png'])])
componer('tarjeta4-aguinaldo.png','«Aguinaldo» con la app en inglés',[('L','Hoy'),('K','Con explicación')],
 [('Hoy · Tus próximos pasos',[D+'t4-agui-hoy.png',D+'t4-agui-nuevo.png'])])
