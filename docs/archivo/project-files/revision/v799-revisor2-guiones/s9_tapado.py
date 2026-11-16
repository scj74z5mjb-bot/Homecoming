"""s9: en «Ya pagué» con «Cambiar intereses o fecha» abierto y teclado, escribir en Intereses: ¿el campo queda bajo «Anotar el pago» pegado?"""
from _r2 import *
from s2_arrastre import abre
from s4_teclado import mide
async def main(b):
    for (W,H,KBH,top) in [(440,956,378,40),(440,956,378,0),(390,844,336,40),(390,844,336,0),(320,568,260,0),(360,640,260,0)]:
        ctx,pg,errs=await pagina(b,W,H,kb=True)
        await abre(pg,os.environ.get('ABRE',"shPay('d1')")); await pg.evaluate("document.querySelector('#sheetBody .yp-more summary').click()"); await esperar(pg,400)
        await pg.focus('#pInt'); await pg.keyboard.press('Control+A'); await pg.keyboard.press('Delete'); await pg.evaluate("([k,t])=>__kb(k,t)",[KBH,top]); await esperar(pg,400)
        a=await mide(pg); h0=await pg.evaluate("$('sheetBody').scrollHeight")
        res=[]
        for txt in os.environ.get('TXT','12345'):
            await pg.keyboard.type(txt); await esperar(pg,250)
            m=await mide(pg); res.append((await pg.input_value('#pInt'),m['foco'][1:],m['btn'][1:3]))
        h1=await pg.evaluate("$('sheetBody').scrollHeight"); w=await pg.evaluate("[$('pWarn').textContent.slice(0,60),$('pOver').textContent.slice(0,60),($('pHint')||{}).textContent]")
        print(W,H,'top',top,'antes',a['foco'][1:],a['btn'][1:3],'alto',h0,'->',h1); [print('   ',r) for r in res]; print('   textos',w)
        await pg.screenshot(path=f'shots/tapado_{W}_{top}.png')
        await ctx.close()
if __name__=='__main__': run(main)
