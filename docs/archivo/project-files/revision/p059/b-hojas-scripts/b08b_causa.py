"""b08b · causa de b08: scrollTop de #sheet a 50, 200, 450 y 900 ms después de «Listo» (el foco con scrollIntoView sale a los 300 ms)."""
import asyncio
from _b import *
async def main():
    async with async_playwright() as p:
        b=await navegador(p); nueva=hacer_nueva(b)
        ctx,pg,errs=await nueva(W=320,H=568,est=est_base(grp=grp_de(MAQUETA_A)))
        await pg.click('.tabs [data-tab=savings]'); await esperar(pg,500)
        await pg.locator('#view [data-action="bg-split"]').first.click(); await esperar(pg,900)
        await pg.evaluate("()=>{document.activeElement.blur();const sh=document.getElementById('sheet');sh.scrollTop=sh.scrollHeight;}"); await esperar(pg,300)
        await pg.click('#sheetBody [data-action="bg-color"][data-g="gustos"]'); await esperar(pg,800)
        r=await pg.evaluate("""()=>new Promise(res=>{const sh=document.getElementById('sheet'),o=[];document.querySelector('[data-action=bg-c-ok]').click();
          [50,200,450,900].forEach(ms=>setTimeout(()=>{o.push([ms,sh.scrollTop,document.activeElement.id]);if(ms===900)res(o)},ms))})""")
        imprimir('causa',{'scrollTop_por_ms':r,'errores':errs})
        await b.close()
asyncio.run(main())
