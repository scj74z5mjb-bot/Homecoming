# Copia para el repo: la carpeta scratchpad de la sesión va en la variable de entorno SP (los guiones importan SP/rev-N/comun.py, copia en cierre/comun.py).
# Comprueba que los casos «yp3-*-foco» de n-desbordes muestran el número (no «—») y a qué ancho queda el texto más largo (hipoteca: ₡38,458,000)
import sys,os; sys.path.insert(0,os.environ['SP']+'/rev-N')
from comun import *
async def f(b):
    for W in (320,360,414):
        ctx,pg=await abrir(b,'N',W,844,'light','es',extra="document.body.className='menos-texto caja-1'")
        await pg.evaluate("loadDemo('house');S.lang='es';S.name='Wilmer';S.toured=true;save();tab='today';render()"); await pg.wait_for_timeout(300)
        await pg.evaluate("shPay('h1',38500000)"); await pg.wait_for_timeout(500)
        a=await pg.evaluate("[ypB.textContent,ypH.textContent,ypB.className]")
        await pg.evaluate("document.querySelector('.yp-more summary').click();document.getElementById('pInt').focus()"); await pg.wait_for_timeout(300)
        r=await pg.evaluate("(()=>{const q=id=>{const e=document.getElementById(id),c=e.closest('.mini').getBoundingClientRect(),g=document.createRange();g.selectNodeContents(e);const t=g.getBoundingClientRect();return [e.textContent,e.className,Math.round(c.width),Math.round(t.width),parseFloat(getComputedStyle(e).fontSize)]};return [q('ypB'),q('ypH')]})()")
        print(W,'al abrir:',a[:2],'| con foco:',r)
        await ctx.close()
asyncio.run(con(f))
