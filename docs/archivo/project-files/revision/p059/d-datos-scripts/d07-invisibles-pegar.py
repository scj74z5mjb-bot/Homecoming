# d07 · «Pegar lo del banco» con invisibles de WhatsApp/Android (los que nombra V750-3: U+200E, U+202A/U+202C, U+200B, U+2066/2069) y U+202E en el comercio
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _d import *
sys.path.insert(0, os.path.join(W, 'pruebas', 'v789'))
from _e789 import esperar, tu_plata
T = ['Compra ₡‎12.500 en SODA', '‪Compra ₡12.500 en SODA‬', 'Compra ⁦₡12.500⁩ en SODA', 'Compra ₡12​.500 en SODA',
     'Compra CRC‎ 12,500.00 en SODA', 'Compra ₡5.000 en ‮SODA LA ESQUINA', 'Compra ₡5.000 en ‎SODA‎']
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        ctx, pg, errs = await nueva(est=est_base(grp=grp_de(MAQUETA_A)))
        for s in T:
            r = await pg.evaluate("(s)=>({a:proParse(s),m:proMerchant(s),num:Math.round(numS(s.replace(/[^\\d.,\\u200e\\u202a\\u202c\\u2066\\u2069\\u200b]/g,'')))})", s)
            out(texto=s.encode('unicode_escape').decode(), monto=r['a'], comercio=r['m'].encode('unicode_escape').decode())
        # el comercio con U+202E: ¿da vuelta la fecha de la fila en la lista?
        await pg.evaluate("()=>{proAdd(5000,'otros','\\u202eSODA LA ESQUINA','pegado');render(true)}")
        await tu_plata(pg)
        await pg.locator('#bgOther').scroll_into_view_if_needed(); await pg.click('#bgOther'); await esperar(pg, 600)
        await pg.screenshot(path='/tmp/claude-0/p059/d/d07-lista.png')
        fila = await pg.evaluate("()=>{const b=document.querySelector('#sheet [data-action=pf-g]');const sm=b.querySelector('small');const r=sm.getBoundingClientRect();return {txt:b.innerText,dir:getComputedStyle(sm).direction}}")
        out(fila=fila, errores=errs)
        await ctx.close(); await b.close()
asyncio.run(main())
