"""s12: pila de verdad: grupo Casa (bgAmt escrito) → «Anotar en Casa» (pfhand) → escribir → arrastrar → atrás → la de abajo con lo escrito → arrastrar; con teclado falso"""
from _r2 import *
from s2_arrastre import abre, tipo, st
async def main(b):
    ctx,pg,errs=await pagina(b,390,844,kb=True)
    await abre(pg,"shBgGroup('casa')"); v0=await pg.input_value('#bgAmt')
    await tipo(pg,'#bgAmt','123456'); await pg.evaluate("__kb(336,0)"); await esperar(pg,300); a=await st(pg)
    await pg.click('[data-action=bg-log]'); await esperar(pg,900); b1=await st(pg)
    ids=await pg.evaluate("[...document.querySelectorAll('#sheetBody input')].filter(x=>x.offsetParent).map(x=>x.id+':'+x.type)")
    print('ARRIBA',b1['h3'],b1['open'],ids,await pg.evaluate("[...document.querySelectorAll('#sheetBody [data-action]')].map(x=>x.dataset.action).join(' ')")); f=[i.split(':')[0] for i in ids if 'date' not in i][0]
    await pg.focus('#'+f); await esperar(pg,300); b2=await st(pg)
    await pg.keyboard.type('777'); await pg.evaluate("document.activeElement.blur();__kb(0)"); await esperar(pg,300)
    await V.arrastrar(pg,200); c=await st(pg)
    await pg.keyboard.press('Escape'); await esperar(pg,900); d=await st(pg); val=await pg.evaluate("($('bgAmt')||{}).value")
    await V.arrastrar(pg,200); e=await st(pg)
    await pg.fill('#bgAmt',v0); await esperar(pg,100); await V.arrastrar(pg,200); g=await st(pg)
    print(json.dumps({'grupo_escrito_kb':[a['h3'],a['kb'],a['dirty']],'arriba':[b1['h3'],b1['kb'],ids],'arriba_foco':[b2['kb'],b2['act']],'arriba_escrita_arrastre':[c['open'],c['h3']],
      'esc':[d['open'],d['h3'],val,d['dirty'],d['kb'],d['vars']],'abajo_arrastre':[e['open'],e['h3']],'abajo_vuelto_a_%s'%v0:[g['open'],g['h3']],'errs':errs[:3]},ensure_ascii=False))
if __name__=='__main__': run(main)
