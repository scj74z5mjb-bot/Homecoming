"""s4b: «Ya pagué» con «Cambiar intereses o fecha» abierto, teclado falso (offsetTop 0 y 40), foco en cada campo, ES y EN, día y noche"""
from _r2 import *
from s2_arrastre import abre
from s4_teclado import mide
async def main(b):
    out=[]
    for (W,H,KBH) in [(320,568,260),(390,844,336),(440,956,378)]:
      for lang in ('es','en'):
        for tema in ('light','dark'):
          for top in (0,40):
            ctx,pg,errs=await pagina(b,W,H,tema=tema,lang=lang,kb=True)
            tag=f'{W} {lang} {tema} top{top}'
            await abre(pg,"shPay('d1')")
            await pg.evaluate("document.querySelector('#sheetBody .yp-more summary').click()"); await esperar(pg,400)
            for f in ('#pTotal','#pInt','#pDate','#pTotal'):
                await pg.focus(f); await pg.evaluate("([k,t])=>__kb(k,t)",[KBH,top]); await esperar(pg,350)
                m=await mide(pg); out.append((tag,f,m))
            # escribir y ver que el pie sigue y el campo a la vista
            await pg.focus('#pInt'); await pg.keyboard.type('1234'); await esperar(pg,300); out.append((tag,'pInt tecleado',await mide(pg)))
            out.append((tag,'errs',errs[:3])); await ctx.close()
    bad=[o for o in out if o[1]!='errs' and (not o[2]['hoja_ok'] or not o[2]['btn'] or o[2]['btn'][4]!='ok' or not o[2]['foco'][3] or o[2]['foco'][4]!='ok' or o[2]['hscroll'])]
    for o in bad: print('MAL',json.dumps(o,ensure_ascii=False)[:380])
    print('total',len(out),'mal',len(bad)); print([o for o in out if o[1]=='errs' and o[2]])
    for o in out[:6]: print(json.dumps(o,ensure_ascii=False)[:380])
if __name__=='__main__': run(main)
