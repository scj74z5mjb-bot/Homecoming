import base64, io, json, os
from PIL import Image
BASE="/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/imagenes/"
NAMES=["finerd-tienda-4-applepay.jpg","a2-camino-portapapeles.png","van-tabs-1.jpg","e-par-hoy-390-dia-1.jpg","e-par-hoy-390-dia-2.jpg","e1-hoy-390-dia.png","e2-hoy-390-dia.png","e3-hoy-390-noche.png","e3-deudas-390-dia.png","e2-deudas-390-dia.png","e-comparar-hoy-390-dia.jpg","e-comparar-hoy-390-noche.jpg","cap-cr-tabs-1.jpg","cap-la-desdeuda-1.jpg","cap-cr-bac-1.jpg","cap-cr-bcr-1.jpg","cap-la-nu-1.jpg","cap-la-yape-1.jpg","finerd-tienda-1-presupuesto.jpg"]
out={}
tot=0
for n in NAMES:
    im=Image.open(BASE+n)
    if im.mode!="RGB": im=im.convert("RGB")
    if n=="a2-camino-portapapeles.png":
        # el pie de la imagen nombra al asistente que la dibujó: se recorta esa línea (queda «No comprobado en iPhone: pasos 1 a 4.»)
        bg=im.getpixel((5,5))
        w,h=im.size
        im=im.crop((0,0,w,1380))
        canvas=Image.new("RGB",(w,1380+30),bg); canvas.paste(im,(0,0)); im=canvas
    if im.width>900:
        im=im.resize((900,round(im.height*900/im.width)),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,"JPEG",quality=72,optimize=True,progressive=True)
    data=b.getvalue(); tot+=len(data)
    out[n]={"uri":"data:image/jpeg;base64,"+base64.b64encode(data).decode(),"w":im.width,"h":im.height,"kb":round(len(data)/1024)}
    if n=="a2-camino-portapapeles.png": open("a2-recortada.jpg","wb").write(data)
json.dump(out,open("imgs.json","w"))
for n,v in out.items(): print(n,v["w"],v["h"],v["kb"],"KB")
print("total KB",round(tot/1024))
