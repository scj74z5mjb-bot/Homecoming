from _r2 import *
from s2_arrastre import abre, tipo, st
async def main(b):
    ctx,pg,errs=await pagina(b,390,844)
    await abre(pg,"shSettings()"); print(await pg.evaluate("[document.getElementById('sheet').classList.contains('open'),SH.length,SHCUR&&SHCUR.k,typeof setScr,!!setScr]"))
    await pg.evaluate("shSetField('name')"); await esperar(pg,800)
    print(await pg.evaluate("[document.getElementById('sheet').classList.contains('open'),SH.length,SHCUR&&SHCUR.k,$('sName').value,$('sName').defaultValue]"))
    await tipo(pg,'#sName','Beto')
    print(await pg.evaluate("[shDirty(),$('sName').value,$('sName').defaultValue,JSON.stringify(shTyped())]"))
    i=await V.arrastrar(pg,200); print(i, await st(pg))
run(main)
