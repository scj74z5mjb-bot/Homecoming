from PIL import Image, ImageDraw, ImageFont
E='/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/ejemplos'
OUT='/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/imagenes'
B='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'; R='/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
T=ImageFont.truetype(B,28); S=ImageFont.truetype(R,18); F=ImageFont.truetype(B,20)
def cut(f,y0,y1): return Image.open(f'{E}/{f}.png').convert('RGB').crop((0,y0*2,780,y1*2)).resize((390,y1-y0),Image.LANCZOS)
def grid(cols, rows, nombre, fila_lab=None):
    # cols: [(titulo,sub)], rows: [[(archivo,y0,y1), ...por col], ...]
    pad=16; W=390; lw=0 if not fila_lab else 0
    alt=[max(c[2]-c[1] for c in r) for r in rows]
    H=pad+64+sum(a+pad+(30 if fila_lab else 0) for a in alt)
    img=Image.new('RGB',(pad+len(cols)*(W+pad),H),'white'); d=ImageDraw.Draw(img)
    for i,(t,s) in enumerate(cols):
        x=pad+i*(W+pad); d.text((x,pad),t,font=T,fill='#222'); d.text((x,pad+34),s,font=S,fill='#555')
    y=pad+64
    for k,r in enumerate(rows):
        if fila_lab: d.text((pad,y+2),fila_lab[k],font=F,fill='#304DB5'); y+=30
        for i,(f,y0,y1) in enumerate(r):
            x=pad+i*(W+pad); im=cut(f,y0,y1); img.paste(im,(x,y)); d.rectangle((x-1,y-1,x+W,y+im.height),outline='#bbb')
        y+=alt[k]+pad
    img.save(f'{OUT}/{nombre}',quality=86,optimize=True); print(nombre,img.size)
grid([('Todo en MAYÚSCULA','como la app ya hace en hojas y tarjetas'),('Todo en minúscula','como las cajitas de E1')],
     [[('rot-mayus-hoy',240,844),('rot-minus-hoy',240,844)],[('rot-mayus-dona',90,330),('rot-minus-dona',90,330)]],
     'ej-rotulos.jpg',['Hoy','Una hoja («Debés en total»)'])
grid([('Sin ícono','H2 como está'),('Con ícono','el ícono de G1 en las filas de H2')],
     [[('ico-sin',240,844),('ico-con',240,844)],[('ico-sin-abajo',520,770),('ico-con-abajo',520,770)]],
     'ej-iconos.jpg',['Arriba','Al final de Hoy'])
grid([('Hoy','la tarjeta del pago'),('Hoja «Ya pagué»','el botón para anotar'),('Armá tu plan','el primer paso')],
     [[('bot-solohoy-hoy',240,640),('bot-solohoy-pago',600,844),('bot-solohoy-plan',360,760)],
      [('bot-toda-hoy',240,640),('bot-toda-pago',600,844),('bot-toda-plan',360,760)],
      [('bot-azul-hoy',240,640),('bot-azul-pago',600,844),('bot-azul-plan',360,760)]],
     'ej-boton.jpg',['A · Albaricoque solo en Hoy (H2 como está)','B · Albaricoque en todos los botones principales','C · Azul en todos (también en Hoy)'])
