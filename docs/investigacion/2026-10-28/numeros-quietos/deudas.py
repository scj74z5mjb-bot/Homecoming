import sys, os, datetime
sys.path.insert(0, os.path.join(os.environ['WT'], 'pruebas', 'v770'))
from _v770 import solo_este, reloj_de
LEE = r"""()=>[...document.querySelectorAll('#payOrder .row-btn, #payOrder #mnTot')].map(e=>e.innerText.replace(/\s+/g,' ').trim())"""
async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(440, 956, reloj=reloj_de(datetime.date(2026, 10, 28)))
    await pg.evaluate("()=>{loadDemo('base');S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.toured=true;save(true);tab='savings';render(true);}"); await pg.wait_for_timeout(900)
    R['antes'] = await pg.evaluate(LEE)
    R['pago_ejemplo'] = await pg.evaluate("()=>JSON.stringify(S.payments.slice(-1)[0])")
    R['deudas'] = await pg.evaluate("()=>monthPayments().map(x=>({n:x.d.name,plan:x.plan,paid:!!x.paid,pt:x.paidTotal}))")
    # Ya pagué de la primera fila pendiente, por la pantalla de Hoy
    await pg.evaluate("()=>{tab='today';render(true);}"); await pg.wait_for_timeout(700)
    b = pg.locator('#view button', has_text='Ya pagué').first
    R['hay_ya_pague'] = await b.count()
    if R['hay_ya_pague']:
        await b.click(); await pg.wait_for_timeout(800)
        R['hoja'] = await pg.evaluate("()=>document.getElementById('sheetBody').innerText.replace(/\\s+/g,' ').slice(0,300)")
        await pg.locator('#sheetBody button.btn').last.click(); await pg.wait_for_timeout(1200)
    await pg.evaluate("()=>{closeSheet&&closeSheet(true);tab='savings';render(true);}"); await pg.wait_for_timeout(900)
    R['despues'] = await pg.evaluate(LEE)
    R['deudas_despues'] = await pg.evaluate("()=>monthPayments().map(x=>({n:x.d.name,plan:x.plan,paid:!!x.paid,pt:x.paidTotal}))")
    R['errores'] = errs
    await ctx.close(); return R
if __name__ == '__main__':
    solo_este('deudas', caso)
