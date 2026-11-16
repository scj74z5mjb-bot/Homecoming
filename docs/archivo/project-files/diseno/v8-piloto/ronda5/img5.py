from PIL import Image, ImageDraw, ImageFont
import base64, io, json
C='/mnt/project-files/diseno/v8-piloto/ronda5/capturas/'
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',52)
P=[('hoy-440-dia','Hoy'),('hoy-440-noche','Hoy de noche'),('deudas-440-dia','Deudas'),('plata-440-dia','Tu plata'),('progreso-440-dia','Progreso'),('hoy-320-dia','Hoy a 320 px')]
out={}
for k,nom in P:
    for lado,suf,bg in [('antes',' · antes',(37,43,58)),('despues',' · menos espacio',(48,77,181))]:
        im=Image.open(C+f'{lado}-{k}.png').convert('RGB'); w,h=im.size
        t=nom+suf; f=F
        d0=ImageDraw.Draw(im)
        size=52
        while d0.textlength(t,font=f)>w-40:
            size-=2; f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',size)
        band=120
        c=Image.new('RGB',(w,h+band),bg); c.paste(im,(0,band))
        d=ImageDraw.Draw(c); tw=d.textlength(t,font=f)
        d.text(((w-tw)/2,band/2),t,font=f,fill=(255,255,255),anchor='lm')
        b=io.BytesIO(); c.save(b,'WEBP',quality=84,method=6)
        c.save(f'{lado}-{k}.png')
        out[f'{lado}-{k}']={'w':w,'h':h+band,'t':t,'uri':'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()}
        print(lado,k,w,h+band,len(b.getvalue())//1024,'KB',size)
json.dump(out,open('img5.json','w'))
