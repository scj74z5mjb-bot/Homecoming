# Copia para el repo: la carpeta scratchpad de la sesión va en la variable de entorno SP (los guiones importan SP/rev-N/comun.py, copia en cierre/comun.py).
import os,sys; sys.path.insert(0,os.environ['SP']+'/rev-N')
from comun import *
import os
M=os.environ.get('M','Nold')  # maqueta a medir: Nold (antes) o N (después)
HOJAS=[('Pagos de este mes','shMonth()'),('dona','shTotal()'),('Deuda',"shDebt(S.debts[0].id)"),('Historial de una deuda',"shHist(S.debts[0].id)"),('Historial de pagos','shPays()'),('Plata extra','shExtra()'),('Camino','shWay()'),('Álbum','shAlbum()'),('Sticker',"shStk(ACH[0].id)"),
 ('Cuánto pago al mes','shBudget()'),('Y si extra',"shWhatIf('extra')"),('Y si raise',"shWhatIf('raise')"),('Y si surprise',"shWhatIf('surprise')"),('Y si job',"shWhatIf('job')"),('Ahorro agregué',"shFund('add')"),('Entradas y salidas','shFundLog()'),
 ('Sus datos y1',"shYearlyView('y1')"),('Sus datos y2',"shYearlyView('y2')"),('Sus datos y3',"shYearlyView('y3')"),('Lo básico','shEss()'),('Respaldo','shSync()'),('yp tarjeta',"shPay(S.debts[0].id,140000)"),('yp préstamo',"shPay(S.debts[2].id,215000)")]
JS="""()=>[...document.querySelectorAll('#sheet .e1-duo')].map(d=>{const cs=[...d.children].filter(c=>c.classList.contains('card'));const dr=d.getBoundingClientRect();
  return {n:cs.length,cls:cs.map(c=>(c.classList.contains('wide')?'W':'.')),cards:cs.map(c=>{const r=c.getBoundingClientRect(),s=getComputedStyle(c);return {l:Math.round(r.left-dr.left),t:Math.round(r.top),w:Math.round(r.width),pl:s.paddingLeft,pr:s.paddingRight,br:s.borderRightWidth,bb:s.borderBottomWidth}})}})"""
async def f(b):
    ctx,pg=await abrir(b,M,390,844,'light',extra="document.body.className='menos-texto caja-2'")
    for nom,js in HOJAS:
        await pg.evaluate("closeSheet(true)"); 
        try: await pg.evaluate(js)
        except Exception as ex: print(nom,'ERR',str(ex)[:50]); continue
        await pg.wait_for_timeout(450)
        r=await pg.evaluate(JS)
        for g in r:
            # anomalía: fila con 2 tarjetas (mismo top) sin borde derecho en la primera; o primera columna con padding-left distinto de 0
            rows={}
            for c in g['cards']: rows.setdefault(c['t'],[]).append(c)
            bad=[]
            for t,cs in rows.items():
                if len(cs)==2:
                    a,b2=sorted(cs,key=lambda c:c['l'])
                    if a['br']=='0px': bad.append('sin línea vertical entre columnas')
                    if a['pl']!='0px': bad.append('columna izquierda con sangría '+a['pl'])
                elif len(cs)==1 and cs[0]['l']==0 and cs[0]['pl']!='0px': bad.append('sola, con sangría '+cs[0]['pl'])
            print(f"{nom:24s} cajitas={g['n']} {''.join(g['cls'])} {'MAL: '+'; '.join(bad) if bad else 'ok'}")
    await ctx.close()
asyncio.run(con(f))
