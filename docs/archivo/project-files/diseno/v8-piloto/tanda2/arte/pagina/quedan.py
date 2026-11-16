# Los 8 lugares donde el dibujo se queda, como están en la 7.114. Dos columnas; cada celda con su nombre debajo, en letra grande.
import sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad/t1'); import banda
L='/mnt/project-files/diseno/v8-piloto/tanda2/arte/capturas/lugares/'
FP='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; CREMA=(246,241,231); TINTA=(37,43,58)
# (archivo, nombre en dos líneas, y0, y1) en px de CSS
cel=[('bienvenida',['La casa de','la bienvenida'],70,390),('puerta',['La puerta de','tus horas'],90,410),('tarjeta-arma',['La tarjeta','«Armá tu plan»'],128,404),('arma-paso0',['El primer paso de','«Armá tu plan»'],76,356),('taza',['La taza,','después de pagar'],636,792),('aviso-logro',['El aviso','«Logro nuevo»'],676,956),('album',['Los stickers','de tu álbum'],60,380),('sticker',['Un sticker','de cerca'],400,720)]
if len(sys.argv)>1:
    k=sys.argv[1]; cel=[c if c[0]!=k else (c[0],c[1],int(sys.argv[2]),int(sys.argv[3])) for c in cel]
W=880;HC=640;G=20;E=170
d0=ImageDraw.Draw(Image.new('RGB',(9,9))); t='Se quedan (así están hoy)'; f,Lb=banda.partir(d0,t,W*2+G); B=banda.alto(len(Lb))
rows=4; H=B+rows*(HC+E)+(rows-1)*G
c=Image.new('RGB',(W*2+G,H),CREMA); d=ImageDraw.Draw(c); banda.pintar(d,0,W*2+G,B,TINTA,f,Lb)
f2=ImageFont.truetype(FP,56)
for i,(k,n,y0,y1) in enumerate(cel):
    im=Image.open(L+k+'-440-dia-app.png').convert('RGB').crop((0,y0*2,880,y1*2))
    x=(i%2)*(W+G); y=B+(i//2)*(HC+E+G)
    d.rectangle((x,y,x+W,y+HC),fill=im.getpixel((4,4))); c.paste(im,(x,y+(HC-im.height)//2))
    d.rectangle((x,y+HC,x+W,y+HC+E),fill=(255,255,255))
    for j,l in enumerate(n): d.text((x+28,y+HC+E/2-33+j*66),l,font=f2,fill=TINTA,anchor='lm')
c.save('9-se-quedan.png'); print(c.size)
c.resize((c.width//2,c.height//2)).save('vista-quedan.jpg',quality=80)
