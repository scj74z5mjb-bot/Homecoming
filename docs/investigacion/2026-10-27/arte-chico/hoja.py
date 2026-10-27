import glob, sys
from PIL import Image, ImageDraw, ImageFont
VAR=sys.argv[1]
ROWS=[('mug','Taza (consejo en Hoy)'),('tendedero','«Debés en total»'),('envelope','Hoja de cada deuda'),('receipt','Gastos del año'),('cards','Tarjetas (Armá tu plan)'),('lamp','«Cuánto del camino llevás»')]
OPT={'mug':['A_peltre','B_chorreador'],'tendedero':['A_libreta','B_tendedero'],'envelope':['A_estado','B_carpeta'],'receipt':['A_recibo','B_clip'],'cards':['A_abanico','B_liga'],'lamp':['A_lampara','B_tenis']}
try: F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',24)
except: F=f=ImageFont.load_default()
W=560; rows=[]
for k,title in ROWS:
    ims=[Image.open(f'caps/{k}-hoy-{VAR}.png')]+[Image.open(f'caps/{k}-{o}-{VAR}.png') for o in OPT[k]]
    ims=[im.resize((W,round(im.height*W/im.width))) for im in ims]
    h=max(im.height for im in ims)
    r=Image.new('RGB',(W*3+80,h+100),'white'); d=ImageDraw.Draw(r)
    d.text((20,12),title,font=F,fill='black')
    for j,(im,lab) in enumerate(zip(ims,['Hoy']+[o.replace('_',' · ') for o in OPT[k]])):
        x=20+j*(W+20); d.text((x+4,56),lab,font=f,fill=(200,80,40)); r.paste(im,(x,90))
    rows.append(r)
H=sum(r.height for r in rows)
s=Image.new('RGB',(rows[0].width,H),'white'); y=0
for r in rows: s.paste(r,(0,y)); y+=r.height
s.save(f'elegir-arte-chico-{VAR}.jpg',quality=84); print(s.size)
