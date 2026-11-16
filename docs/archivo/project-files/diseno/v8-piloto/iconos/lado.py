# Une las capturas de cada lugar en UNA imagen: columnas = hoy y cada opción, filas = día y noche; letra grande dentro (regla de Wil).
# Uso: python3 lado.py  → lado/<lugar>.png
import os
from PIL import Image, ImageDraw, ImageFont
B=os.path.dirname(os.path.abspath(__file__)); C=os.path.join(B,'capturas'); O=os.path.join(B,'lado')
F=lambda s,w='Bold': ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
INDIGO=(48,77,181); TINTA=(37,43,58); PAPEL=(246,241,231); GRIS=(120,124,135)
LUG=[('banner','1',[('hoy','Hoy (v8)'),('mapa','Mapa'),('tarjetas','Tarjetas'),('sin','Sin dibujo')],None),
     ('paso1','2',[('hoy','Hoy (v8)'),('mapa','Mapa'),('tarjetas','Tarjetas'),('sin','Sin dibujo')],1500),
     ('consejo','3',[('hoy','Hoy (v8)'),('chorreador','Chorreador'),('taza','Taza'),('sin','Sin dibujo')],None),
     ('aviso','4',[('hoy','Hoy (v8)'),('tarrito','Tarrito del juego'),('sin','Sin dibujo')],None),
     ('album','5',[('hoy','Se queda igual')],1500),('sticker','6',[('hoy','Se queda igual')],1500)]
LET='ABCD'
for k,num,ops,alto in LUG:
    filas=[]
    for tema,nt in [('dia','Día'),('noche','Noche')]:
        ims=[]
        for op,_ in ops:
            im=Image.open(os.path.join(C,f'{k}-{op}-{tema}.png')).convert('RGB')
            if alto and im.height>alto: im=im.crop((0,0,im.width,alto))
            ims.append(im)
        filas.append((nt,ims))
    cw=880; gap=32; head=230; rowlab=70
    H=head+sum(rowlab+max(i.height for i in ims)+gap for _,ims in filas)
    W=len(ops)*cw+(len(ops)-1)*gap
    c=Image.new('RGB',(W,H),PAPEL); d=ImageDraw.Draw(c)
    for j,(op,nombre) in enumerate(ops):
        x=j*(cw+gap)
        code='HOY' if op=='hoy' else num+LET[j-1]
        if k in('album','sticker'): code=num
        f=F(120); tw=d.textlength(code,font=f)
        fill=GRIS if op=='hoy' else INDIGO
        d.rounded_rectangle((x+cw/2-tw/2-40,16,x+cw/2+tw/2+40,160),radius=36,fill=fill)
        d.text((x+cw/2,88),code,font=f,fill='white',anchor='mm')
        d.text((x+cw/2,200),nombre,font=F(52,'SemiBold'),fill=TINTA,anchor='mm')
    y=head
    for nt,ims in filas:
        d.text((8,y+34),nt,font=F(44,'SemiBold'),fill=GRIS,anchor='lm'); y+=rowlab
        for j,im in enumerate(ims): c.paste(im,(j*(cw+gap),y))
        y+=max(i.height for i in ims)+gap
    s=min(1,2400/W); c=c.resize((int(W*s),int(H*s)),Image.LANCZOS)
    c.save(os.path.join(O,f'{num}-{k}.png'),optimize=True); print(k,c.size)
