"""s11: con el teclado y el foco en Intereses, la persona sube la hoja para ver el total; llega un scroll de visualViewport (iOS lo manda al mover la barra): ¿la hoja salta de vuelta?"""
from _r2 import *
from s2_arrastre import abre
async def main(b):
    ctx,pg,errs=await pagina(b,390,844,kb=True)
    await abre(pg,"shPay('d1',25000)"); await pg.evaluate("document.querySelector('#sheetBody .yp-more summary').click()"); await esperar(pg,300)
    await pg.focus('#pInt'); await pg.evaluate("__kb(336,0)"); await esperar(pg,400)
    a=await pg.evaluate("$('sheet').scrollTop")
    await pg.evaluate("$('sheet').scrollTop=0"); await esperar(pg,200); b0=await pg.evaluate("$('sheet').scrollTop")
    await pg.evaluate("__vv.dispatchEvent(new Event('scroll'))"); await esperar(pg,300); c=await pg.evaluate("$('sheet').scrollTop")
    await pg.evaluate("$('sheet').scrollTop=0"); await esperar(pg,100)
    await pg.evaluate("__vv.dispatchEvent(new Event('resize'))"); await esperar(pg,300); d=await pg.evaluate("$('sheet').scrollTop")
    print({'con_foco':a,'la_persona_sube':b0,'tras_vv_scroll':c,'tras_vv_resize':d})
if __name__=='__main__': run(main)
