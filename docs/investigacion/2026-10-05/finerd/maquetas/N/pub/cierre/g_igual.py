# Copia para el repo: la carpeta scratchpad de la sesión va en la variable de entorno SP (los guiones importan SP/rev-N/comun.py, copia en cierre/comun.py).
# Compara pixel por pixel cada hoja con cajitas entre Nold (antes) y N (después): solo tienen que cambiar el camino con caja-2 y yp-3 (A1)
import os,sys,io; sys.path.insert(0,os.environ['SP']+'/rev-N')
from comun import *
from PIL import Image, ImageChops
HOJAS=[('Pagos de este mes','shMonth()'),('dona','shTotal()'),('Deuda',"shDebt(S.debts[0].id)"),('Historial de una deuda',"shHist(S.debts[0].id)"),('Historial de pagos','shPays()'),('Plata extra','shExtra()'),('Camino','shWay()'),('Álbum','shAlbum()'),
 ('Cuánto pago al mes','shBudget()'),('Y si extra',"shWhatIf('extra')"),('Y si raise',"shWhatIf('raise')"),('Y si surprise',"shWhatIf('surprise')"),('Y si job',"shWhatIf('job')"),('Entradas y salidas','shFundLog()'),
 ('Sus datos y1',"shYearlyView('y1')"),('Sus datos y2',"shYearlyView('y2')"),('Sus datos y3',"shYearlyView('y3')"),('Lo básico','shEss()'),('yp tarjeta',"shPay(S.debts[0].id,140000)"),('yp préstamo',"shPay(S.debts[2].id,215000)"),('yp cuotas',"shPay(S.debts.find(x=>x.name==='Celular en Gollo')&&S.debts.find(x=>x.name==='Celular en Gollo').id,40000)")]
ESPERA=int(os.environ.get('ESPERA','450'))  # la dona y el álbum ruedan sus números: con 450 ms difieren hasta Nold contra Nold (ver g_igual2.py); con 3500 ya no
SOLO=[x for x in os.environ.get('SOLO','').split(',') if x]
HOJAS=[h for h in HOJAS if not SOLO or h[0] in SOLO]
async def shot(b,m,tema,cls,js):
    ctx,pg=await abrir(b,m,390,844,tema,'es',extra="document.body.className='menos-texto %s'"%cls)
    try:
        await pg.evaluate("loadDemo('cuotas')") if 'cuotas' in js or 'Gollo' in js else None
        await pg.evaluate(js); await pg.wait_for_timeout(ESPERA)
        im=await pg.locator('#sheet').screenshot()
    except Exception as e: im=None
    await ctx.close(); return im
async def f(b):
    dif=[]
    for tema in ('light','dark'):
      for cls in ('','caja-1','caja-2','caja-3'):
        for nom,js in HOJAS:
            a=await shot(b,'Nold',tema,cls,js); n=await shot(b,'N',tema,cls,js)
            if a is None or n is None: print('ERR',nom,cls,tema,a is None,n is None); continue
            A=Image.open(io.BytesIO(a)).convert('RGB'); N=Image.open(io.BytesIO(n)).convert('RGB')
            ig=A.size==N.size and ImageChops.difference(A,N).getbbox() is None
            if not ig: dif.append((nom,cls or 'celeste',tema))
    print('DISTINTAS:',dif); print('total comparaciones',2*4*len(HOJAS))
asyncio.run(con(f))
