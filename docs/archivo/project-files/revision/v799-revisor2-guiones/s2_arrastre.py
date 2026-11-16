"""s2: arrastrar hojas con y sin algo escrito, pila de hojas, select, checkbox"""
from _r2 import *
async def abre(pg,js):
    await pg.evaluate("()=>{for(let i=0;i<5;i++)closeSheet(true)}"); await esperar(pg,450)
    await pg.evaluate(f"()=>{{tab='today';render(true);{js}}}"); await esperar(pg,800)
async def tipo(pg,sel,txt):
    await pg.click(sel); await pg.fill(sel,''); await pg.type(sel,txt,delay=10); await esperar(pg,150)
async def st(pg): return await pg.evaluate(LEE)
async def main(b):
    ctx,pg,errs=await pagina(b,390,844)
    R={}
    # tipos de campo por hoja
    for js in ["shPay('d1')","shExtra()","shYearly()","shYearly('y1')","shBgGroup('casa')","shEss()","shFund('in')","shBudget()"]:
        await abre(pg,js)
        R['tipos '+js]=await pg.evaluate("()=>[...document.querySelectorAll('#sheetBody input,#sheetBody select,#sheetBody textarea')].map(x=>(x.id||'?')+':'+(x.type||x.tagName)+(x.offsetParent?'':'(oculto)'))")
    # 1 escribir y arrastrar
    await abre(pg,"shPay('d1')"); await tipo(pg,'#pTotal','15000'); await pg.evaluate("document.activeElement.blur()")
    await V.arrastrar(pg,200); R['1 pay escrito, arrastrar']=await st(pg)
    # 2 escribir y borrar hasta lo de antes
    await abre(pg,"shPay('d1')"); v0=await pg.input_value('#pTotal'); await tipo(pg,'#pTotal','15000'); await pg.fill('#pTotal',v0); await esperar(pg,100)
    await V.arrastrar(pg,200); R['2 pay vuelto a lo de antes (%r), arrastrar'%v0]=await st(pg)
    # 3 pila: pay escrito -> extra encima (sin escribir) -> arrastrar cierra la de arriba -> vuelve pay con el monto -> arrastrar no cierra
    await abre(pg,"shPay('d1')"); await tipo(pg,'#pTotal','15000'); await pg.evaluate("shExtra()"); await esperar(pg,800)
    a=await st(pg); await V.arrastrar(pg,200); b_=await st(pg); val=await pg.evaluate("($('pTotal')||{}).value")
    await V.arrastrar(pg,200); c=await st(pg)
    R['3 pila']={'arriba':a['h3'],'tras1':[b_['open'],b_['h3'],val,b_['dirty']],'tras2':[c['open'],c['h3']]}
    # 3b pila: extra escrito encima de pay escrito; arrastrar la de arriba no cierra
    await abre(pg,"shPay('d1')"); await tipo(pg,'#pTotal','15000'); await pg.evaluate("shExtra()"); await esperar(pg,800); await tipo(pg,'#xAmt','5000')
    await V.arrastrar(pg,200); d=await st(pg); R['3b pila arriba escrita']=[d['open'],d['h3'],d['dirty']]
    # 4 select: la persona cambia la deuda en pago extra sin escribir monto
    await abre(pg,"shExtra()")
    sel=await pg.evaluate("(()=>{const s=document.querySelector('#sheetBody select');return s?s.id:null})()")
    if sel:
        opts=await pg.evaluate(f"[...$('{sel}').options].map(o=>o.value)"); cur=await pg.input_value('#'+sel)
        other=[o for o in opts if o!=cur][0]
        await pg.focus('#'+sel); await pg.select_option('#'+sel,other); await esperar(pg,300)
        e=await st(pg); await V.arrastrar(pg,200); f=await st(pg); R['4 select cambiado por la persona']={'sel':sel,'dirty':e['dirty'],'tras':f['open'],'h3_mismo':e['h3']==f['h3']}
        # 4b código cambia el select (sin foco) -> no cuenta
        await abre(pg,"shExtra()"); await pg.evaluate(f"(()=>{{const s=$('{sel}');s.value=s.options[1].value;s.dispatchEvent(new Event('change',{{bubbles:true}}))}})()"); await esperar(pg,300)
        g=await st(pg); R['4b select por código']=g['dirty']
        # 4c la persona toca el select, el código lo cambia después (abrir otra deuda) -> ?
    # 5 checkbox solo
    await abre(pg,"shYearly()")
    cb=await pg.evaluate("(()=>{const c=[...document.querySelectorAll('#sheetBody input[type=checkbox]')].find(x=>x.offsetParent);return c?(c.id||'cb'):null})()")
    if cb:
        await pg.evaluate("(()=>{const c=[...document.querySelectorAll('#sheetBody input[type=checkbox]')].find(x=>x.offsetParent);c.click()})()"); await esperar(pg,300)
        h=await st(pg); await V.arrastrar(pg,200); i=await st(pg); R['5 solo checkbox']={'cb':cb,'dirty':h['dirty'],'abierta':i['open']}
    # 6 Ya pagué: escribir y abrir «Cambiar intereses o fecha»
    await abre(pg,"shPay('d1')"); await tipo(pg,'#pTotal','15000')
    m=await pg.evaluate("(()=>{const x=document.querySelector('#sheetBody .yp-more, #sheetBody [data-action*=more], #sheetBody summary');if(!x)return null;x.click();return x.className+'|'+(x.dataset.action||'')})()"); await esperar(pg,500)
    j=await st(pg); R['6 pay escrito y abrir intereses']={'ctl':m,'dirty':j['dirty'],'monto':await pg.evaluate("($('pTotal')||{}).value")}
    # 7 solo cambiar la fecha en Ya pagué
    await abre(pg,"shPay('d1')"); await pg.evaluate("(()=>{const x=document.querySelector('#sheetBody .yp-more, #sheetBody summary');if(x)x.click()})()"); await esperar(pg,400)
    dt=await pg.evaluate("(()=>{const d=document.querySelector('#sheetBody input[type=date]');if(!d)return null;d.focus();d.value='2026-10-20';d.dispatchEvent(new Event('input',{bubbles:true}));d.dispatchEvent(new Event('change',{bubbles:true}));return d.id})()"); await esperar(pg,300)
    k=await st(pg); await V.arrastrar(pg,200); l=await st(pg); R['7 solo fecha']={'id':dt,'dirty':k['dirty'],'abierta':l['open']}
    # 8 grupo PRO: escribir monto, arrastrar
    await abre(pg,"shBgGroup('casa')"); f1=await pg.evaluate("(()=>{const i=[...document.querySelectorAll('#sheetBody input')].find(x=>x.offsetParent&&x.type!=='checkbox');return i&&i.id})()")
    await tipo(pg,'#'+f1,'1234'); await V.arrastrar(pg,200); n=await st(pg); R['8 grupo escrito']={'campo':f1,'abierta':n['open']}
    # 9 hoja sin nada: cierra
    await abre(pg,"shBgGroup('casa')"); await V.arrastrar(pg,200); o=await st(pg); R['9 grupo sin nada']=o['open']
    for k_,v in R.items(): print(k_,'=>',json.dumps(v,ensure_ascii=False)[:400])
    print('errs',errs[:5])
if __name__=="__main__": run(main)
