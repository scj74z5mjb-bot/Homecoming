"""b07 · Hoja «Color y emoji de {grupo}» (bgc): ¿se desliza por dentro? ¿el círculo de color sobresale de la fila que no arrastra (.bg-pr)?
Y un deslizamiento de lado que empieza en el círculo (arriba o abajo de la fila de 64 px) con un poco de bajada: ¿cierra la hoja?"""
import asyncio
from _b import *
async def main():
    async with async_playwright() as p:
        b=await navegador(p); nueva=hacer_nueva(b)
        for W,H in ((440,956),(390,844),(320,568)):
            for bajada in (60, 100):
                ctx,pg,errs=await nueva(W=W,H=H,est=est_base(grp=grp_de(MAQUETA_A)))
                await pg.click('.tabs [data-tab=savings]'); await esperar(pg,500)
                await pg.locator('#view [data-action="bg-split"]').first.click(); await esperar(pg,700)
                await pg.click('#sheetBody [data-action="bg-color"][data-g="gustos"]'); await esperar(pg,900)
                m=await pg.evaluate("""()=>{const R=e=>{const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]};
                  const sh=document.getElementById('sheet');return {sheet:R(sh),scrollH:sh.scrollHeight,clientH:sh.clientHeight,pk:R(document.querySelector('.bg-pk')),pr:R(document.getElementById('bgPR')),
                  pkw:R(document.querySelector('.bg-pkw')),sel:(bgCSel||{}).e}}""")
                # tocar el círculo de color justo arriba de la fila (si sobresale) y deslizar a la izquierda con bajada
                y = m['pkw'][1] + 3 if m['pkw'][1] < m['pr'][1] else m['pr'][1] - 2
                x = (m['pkw'][0]+m['pkw'][2])/2
                await Dedo(pg).arrastrar(x+60, y, x-120, y+bajada, pasos=10)
                await esperar(pg,800)
                e=await ver(pg)
                imprimir('bgc_medidas', {'W':W,'bajada':bajada,'m':m,'toque_y':y,'cubre_fila':m['pr'][1]<=y<=m['pr'][3],'despues':(e['k'],e['abierta']),'sel_despues':await pg.evaluate("()=>(bgCSel||{}).e"),'errores':errs})
                await ctx.close()
        await b.close()
asyncio.run(main())
