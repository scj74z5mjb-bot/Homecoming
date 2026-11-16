"""b12 · Una hoja sobre una pantalla completa: «Pagos de este mes» (pantalla) › «Ya pagué» (hoja). Cerrar la hoja arrastrando, tocando afuera, con Esc
y con el atrás del navegador: ¿queda la pantalla, entera, sin corrimiento? Spec 6v.5: «Una hoja abierta desde una pantalla … sube desde abajo, y al
cerrarla queda la pantalla». Después, arrastrar la pantalla hacia abajo no la cierra (6v.2 d)."""
import asyncio
from _b import *
from _v780 import deuda
def est():
    e=est_base(grp=grp_de(MAQUETA_A)); e['debts']=[deuda('d1','Tarjeta BAC','card',300000,25000,15),deuda('d2','Préstamo','loan',900000,40000,5)]; e['budget']=80000; return e
async def main():
    async with async_playwright() as p:
        b=await navegador(p); nueva=hacer_nueva(b)
        for W,H in ((440,956),(390,844),(320,568)):
            for via in ('arrastrar','afuera','esc','atras_navegador'):
                ctx,pg,errs=await nueva(W=W,H=H,est=est())
                await pg.evaluate("()=>{tab='today';render(true);shMonth()}"); await esperar(pg,900)
                e0=await ver(pg)
                pay=pg.locator('#sheetBody [data-action="pay"]').first
                if not await pay.count():
                    imprimir('sobre_pantalla',{'W':W,'falta':'pay en month'}); await ctx.close(); continue
                await pay.click(); await esperar(pg,900)
                e1=await ver(pg)
                await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()")
                if via=='arrastrar':
                    r=await pg.evaluate("()=>{const r=document.querySelector('#sheetBody h3').getBoundingClientRect();return {x:r.left+20,y:r.top+4}}")
                    await Dedo(pg).arrastrar(r['x'],r['y'],r['x'],r['y']+160)
                elif via=='afuera': await Dedo(pg).tocar(W/2,30)
                elif via=='esc': await pg.keyboard.press('Escape')
                else: await pg.evaluate("()=>history.back()")
                await esperar(pg,1000)
                e2=await ver(pg)
                g=await pg.evaluate("()=>{const sh=document.getElementById('sheet'),r=sh.getBoundingClientRect();return {top:Math.round(r.top),bottom:Math.round(r.bottom),tr:sh.style.transform,copias:document.querySelectorAll('.scr-copy').length}}")
                # arrastrar la pantalla
                await Dedo(pg).arrastrar(W/2,200,W/2,400); await esperar(pg,800)
                e3=await ver(pg)
                ok = e1['abierta'] and not e1['full'] and e2['k']==e0['k'] and e2['full'] and g['top']==0 and g['copias']==0 and e3['k']==e0['k']
                imprimir('sobre_pantalla_'+via,{'W':W,'pantalla':e0['k'],'hoja':(e1['n'],e1['full']),'tras_cerrar':(e2['k'],e2['full']),'geo':g,'tras_arrastrar_pantalla':e3['k'],'MALO':not ok,'errores':errs})
                await ctx.close()
        await b.close()
asyncio.run(main())
