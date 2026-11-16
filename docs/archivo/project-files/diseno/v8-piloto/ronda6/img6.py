from PIL import Image, ImageDraw, ImageFont
import base64, io, json
C='/mnt/project-files/diseno/v8-piloto/ronda6/capturas/'
FP='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
P=[('hoy-440-dia','Hoy · sin «?» arriba','Hoy · con «?» arriba'),
   ('hoy-440-dia-final','Final de Hoy · con la fila','Final de Hoy · sin la fila'),
   ('hoy-440-noche','Hoy de noche · sin «?»','Hoy de noche · con «?»'),
   ('deudas-440-dia','Deudas · sin «?» arriba','Deudas · con «?» arriba'),
   ('hoy-320-dia','Hoy a 320 px · sin «?»','Hoy a 320 px · con «?»')]
out={}
for k,ta,td in P:
    for lado,t,bg in [('antes',ta,(37,43,58)),('despues',td,(48,77,181))]:
        im=Image.open(C+f'{lado}-{k}.png').convert('RGB'); w,h=im.size
        size=52; f=ImageFont.truetype(FP,size); d0=ImageDraw.Draw(im)
        while d0.textlength(t,font=f)>w-40: size-=2; f=ImageFont.truetype(FP,size)
        band=120; c=Image.new('RGB',(w,h+band),bg); c.paste(im,(0,band))
        d=ImageDraw.Draw(c); tw=d.textlength(t,font=f); d.text(((w-tw)/2,band/2),t,font=f,fill=(255,255,255),anchor='lm')
        b=io.BytesIO(); c.save(b,'WEBP',quality=84,method=6)
        out[f'{lado}-{k}']={'w':w,'h':h+band,'t':t,'uri':'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()}
        print(lado,k,len(b.getvalue())//1024,'KB',size)
json.dump(out,open('img6.json','w'))
