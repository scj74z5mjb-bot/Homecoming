"""s9_fix: el mismo caso de s9 con un arreglo puesto a mano (input → scrollIntoView del campo con el foco) para ver que el arreglo propuesto alcanza"""
from _r2 import *
from s2_arrastre import abre
from s4_teclado import mide
FIX="document.getElementById('sheet').addEventListener('input',()=>{if(!document.getElementById('sheet').classList.contains('kb'))return;requestAnimationFrame(()=>{const a=document.activeElement;if(a&&document.getElementById('sheet').contains(a))a.scrollIntoView({block:'nearest'})})})"
async def main(b):
    for fix in (False,True):
      for (W,H,KBH,ab,dd) in [(390,844,336,"shPay('d1',25000)",'pInt'),(440,956,378,"shPay('d1',25000)",'pInt'),(390,844,336,"shPay('d2')",'pIns')]:
        ctx,pg,errs=await pagina(b,W,H,kb=True)
        await abre(pg,ab)
        if fix: await pg.evaluate(FIX)
        await pg.evaluate("document.querySelector('#sheetBody .yp-more summary').click()"); await esperar(pg,400)
        await pg.focus('#'+dd); await pg.keyboard.press('Control+A'); await pg.keyboard.press('Delete'); await pg.evaluate("k=>__kb(k,0)",KBH); await esperar(pg,400)
        await pg.keyboard.type('30000' if dd=='pInt' else '9'); await esperar(pg,300)
        m=await mide(pg); print('con arreglo' if fix else 'v7.99     ',W,ab,dd,'campo',m['foco'][1:],'boton',m['btn'][1:3])
        await ctx.close()
if __name__=='__main__': run(main)
