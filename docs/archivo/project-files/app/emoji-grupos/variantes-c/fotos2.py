"""Fotos de decisión: emoji por grupo del PRO (maqueta). Uso: MODO=A|B|HOY APP=carpeta V780_MAQUETA=maqueta.js python fotos.py salida/"""
import asyncio, os, sys
sys.path.insert(0, '/tmp/claude-0/w786/pruebas/v780')
OUT = sys.argv.pop(1)
import _v780 as V  # noqa
from playwright.async_api import async_playwright

MODO = os.environ.get('MODO', 'A')
W, H = 440, 956


async def main():
    os.makedirs(OUT, exist_ok=True)
    est = V.est_base(grp=V.grp_de(V.MAQUETA_A), gastos=V.gastos_de(V.MAQUETA_S, '2026-10-27'))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=V.CHROME)
        nueva = V.hacer_nueva(b)
        for tema in ('light', 'dark'):
            ctx, pg, errs = await nueva(W, H, est, tema)
            if MODO == 'HOY':
                await pg.evaluate("()=>{tab='savings';render();}")
                await V.esperar(pg, 600)
                await pg.evaluate("()=>{const e=document.getElementById('bgCard');e.scrollIntoView({block:'start'});window.scrollBy(0,-70)}")
                await V.esperar(pg, 400)
                await pg.screenshot(path=f'{OUT}/tuplata-{tema}.png')
                await pg.evaluate("()=>shBgSplit()")
                await V.esperar(pg, 700)
                await pg.screenshot(path=f'{OUT}/montos-{tema}.png')
                await pg.evaluate("()=>{closeSheet(true);shBgGroup('comida')}")
                await V.esperar(pg, 700)
                await pg.screenshot(path=f'{OUT}/grupo-{tema}.png')
            else:
                await pg.evaluate("()=>{tab='savings';render();shBgSplit();}")
                await V.esperar(pg, 700)
                await pg.evaluate("()=>shBgColor('gustos')")
                await V.esperar(pg, 800)
                m = await pg.evaluate("()=>{const s=document.querySelector('#sheet .bg-cs'),c=document.getElementById('bgCSample');return s&&c?Math.round(c.getBoundingClientRect().top-s.getBoundingClientRect().bottom):null}")
                print(MODO, tema, 'alto entre colores y muestra:', m)
                await pg.screenshot(path=f'{OUT}/hoja-{MODO}-{tema}.png')
            print(tema, 'errores:', errs)
            await ctx.close()
        await b.close()

asyncio.run(main())
