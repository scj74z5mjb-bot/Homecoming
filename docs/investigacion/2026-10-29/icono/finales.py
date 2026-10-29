# Archivos finales de la opción A (Wil, 29 oct 21:49:22Z): la marca del encabezado sobre papel, con el CSS real.
import asyncio, os, math
from playwright.async_api import async_playwright
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); O=f'{D}/final'; os.makedirs(O,exist_ok=True)
import importlib.util
spec=importlib.util.spec_from_file_location('cm',f'{D}/css_marca.py')
src=open(f'{D}/css_marca.py').read().split('async def m')[0]; ns={'__file__':f'{D}/css_marca.py'}; exec(src,ns)
async def m():
  async with async_playwright() as pw:
    br=await pw.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=await br.new_page(viewport={'width':1024,'height':1024})
    for nombre,esc in (('normal',0.56),('maskable',0.46)):
      ns['E']=esc; await pg.set_content(ns['html']('#F6F1E7','#304DB5','#F1B38C')); await pg.screenshot(path=f'{O}/{nombre}-1024.png')
    await br.close()
asyncio.run(m())
n=Image.open(f'{O}/normal-1024.png').convert('RGB'); k=Image.open(f'{O}/maskable-1024.png').convert('RGB')
for s in (180,192,512): n.resize((s,s),Image.LANCZOS).save(f'{O}/icon-{s}-v2.png')
k.resize((512,512),Image.LANCZOS).save(f'{O}/icon-maskable-512-v2.png')
# zona segura del maskable: todo lo que no es fondo tiene que quedar dentro del círculo del 80 % (radio 0,40)
import numpy as np
a=np.asarray(Image.open(f'{O}/icon-maskable-512-v2.png')).astype(int); bg=a[2,2]; d=np.abs(a-bg).sum(2)>30
ys,xs=np.nonzero(d); r=np.sqrt((xs+0.5-256)**2+(ys+0.5-256)**2).max()/512
print('radio máximo de la marca en maskable: %.3f (límite 0,40)'%r); assert r<=0.40
for f in sorted(os.listdir(O)): im=Image.open(f'{O}/{f}'); print(f,im.size,im.mode)
