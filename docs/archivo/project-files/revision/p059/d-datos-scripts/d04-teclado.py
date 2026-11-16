# d04 · «Anotar a mano» (#pfAmt, data-amt) y el nombre de un grupo con lo raro del teclado: se teclea con eventos de verdad y se pega con Ctrl+V
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _d import *
sys.path.insert(0, os.path.join(W, 'pruebas', 'v789'))
from _e789 import esperar, tu_plata
TECLEAR = ['1e5', '1,5', '12.500', '12.500,50', '5000.', '1.5', '٣٤٥', '5😀00', '1 000']
PEGAR = ['₡ 1 000', '1 000', '1 000', '−500', '-500', '1.234.567,89', '12,500.00', 'CRC 12 500,00', '1e5', '5000. ',
         'Compra por ₡12.500,00 el 02/11/2026', '‎12,500‎', '１２５００', '12.500.', '0012500']
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        base = est_base(grp=grp_de(MAQUETA_A))
        ctx, pg, errs = await nueva(est=base)
        await ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
        async def abrir():
            await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}"); await esperar(pg, 300)
            await pg.evaluate("()=>shHand()"); await esperar(pg, 500)
            await pg.click('#pfAmt')
        async def anotar():
            n0 = await pg.evaluate("()=>(S.pro.g||[]).length")
            vis = await pg.input_value('#pfAmt')
            await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()"); await esperar(pg, 100)
            vis2 = await pg.input_value('#pfAmt')
            await pg.click('#sheet [data-action=pf-hand-add]'); await esperar(pg, 400)
            g = await pg.evaluate("(n)=>{const L=S.pro.g;return L.length>n?L[L.length-1].a:null}", n0)
            return vis, vis2, g
        for s in TECLEAR:
            await abrir(); await pg.keyboard.type(s, delay=30)
            v, v2, g = await anotar(); out(modo='teclear', entrada=s, campo=v, campo_al_salir=v2, anotado=g)
        for s in PEGAR:
            await abrir(); await pg.evaluate("(s)=>navigator.clipboard.writeText(s)", s); await pg.keyboard.press('Control+V'); await esperar(pg, 150)
            v, v2, g = await anotar(); out(modo='pegar', entrada=s, campo=v, campo_al_salir=v2, anotado=g, numS=await pg.evaluate("(s)=>Math.round(numS(s))", s))
        out(errores=errs)
        await ctx.close(); await b.close()
asyncio.run(main())
