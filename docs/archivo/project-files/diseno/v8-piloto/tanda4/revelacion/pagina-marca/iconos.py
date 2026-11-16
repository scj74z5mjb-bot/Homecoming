# Dibuja los cuatro íconos de la app con otra forma de la marca. Mismo método que los íconos en uso (docs/investigacion/2026-10-29/icono/css_marca.py y finales.py,
# opción A que Wil escogió el 29 oct): la marca del encabezado (`.brand i`: barra 12×30, pieza 12×18) con CSS en Chromium a 1024, sobre papel #F6F1E7, y reducida con LANCZOS.
# Lo único que cambia son los radios. Antes de dibujar la variante se valida el método: con los radios de hoy (barra 3 3 3 3, pieza 3 3 8 3) cada archivo tiene que salir
# IGUAL, píxel por píxel, al ícono en uso (app/icons/*-v2.png de la v8). Si no, sale con 1.
# Uso: python3 iconos.py <nombre> "<barra>" "<pieza>"   radios en orden CSS (arriba-izq arriba-der abajo-der abajo-izq)   ej.: python3 iconos.py barra "3 3 6 3" "3 8 3 3"
# Salida: iconos-<nombre>/icon-180-v3.png, icon-192-v3.png, icon-512-v3.png, icon-maskable-512-v3.png
import asyncio, os, sys
from playwright.async_api import async_playwright
from PIL import Image, ImageChops
S=os.environ.get('HC_SCRATCH','/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad'); USO=S+'/wv8/app/icons/'
D=os.path.dirname(os.path.abspath(__file__)); N=1024
nom=sys.argv[1]; RB=[float(v) for v in sys.argv[2].split()]; RP=[float(v) for v in sys.argv[3].split()]
def html(E,rb,rp,f='#F6F1E7',b='#304DB5',p='#F1B38C'):
  u=N*E/30; x0=(N-24*u)/2; y0=(N-30*u)/2; r=lambda a:' '.join(f'{v*u}px' for v in a)
  return f"""<html><body style="margin:0"><div style="width:{N}px;height:{N}px;background:{f};position:relative">
<i style="position:absolute;left:{x0}px;top:{y0}px;width:{26*u}px;height:{30*u}px;display:block">
<b style="position:absolute;left:0;top:0;width:{12*u}px;height:{30*u}px;background:{b};border-radius:{r(rb)}"></b>
<b style="position:absolute;left:{12*u}px;top:{12*u}px;width:{12*u}px;height:{18*u}px;background:{p};border-radius:{r(rp)}"></b></i></div></body></html>"""
async def dibujar(rb,rp):
  o={}
  async with async_playwright() as pw:
    br=await pw.chromium.launch(executable_path=os.environ.get('CHROME','/opt/pw-browsers/chromium')); pg=await br.new_page(viewport={'width':N,'height':N})
    for nombre,esc in (('normal',0.56),('maskable',0.46)):
      await pg.set_content(html(esc,rb,rp)); o[nombre]=Image.open(__import__('io').BytesIO(await pg.screenshot())).convert('RGB')
    await br.close()
  return {'icon-180':o['normal'].resize((180,180),Image.LANCZOS),'icon-192':o['normal'].resize((192,192),Image.LANCZOS),'icon-512':o['normal'].resize((512,512),Image.LANCZOS),'icon-maskable-512':o['maskable'].resize((512,512),Image.LANCZOS)}
hoy=asyncio.run(dibujar([3,3,3,3],[3,3,8,3])); mal=0
for k,im in hoy.items():
  d=ImageChops.difference(im,Image.open(f'{USO}{k}-v2.png').convert('RGB')); h=d.convert('L').histogram(); n=sum(h[1:]); mx=max(i for i,v in enumerate(h) if v)
  print(f'validación {k}: {n} píxeles distintos, diferencia máxima {mx}'); mal+= (mx>2)
if mal: print('EL MÉTODO NO REPRODUCE LOS ÍCONOS EN USO'); sys.exit(1)
O=f'{D}/iconos-{nom}'; os.makedirs(O,exist_ok=True)
for k,im in asyncio.run(dibujar(RB,RP)).items(): im.save(f'{O}/{k}-v3.png'); print(f'{O}/{k}-v3.png',im.size)
