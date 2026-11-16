"""s10: con teclado, escribir letra por letra en cada campo de cada hoja; ¿el campo queda tapado por la fila pegada o fuera de lo visible?"""
from _r2 import *
from s2_arrastre import abre
from s4_teclado import mide
HOJAS=["shPay('d1',25000)","shPay('d2')","shExtra()","shYearly()","shYearly('y1')","shBgGroup('casa')","shEss()","shFund('in')","shFund('out')","shBudget()","shSetField('name')","shBgSplit()","shPaste()"]
TXT={'text':'9999999','date':None}
async def main(b):
    malos=[];n=0
    for (W,H,KBH) in [(320,568,260),(390,844,336),(440,956,378)]:
        ctx,pg,errs=await pagina(b,W,H,kb=True)
        for js in HOJAS:
            await abre(pg,js)
            await pg.evaluate("(()=>{const d=document.querySelector('#sheetBody details');if(d)d.open=true})()"); await esperar(pg,200)
            ids=await pg.evaluate("[...document.querySelectorAll('#sheetBody input,#sheetBody textarea')].filter(x=>x.offsetParent&&!/checkbox|radio|date|file/.test(x.type)&&x.id).map(x=>x.id)")
            for i in ids[:8]:
                await pg.focus('#'+i); await pg.evaluate("k=>__kb(k,0)",KBH); await esperar(pg,300)
                await pg.keyboard.press('Control+A'); await pg.keyboard.press('Delete')
                txt='Ñandú 99999 grande' if 'N' in i or 'name' in i.lower() else '9999999'
                for ch in txt:
                    await pg.keyboard.type(ch); await esperar(pg,60)
                    m=await mide(pg); n+=1
                    if m['foco'] and (m['foco'][4]!='ok' or not m['foco'][3]):
                        malos.append((W,js,i,await pg.input_value('#'+i),m['foco'],m['btn'])); break
                await pg.evaluate("__kb(0)"); await esperar(pg,100)
        await ctx.close()
    print('medidas',n,'campos tapados al escribir',len(malos))
    for x in malos: print(json.dumps(x,ensure_ascii=False)[:300])
if __name__=='__main__': run(main)
