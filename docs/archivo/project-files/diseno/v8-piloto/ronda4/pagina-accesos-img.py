from PIL import Image, ImageDraw, ImageFont
import base64, io, json
C='/mnt/project-files/diseno/v8-piloto/ronda4/capturas/'
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',52)
items=[('deudas-sin','vidrioacc-deudas-base-440-dia.png','Deudas sin accesos redondos'),
('deudas-con','vidrioaccpest-deudas-base-440-dia.png','Deudas con accesos redondos'),
('plata-sin','vidrioacc-plata-base-440-dia.png','Tu plata sin accesos redondos'),
('plata-con','vidrioaccpest-plata-base-440-dia.png','Tu plata con accesos redondos'),
('progreso-sin','vidrioacc-progreso-base-440-dia.png','Progreso sin accesos redondos'),
('progreso-con','vidrioaccpest-progreso-base-440-dia.png','Progreso con accesos redondos'),
('noche-hoy','vidrioaccpest-hoy-base-440-noche.png','Hoy con accesos, de noche'),
('noche-deudas','vidrioaccpest-deudas-base-440-noche.png','Deudas con accesos, de noche')]
out={}
for k,f,t in items:
    im=Image.open(C+f).convert('RGB'); w,h=im.size
    band=120
    con=('con' in k) or k.startswith('noche')
    bg=(48,77,181) if con else (37,43,58)
    c=Image.new('RGB',(w,h+band),bg); c.paste(im,(0,band))
    d=ImageDraw.Draw(c); tw=d.textlength(t,font=F)
    assert tw<w-40,(t,tw)
    d.text(((w-tw)/2,band/2),t,font=F,fill=(255,255,255),anchor='lm')
    b=io.BytesIO(); c.save(b,'WEBP',quality=84,method=6)
    c.save(k+'.png')
    out[k]={'w':w,'h':h+band,'uri':'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode(),'kb':len(b.getvalue())//1024}
    print(k,w,h+band,out[k]['kb'],'KB')
json.dump(out,open('img.json','w'))
