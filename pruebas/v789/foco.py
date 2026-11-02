"""v789/foco.py · spec 6ac (2.ª revisión, H4): el foco en un emoji de la fila (lector de pantalla, Tab) lo deja en el centro, escogido y con aria-pressed. La escribió el revisor; falla con 5b14a8b9 (⚽) y pasa con 7e6aba4d. Uso: cd pruebas && CHROME=... python v789/foco.py [app] (usa assert; no comprobado con VoiceOver)"""
import asyncio, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _e789 import abrir, abrir_split, abrir_color, est, grp_con, CHROME
from _comun import esperar
from playwright.async_api import async_playwright
R={}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for mov in ('reduce','no-preference'):
            ctx, pg, errs = await abrir(b, est_=est(grp=grp_con()), movimiento=mov)
            await abrir_split(pg); await abrir_color(pg, 'gustos')
            out=[]
            for e in ('🐶','🎁','⚽','🏠'):
                await pg.evaluate("e=>document.querySelector('#bgPR .bg-pe[data-e=\"'+e+'\"]').focus()", e)
                await esperar(pg, 700)
                out.append([e, await pg.evaluate("()=>[bgCSel.e, document.querySelector('#bgPR .bg-pe.cen')?.textContent, document.querySelector('#bgPR [aria-pressed=true]')?.textContent, document.activeElement?.textContent]")])
            R[mov]=out; R[mov+'_errs']=errs
            await ctx.close()
        await b.close()
    malos=[(m,o[0],o[1]) for m in ('reduce','no-preference') for o in R[m] if any(x!=o[0] for x in o[1])]+[m for m in R if m.endswith('_errs') and R[m]]
    print(json.dumps(R, ensure_ascii=False)); print(json.dumps({'resumen':'v789/foco.py','fallan':malos},ensure_ascii=False))
    assert not malos, malos
asyncio.run(main())
