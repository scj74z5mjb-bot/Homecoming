import json, sys
from PIL import Image, ImageDraw, ImageFont
SRC='/mnt/project-files/diseno/v8-piloto/ronda11/lado2/'; OUT=sys.argv[1]
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',40)
TINTA=(37,43,58); INDIGO=(48,77,181); CREMA=(246,241,231)
def par(k, nombre):
    a=Image.open(SRC+'app-'+k+'.png').convert('RGB'); d=Image.open(SRC+'final-'+k+'.png').convert('RGB')
    ca=json.load(open(SRC+'app-'+k+'.json'))['caja']; cd=json.load(open(SRC+'final-'+k+'.json'))['caja']
    # cada lado se recorta desde SU hoja (revisor, 12 nov: recortar los dos desde la misma altura dejaba ver texto distinto de la pantalla de atrás)
    a=a.crop((0,max(0,ca[1])*2,a.width,a.height)); d=d.crop((0,max(0,cd[1])*2,d.width,d.height))
    B=84; G=20; W=a.width+G+d.width; H=B+max(a.height,d.height)
    im=Image.new('RGB',(W,H),CREMA); dr=ImageDraw.Draw(im)
    for x,img,col,txt in ((0,a,TINTA,'Antes · como está hoy'),(a.width+G,d,INDIGO,'Después · Vidrio')):
        dr.rectangle((x,0,x+img.width,B),fill=col); w=dr.textlength(txt,font=F)
        f=F
        if w>img.width-24: f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',30); w=dr.textlength(txt,font=f)
        dr.text((x+(img.width-w)/2,(B-f.size)/2-4),txt,font=f,fill=(255,255,255)); im.paste(img,(x,B))
    im.save(OUT+'/'+nombre+'.png'); print(nombre, im.size)
for k,n in (('pendiente-440-dia','0-gasto-de-dia-440'),('pendiente-390-dia','1-gasto-de-dia'),('pendiente-440-noche','2-gasto-de-noche'),('pendiente-320-dia','3-gasto-pantalla-chica'),('pagado-390-dia','4-gasto-ya-pagado'),('cambiar-390-dia','5-gasto-cambiar'),('de-cual-390-dia','6-gasto-de-cual-mes')):
    par(k,n)
