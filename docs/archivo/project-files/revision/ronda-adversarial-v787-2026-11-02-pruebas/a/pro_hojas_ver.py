"""Control de pro_hojas.py: que cada hoja de verdad se abre (y con qué título) en un estado con tarjeta y quincena."""
import asyncio, json, os, random, sys
W=os.path.dirname(os.path.abspath(__file__)); P='<trabajo>/k29/wt/pruebas'
sys.path.insert(0, os.path.join(P,'v787')); sys.path.insert(0,W)
import _g787 as G  # noqa
from _v780 import hacer_nueva, esperar, async_playwright, CHROME  # noqa
HOJAS=['shMonth()','shPerDay()','shQuin()','shPro()','shBgSplit()','shEss()','shIng()',"shBgList('otros')"]
async def main():
    rng=random.Random(5)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); nueva=hacer_nueva(b)
        e,reloj,hoy=G.estado_azar87(rng,0,{'tarjeta':True,'q':True,'pro':True,'gastos_n':8})
        ctx,pg,errs=await nueva(est=e,reloj=reloj)
        for h in HOJAS:
            r=await pg.evaluate("(h)=>{tab='savings';render(true);eval(h);const s=document.getElementById('sheet');return [s&&s.classList.contains('open'),((s&&s.innerText)||'').slice(0,60).replace(/\\s+/g,' ')]}",h)
            await esperar(pg,200); await pg.evaluate("()=>closeSheet(true)"); await esperar(pg,200)
            print(h,r)
        print('errores',errs)
        await ctx.close(); await b.close()
asyncio.run(main())
