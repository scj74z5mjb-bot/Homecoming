from _r2 import *
from s2_arrastre import abre, tipo, st
async def main(b):
    ctx,pg,errs=await pagina(b,390,844,kb=True)
    await abre(pg,"shBgGroup('casa')")
    print(await pg.evaluate("[$('sheetBody').innerText.replace(/\\n+/g,' | ').slice(0,400),[...document.querySelectorAll('#sheetBody button')].map(b=>b.className+':'+(b.dataset.action||'')+':'+b.textContent.trim().slice(0,20))]"))
    await pg.focus('#bgAmt'); await pg.evaluate("__kb(336,0)"); await esperar(pg,300)
    print(await pg.evaluate("[...document.querySelectorAll('#sheetBody .kb-pie')].map(x=>x.innerText)"))
if __name__=='__main__': run(main)
