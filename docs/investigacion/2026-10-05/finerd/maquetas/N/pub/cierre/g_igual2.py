# Copia para el repo: la carpeta scratchpad de la sesión va en la variable de entorno SP (los guiones importan SP/rev-N/comun.py, copia en cierre/comun.py).
# Aclara por qué «dona» y «Álbum» salieron distintas en g_igual.py: ¿ruido de la animación o diferencia real?
# (1) Nold contra Nold (si también difiere, es ruido); (2) Nold contra N con espera larga; (3) el HTML de la hoja, igual o no.
import os,sys,io,hashlib; sys.path.insert(0,os.environ['SP']+'/rev-N')
from comun import *
from PIL import Image, ImageChops
HOJAS=[('dona','shTotal()'),('Álbum','shAlbum()'),('Historial de pagos','shPays()')]
async def shot(b,m,js,espera,tema='light'):
    ctx,pg=await abrir(b,m,390,844,tema,'es',extra="document.body.className='menos-texto'")
    await pg.evaluate(js); await pg.wait_for_timeout(espera)
    im=await pg.locator('#sheet').screenshot(); html=await pg.evaluate("document.getElementById('sheet').innerHTML"); await ctx.close(); return im,html
def dif(a,b):
    A=Image.open(io.BytesIO(a)).convert('RGB'); B=Image.open(io.BytesIO(b)).convert('RGB')
    if A.size!=B.size: return 'tamaño distinto %s %s'%(A.size,B.size)
    bb=ImageChops.difference(A,B).getbbox(); return 'igual' if bb is None else 'difiere en %s'%(bb,)
async def f(b):
    for nom,js in HOJAS:
        for espera in (450,3500):
            a,ha=await shot(b,'Nold',js,espera); a2,ha2=await shot(b,'Nold',js,espera); n,hn=await shot(b,'N',js,espera)
            print(f'{nom:20s} espera {espera:4d} ms | Nold vs Nold: {dif(a,a2)} | Nold vs N: {dif(a,n)} | HTML Nold==N: {ha==hn} (md5 {hashlib.md5(ha.encode()).hexdigest()[:8]} / {hashlib.md5(hn.encode()).hexdigest()[:8]})')
asyncio.run(con(f))
