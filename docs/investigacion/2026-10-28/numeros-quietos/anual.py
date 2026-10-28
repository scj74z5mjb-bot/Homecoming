import sys, os, datetime
sys.path.insert(0, os.path.join(os.environ['WT'], 'pruebas', 'v770'))
from _v770 import solo_este, reloj_de
TX = "()=>{const v=document.getElementById('view');return {mes:[...v.querySelectorAll('#payOrder .row-btn, #payOrder #mnTot')].map(e=>e.innerText.replace(/\\s+/g,' ').trim()),yearly:(v.querySelector('#yearlyCard')||{}).innerText}}"
SH = "()=>{const b=document.getElementById('sheetBody');return {txt:b.innerText.replace(/\\s+/g,' ').slice(0,500),inputs:[...b.querySelectorAll('input,select')].map(i=>[i.id,i.name,i.type,i.value,(i.closest('label,.field')||{}).innerText]),botones:[...b.querySelectorAll('button')].map(x=>x.innerText.trim())}}"
async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(440, 956, reloj=reloj_de(datetime.date(2026, 10, 28)))
    await pg.evaluate("()=>{loadDemo('base');S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.toured=true;save(true);tab='savings';render(true);}"); await pg.wait_for_timeout(900)
    R['antes'] = await pg.evaluate(TX)
    R['yearly'] = await pg.evaluate("()=>JSON.stringify(S.yearly)")
    await pg.evaluate("()=>shYearlyView(S.yearly[0].id)"); await pg.wait_for_timeout(800)
    R['hoja_item'] = await pg.evaluate(SH)
    await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(400)
    await pg.evaluate("()=>shYearlyView('y3')"); await pg.wait_for_timeout(800)
    await pg.locator('#sheetBody button', has_text='Ya lo pagué').first.click(); await pg.wait_for_timeout(900)
    R['tras_tocar'] = await pg.evaluate(SH)
    R['tras_guardar'] = await pg.evaluate(SH)
    await pg.evaluate("()=>{closeSheet(true);tab='savings';render(true);}"); await pg.wait_for_timeout(900)
    R['despues'] = await pg.evaluate(TX)
    R['yearly_despues'] = await pg.evaluate("()=>JSON.stringify(S.yearly)")
    R['errores'] = errs
    await ctx.close(); return R
if __name__ == '__main__':
    solo_este('anual', caso)
