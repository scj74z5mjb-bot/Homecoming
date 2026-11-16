"""s3: pila de hojas de verdad (una hoja abierta desde otra) con algo escrito, y arrastrar"""
from _r2 import *
from s2_arrastre import abre, tipo, st
async def main(b):
    ctx,pg,errs=await pagina(b,390,844)
    R={}
    await abre(pg,"shBgGroup('casa')")
    R['botones grupo']=await pg.evaluate("[...document.querySelectorAll('#sheetBody [data-action]')].map(x=>x.dataset.action+':'+x.textContent.trim().slice(0,25))")
    await abre(pg,"shYearlyView('y1')")
    R['botones yv']=await pg.evaluate("[...document.querySelectorAll('#sheetBody [data-action]')].map(x=>x.dataset.action+':'+x.textContent.trim().slice(0,25)+':'+(x.dataset.id||''))")
    # settings -> set:name
    await abre(pg,"shSettings()"); await pg.evaluate("shSetField('name')"); await esperar(pg,800)
    a=await st(pg); f=await pg.evaluate("(()=>{const i=[...document.querySelectorAll('#sheetBody input')].find(x=>x.offsetParent);return i&&i.id})()")
    await tipo(pg,'#'+f,'Ana'); await V.arrastrar(pg,200); c=await st(pg)
    await pg.keyboard.press('Escape'); await esperar(pg,700); d=await st(pg)
    R['settings>nombre']={'h3':a['h3'],'campo':f,'tras_arrastre':[c['open'],c['h3']],'tras_esc':[d['open'],d['h3'],d['full']]}
    for k_,v in R.items(): print(k_,'=>',json.dumps(v,ensure_ascii=False)[:600])
    print('errs',errs[:5])
if __name__=='__main__': run(main)
