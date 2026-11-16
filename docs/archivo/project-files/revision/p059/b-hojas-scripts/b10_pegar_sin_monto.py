"""b10 · «Pegar lo del banco» con un texto sin monto: se abre «Anotar a mano» encima (6u.8 c2); al cerrarla (Atrás del navegador, arrastrar o afuera)
«se vuelve al cuadro para probar otra vez». ¿El cuadro conserva lo pegado?"""
import asyncio
from _b import *
TXT='Su compra en SUPER LA AMISTAD fue aprobada. Gracias por preferirnos.'
async def main():
    async with async_playwright() as p:
        b=await navegador(p); nueva=hacer_nueva(b)
        for W,H in ((440,956),(390,844),(320,568)):
            for via in ('atras_navegador','afuera','arrastrar'):
                ctx,pg,errs=await nueva(W=W,H=H,est=est_base(grp=grp_de(MAQUETA_A)))
                await pg.click('.tabs [data-tab=savings]'); await esperar(pg,500)
                await pg.locator('#view [data-action="pf-paste"]').first.click(); await esperar(pg,700)
                await pg.fill('#pfTxt',TXT)
                await pg.click('#sheetBody [data-action="pf-paste-add"]'); await esperar(pg,800)
                e1=await ver(pg)
                await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()")
                if via=='atras_navegador': await pg.evaluate("()=>history.back()")
                elif via=='afuera': await Dedo(pg).tocar(W/2,30)
                else:
                    r=await pg.evaluate("()=>{const r=document.querySelector('#sheetBody h3').getBoundingClientRect();return {x:r.left+20,y:r.top+4}}")
                    await Dedo(pg).arrastrar(r['x'],r['y'],r['x'],r['y']+160)
                await esperar(pg,900)
                e2=await ver(pg)
                v=await pg.evaluate("()=>{const t=document.getElementById('pfTxt');return t?t.value:null}")
                imprimir('sin_monto_'+via,{'W':W,'encima':e1['k'],'pila':e1['pila'],'volvio_a':e2['k'],'cuadro':v,'MALO_cuadro_vacio':e2['k']=='pfpaste' and v!=TXT,'errores':errs})
                await ctx.close()
        await b.close()
asyncio.run(main())
