import sys
from PIL import Image, ImageDraw, ImageFont
fb=sys.argv[1]; fr=sys.argv[2]
a=Image.open('fotos/hoy.png').convert('RGB'); b=Image.open('fotos/prueba.png').convert('RGB')
# recortar arriba lo que no cambia (encabezado y botones) y dejar el campo con el 1 %
y0=540; a=a.crop((0,y0,a.width,a.height)); b=b.crop((0,y0,b.width,b.height))
W=a.width; G=40; M=48; H1=310
img=Image.new('RGB',(M*2+W*2+G, H1+a.height+120),'#F6F1E7')
d=ImageDraw.Draw(img)
T=ImageFont.truetype(fb,46); S=ImageFont.truetype(fr,34); L=ImageFont.truetype(fb,36)
d.text((M,40),'«Me entra más» en dólares: ¿qué cuenta «Terminás antes»?',font=T,fill='#252B3A')
d.text((M,110),'Salario $1,700, aumento 1 %. Una tarjeta de $2,031 al 24 %, pago al mes $150.',font=S,fill='#4A5060')
d.text((M,160),'Izquierda: la v8 con H9, aún no en tu teléfono. Derecha: copia de prueba con la cuenta cambiada.',font=S,fill='#4A5060')
d.text((M,H1-58),'LA V8: la cuenta usa $8.50',font=L,fill='#A0482A')
d.text((M+W+G,H1-58),'PRUEBA: la cuenta usa los $8 que se ven',font=L,fill='#304DB5')
img.paste(a,(M,H1)); img.paste(b,(M+W+G,H1))
d.text((M,H1+a.height+30),'Fuente: la v8 con la tanda 4 de Kimi (9027bdda), reloj fijo, Chromium. No comprobado en iPhone ni en Safari/WebKit.',font=ImageFont.truetype(fr,28),fill='#4A5060')
img=img.resize((img.width//2,img.height//2),Image.LANCZOS)
img.save('h9-dolar-lado-a-lado.png',optimize=True); print(img.size)
