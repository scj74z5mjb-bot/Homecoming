from _r2 import *
from s2_arrastre import abre, tipo, st
async def main(b):
    ctx,pg,errs=await pagina(b,390,844,kb=False)
    await abre(pg,"shBgGroup('casa')")
    await tipo(pg,'#bgAmt','123456')
    await pg.evaluate("document.querySelector('[data-action=bg-log]').click()")
    for t in (100,500,1200):
        await esperar(pg,t); s=await st(pg); print(t,s['open'],s['h3'],await pg.evaluate("[SH.length,SHCUR&&SHCUR.k,tab]"))
if __name__=='__main__': run(main)
