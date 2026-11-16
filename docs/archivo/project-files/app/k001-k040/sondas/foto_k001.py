"""Foto del ejemplo K001 para Wil: v7.114, 440 px, de día, reloj 31 oct 2026 10:00 CR. Fuera del repo."""
import asyncio, json, sys
sys.path.insert(0, '/tmp/claude-0/wbeta/pruebas/v7113')
import k001_quincena as K
from _k import abrir, ir, esperar, async_playwright, CHROME

import os
DEST = os.environ["DEST"]


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        e = K.estado_k('es', [(300000, '2026-10-30', 'casa')])
        for intento in range(4):
            try:
                ctx, pg, errs = await abrir(b, 440, 956, e, 'light', 'es', reloj='2026-10-31T10:00:00-06:00'); break
            except Exception as ex:
                print('reintento', intento, str(ex)[:80])
        ctx.set_default_timeout(45000)
        await ir(pg, 'savings')
        P = await pg.evaluate(K.PANTALLA_JS)
        await esperar(pg, 7000)
        await pg.evaluate("()=>shQuin()"); await esperar(pg, 900)
        H = await pg.evaluate(K.HOJA_JS)
        cap = f"31 oct · te pagan el 30 · alquiler ₡300,000 el 30<br>Arriba, «Lo que te queda»: {P['big']}"
        await pg.evaluate("""(c)=>{const d=document.createElement('div');d.innerHTML=c;
          d.style.cssText='position:fixed;left:0;right:0;top:0;z-index:2147483647;background:#252B3A;color:#fff;font:700 22px/1.35 system-ui,sans-serif;padding:14px 16px';
          document.body.appendChild(d)}""", cap)
        await esperar(pg, 300)
        await pg.screenshot(path=DEST)
        print(json.dumps({'big': P['big'], 'mc': P['mc'], 'qn': P['qn'], 'c1': H['c1'], 'c2': H['c2'], 'errs': errs}, ensure_ascii=False))
        await ctx.close(); await b.close()

asyncio.run(main())
