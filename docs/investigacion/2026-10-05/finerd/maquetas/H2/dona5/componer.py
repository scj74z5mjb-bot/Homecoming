from PIL import Image, ImageDraw, ImageFont
SP='/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/dona5'
OUT='/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/imagenes'
B='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'; R='/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
NEG=ImageFont.truetype(B,30); SUB=ImageFont.truetype(R,19)
# 1) dona: 2×2, recorte de la hoja (título, aro y frase), a la mitad
celdas=[('afuera-light','Afuera · de día','Los 5 % afuera, en tinta'),('adentro-light','Adentro · de día','Adentro solo 36 % y 13 %'),
        ('afuera-dark','Afuera · de noche','Los 5 % afuera, en tinta clara'),('adentro-dark','Adentro · de noche','Adentro solo 8 %')]
W,H=390,495; pad=16; top=70
lien=Image.new('RGB',(pad*3+W*2,pad*3+(H+top)*2),'white'); d=ImageDraw.Draw(lien)
for k,(f,t,s) in enumerate(celdas):
    im=Image.open(f'{SP}/{f}.png').convert('RGB').crop((0,170,780,1160)).resize((W,H),Image.LANCZOS)
    x=pad+(k%2)*(W+pad); y=pad+(k//2)*(H+top+pad)
    d.text((x,y),t,font=NEG,fill='#222'); d.text((x,y+36),s,font=SUB,fill='#555')
    lien.paste(im,(x,y+top)); d.rectangle((x-1,y+top-1,x+W,y+top+H),outline='#bbb')
lien.save(f'{OUT}/h-dona5-390.jpg',quality=86,optimize=True); print('dona',lien.size)
# 2) contraste: cada color con su % en la mejor letra y la relación
def Lum(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]; f=lambda v: v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4
    r,g,b=map(f,c); return 0.2126*r+0.7152*g+0.0722*b
def cr(a,b): x,y=sorted([Lum(a),Lum(b)],reverse=True); return (x+0.05)/(y+0.05)
filas=[('De día',['#304DB5','#DC6E36','#0E9A7C','#9B4F96','#B98510'],['#FBF8F1','#252B3A'],'#FBF8F1','#252B3A'),
       ('De noche',['#4F72E8','#D66A33','#16997B','#B25CA8','#BA870F'],['#F6F1E7','#202532'],'#272E3D','#F6F1E7')]
pcts=['36%','25%','18%','13%','8%']; CW,CH=150,92; gap=12; lab=60
img=Image.new('RGB',(pad*2+5*CW+4*gap,pad+2*(lab+CH+56+pad)),'white'); d=ImageDraw.Draw(img)
BIG=ImageFont.truetype(B,34); MID=ImageFont.truetype(B,22)
y=pad
for nombre,cols,letras,fondo,tinta in filas:
    d.rectangle((0,y-6,img.width,y+lab+CH+56),fill=fondo)
    d.text((pad,y),nombre,font=NEG,fill=tinta); d.text((pad+150,y+8),'la mejor letra sobre cada color · «sí» si llega a 4,5:1',font=SUB,fill=tinta)
    for i,c in enumerate(cols):
        x=pad+i*(CW+gap); best=max(letras,key=lambda l:cr(c,l)); r=cr(c,best)
        d.rounded_rectangle((x,y+lab,x+CW,y+lab+CH),radius=12,fill=c)
        tw=d.textlength(pcts[i],font=BIG); d.text((x+(CW-tw)/2,y+lab+(CH-34)/2-2),pcts[i],font=BIG,fill=best)
        txt=f"{r:.1f}:1".replace('.',',')+(' · sí' if r>=4.5 else ' · no')
        tw=d.textlength(txt,font=MID); d.text((x+(CW-tw)/2,y+lab+CH+12),txt,font=MID,fill=tinta)
    y+=lab+CH+56+pad
img.save(f'{OUT}/h-contraste.jpg',quality=88,optimize=True); print('contraste',img.size)
