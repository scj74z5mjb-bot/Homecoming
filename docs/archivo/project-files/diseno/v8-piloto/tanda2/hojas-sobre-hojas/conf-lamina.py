# Arma las láminas de las tres confirmaciones (pedido del hilo de diseño): una imagen a 440 de día y otra de noche, con el nombre completo de cada opción arriba.
# Fila 1: sobre la hoja de un gasto del año (Marchamo). Fila 2: sobre una pestaña sin hoja (Hoy); ahí «dentro de la hoja» no aplica.
# Uso: python3 conf-lamina.py   → conf/lamina-confirmaciones-440-dia.png y -noche.png
import os
from PIL import Image, ImageDraw, ImageFont
C=os.path.join(os.path.dirname(os.path.abspath(__file__)),'conf')
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',34); F2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',28)
OPC=[('crema','Confirmación crema, encima (como hoy)'),('oscura','Confirmación oscura, encima'),('dentro','Confirmación dentro de la hoja')]
for t,tn in [('dia','de día'),('noche','de noche')]:
    filas=[('hoja','Sobre la hoja de un gasto del año (Tu plata › Gastos del año › Marchamo)'),('pestana','Sobre una pestaña sin hoja (Hoy)')]
    ims={(s,o):Image.open(f'{C}/{s}-{o}-440-{t}.png') for s,_ in filas for o,_ in OPC if os.path.exists(f'{C}/{s}-{o}-440-{t}.png')}
    w,h=next(iter(ims.values())).size; G=48; TOP=70; ROW=60
    W=3*w+4*G; H=TOP+2*(ROW+h+G)
    I=Image.new('RGB',(W,H),'#FFFFFF'); d=ImageDraw.Draw(I)
    d.text((G,20),f'Tres formas de la confirmación · 440 px · {tn} · «¿Quitar Marchamo de tu plan? No anota ningún pago.»',fill='#252B3A',font=F2)
    y=TOP
    for s,sn in filas:
        d.text((G,y+10),sn,fill='#53596A',font=F2); y+=ROW
        for i,(o,on) in enumerate(OPC):
            x=G+i*(w+G)
            if (s,o) in ims: I.paste(ims[(s,o)],(x,y+50)); d.text((x,y),on,fill='#252B3A',font=F)
            else: d.text((x,y),on,fill='#9097A6',font=F); d.text((x,y+60),'No aplica: no hay hoja.',fill='#9097A6',font=F2)
        y+=h+G
    I.save(f'{C}/lamina-confirmaciones-440-{t}.png'); print('ok',t,I.size)
