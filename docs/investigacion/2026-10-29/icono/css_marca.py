# Dibuja la marca del encabezado con el CSS real de la app (.brand i), escalada, en Chromium. Reemplaza el dibujo a mano de hacer.py (tenía una rayita).
import asyncio, os
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__)); O=f'{D}/op'; N=1024; E=0.56
OPS={'A':('#F6F1E7','#304DB5','#F1B38C'),'B':('#304DB5','#F6F1E7','#F1B38C'),'C':('#202532','#B5C6FF','#F1B38C')}
def html(f,b,p):
  u=N*E/30; x0=(N-24*u)/2; y0=(N-30*u)/2
  return f"""<html><body style="margin:0"><div style="width:{N}px;height:{N}px;background:{f};position:relative">
<i style="position:absolute;left:{x0}px;top:{y0}px;width:{26*u}px;height:{30*u}px;display:block">
<b style="position:absolute;left:0;top:0;width:{12*u}px;height:{30*u}px;background:{b};border-radius:{3*u}px"></b>
<b style="position:absolute;left:{12*u}px;top:{12*u}px;width:{12*u}px;height:{18*u}px;background:{p};border-radius:{3*u}px {3*u}px {8*u}px {3*u}px"></b></i></div></body></html>"""
async def m():
  async with async_playwright() as pw:
    br=await pw.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=await br.new_page(viewport={'width':N,'height':N})
    for k,(f,b,p) in OPS.items():
      await pg.set_content(html(f,b,p)); await pg.screenshot(path=f'{O}/{k}-1024.png',clip={'x':0,'y':0,'width':N,'height':N})
    await br.close()
asyncio.run(m())
from PIL import Image
for k in OPS: Image.open(f'{O}/{k}-1024.png').convert('RGB').save(f'{O}/{k}-1024.png'); Image.open(f'{O}/{k}-1024.png').resize((180,180),Image.LANCZOS).save(f'{O}/{k}-180.png')
print('ok')
