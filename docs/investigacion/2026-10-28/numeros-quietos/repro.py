import sys, os, json
sys.path.insert(0, os.path.join(os.environ['WT'], 'pruebas', 'v770'))
from _v770 import solo_este, reloj_de
import datetime
LEE = r"""()=>{const v=document.getElementById('view'),tx=e=>e?e.innerText.replace(/\s+/g,' ').trim():null;
 return {tuMes:[...v.querySelectorAll('#payOrder .row-btn, #payOrder .mn-tot, #payOrder #mnTot')].map(tx), top:[...v.querySelectorAll('#mnTop .cajita')].map(tx), left:tx(v.querySelector('#moneyCard')), fund:tx(v.querySelector('#fundCard')),
   S:{fund:S.fund.balance, monthly:S.fund.monthly, log:fundLog().length}}}"""
async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(440, 956, reloj=reloj_de(datetime.date(2026, 10, 28)))
    await pg.evaluate("()=>{loadDemo('base');S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.toured=true;save(true);tab='savings';render(true);}"); await pg.wait_for_timeout(900)
    R['antes'] = await pg.evaluate(LEE)
    await pg.locator('#fundCard button', has_text='Agregué').first.click(); await pg.wait_for_timeout(800)
    R['hoja'] = await pg.evaluate("()=>document.getElementById('sheetBody').innerText.replace(/\\s+/g,' ').slice(0,300)")
    inp = pg.locator('#sheetBody input').first
    await inp.fill('20000'); await pg.wait_for_timeout(200)
    btns = await pg.evaluate("()=>[...document.querySelectorAll('#sheetBody button')].map(b=>b.innerText.trim())")
    R['botones'] = btns
    await pg.locator('#sheetBody button.btn').last.click(); await pg.wait_for_timeout(1200)
    await pg.evaluate("()=>{closeSheet&&closeSheet(true);tab='savings';render(true);}"); await pg.wait_for_timeout(900)
    R['despues'] = await pg.evaluate(LEE)
    R['errores'] = errs
    await ctx.close()
    return R
if __name__ == '__main__':
    solo_este('fundbug', caso)
