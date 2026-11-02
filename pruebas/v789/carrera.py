"""v789/carrera.py · spec 6ac (2.ª revisión, H1, 2 nov 00:55Z): tocar un emoji lejano y enseguida «Listo» o un color guarda el que tocaste,
no uno que pasaba por el centro mientras la fila se deslizaba sola. La escribió el revisor (no quien construyó); falla con 5b14a8b9 (4 de 14) y pasa con el arreglo.
Uso: cd pruebas && CHROME=... python v789/carrera.py [carpeta-de-la-app]   (usa assert; no comprobado en iPhone)"""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _e789 import abrir, abrir_split, abrir_color, est, grp_con, CHROME
from _comun import esperar
from playwright.async_api import async_playwright
R={}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for mov in ('no-preference','reduce'):
          for emo, accion, ms in [('🎁','listo',100),('🎁','listo',200),('🎁','listo',350),('🎁','listo',600),('🍚','listo',80),('🛒','color',150),('🎁','color',250)]:
            ctx, pg, errs = await abrir(b, est_=est(grp=grp_con()), movimiento=mov)
            await abrir_split(pg); await abrir_color(pg, 'gustos')
            box = await pg.locator(f'#bgPR .bg-pe[data-e="{emo}"]').bounding_box()
            # tocar el emoji aunque esté fuera de la vista: con click() de DOM (como un toque); y medir cuánto dura el deslizamiento
            await pg.evaluate("e=>{window.__t0=performance.now();document.querySelector('#bgPR .bg-pe[data-e=\"'+e+'\"]').click()}", emo)
            await pg.wait_for_timeout(ms)
            if accion=='listo':
                await pg.tap('#sheet [data-action=bg-c-ok]')
            else:
                await pg.tap('#sheet .bg-c[data-c=rosado]')
            await esperar(pg, 900)
            r = await pg.evaluate("()=>({cs:bgCSel&&bgCSel.e,draft:bgDraft&&bgDraft.find(g=>g.id==='gustos').e,cen:document.querySelector('#bgPR .bg-pe.cen')?.textContent})")
            R[f'{mov}_{emo}_{accion}_{ms}ms']=r
            await ctx.close()
        await b.close()
    malos=[k for k,v in R.items() if (v['draft'] if '_listo_' in k else v['cs'])!=k.split('_')[1]]
    print(json.dumps(R,ensure_ascii=False,indent=0)); print(json.dumps({'resumen':'v789/carrera.py','fallan':malos},ensure_ascii=False))
    assert not malos, malos
asyncio.run(main())
