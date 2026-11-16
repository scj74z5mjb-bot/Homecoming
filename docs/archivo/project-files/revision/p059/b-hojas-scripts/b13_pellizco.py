"""b13 · Acercar con dos dedos (pellizco) dentro de una hoja que sube desde abajo: el primer dedo baja ~120 px y el segundo sube ~120 px.
¿Se cierra la hoja? Spec v7.12 (línea 4412): «el zoom con dos dedos sigue funcionando»; v7.63 P15: la densidad no cambia al acercar con dos dedos.
El arrastre de la hoja (línea 2902 de app/index.html) lee solo e.touches[0] y no mira cuántos dedos hay. Hojas: «Ya pagué», la del grupo Casa, Ajustes › Lo básico."""
import asyncio
from _b import *
from _v780 import deuda
def est():
    e=est_base(grp=grp_de(MAQUETA_A)); e['debts']=[deuda('d1','Tarjeta BAC','card',300000,25000,15)]; e['budget']=50000; return e
async def pellizco(pg, cx, cy, d=120, pasos=12):
    s=await pg.context.new_cdp_session(pg)
    a=(cx-30, cy+10); bb=(cx+30, cy-10)
    await s.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':a[0],'y':a[1],'id':1},{'x':bb[0],'y':bb[1],'id':2}]})
    for i in range(1,pasos+1):
        k=d*i/pasos
        await s.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':a[0]-k/3,'y':a[1]+k,'id':1},{'x':bb[0]+k/3,'y':bb[1]-k,'id':2}]})
        await asyncio.sleep(0.016)
    await s.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
async def main():
    async with async_playwright() as p:
        b=await navegador(p); nueva=hacer_nueva(b)
        for W,H in ((440,956),(390,844),(320,568)):
            for nom,js in (('ya_pague',"()=>{tab='today';render(true);shPay('d1',25000)}"),('grupo_casa',"()=>{tab='savings';render(true);shBgGroup('casa')}"),('ajustes_basico',"()=>{shSetField('ess')}")):
                for dedos in (2,1):
                    ctx,pg,errs=await nueva(W=W,H=H,est=est())
                    await pg.evaluate(js); await esperar(pg,800)
                    await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()")
                    r=await pg.evaluate("()=>{const sh=document.getElementById('sheet'),r=sh.getBoundingClientRect();return {top:r.top,bottom:r.bottom,st:sh.scrollTop}}")
                    cx=W/2; cy=r['top']+min(140,(r['bottom']-r['top'])/2)
                    if dedos==2: await pellizco(pg,cx,cy)
                    else: await Dedo(pg).arrastrar(cx,cy,cx,cy+120)   # control: un dedo que baja 120 px sí es arrastrar la hoja
                    await esperar(pg,900)
                    e=await ver(pg)
                    imprimir(f'pellizco_{nom}_{dedos}dedos',{'W':W,'hoja_top':round(r['top']),'toque_y':round(cy),'abierta_despues':e['abierta'],'MALO_cerro_con_pellizco':dedos==2 and not e['abierta'],'errores':errs})
                    await ctx.close()
        await b.close()
asyncio.run(main())
