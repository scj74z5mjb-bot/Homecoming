# v7.34 · «Tu plata» (spec 6e9 B, fase 1): los números cuadran con Hoy y el recibo, por semana, el orden cuando te pagan con ✓ que salen de lo anotado,
# lo básico con ejemplos, la línea de quincena en el salario, el recordatorio del día de pago y los consejos nuevos de la pestaña. Usa assert y reloj fijo.
import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
import asyncio,json
from playwright.async_api import async_playwright
HOY='2026-09-28T10:00:00-06:00'
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=_os.environ.get('CHROME') or None)
    async def nueva(W=390,tema='light'):
      ctx=await b.new_context(viewport={'width':W,'height':900},device_scale_factor=2,locale='es-CR',timezone_id='America/Costa_Rica',color_scheme=tema)
      pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.clock.set_fixed_time(HOY); await pg.goto(APP); await pg.wait_for_timeout(300)
      await pg.evaluate("loadDemo('base');S.lang='es';S.toured=true;S.tips={debts:1,progress:1,money:1};save();tab='savings';render()"); await pg.wait_for_timeout(400)
      return ctx,pg,errs
    async def w(pg,ms=300): await pg.wait_for_timeout(ms)

    # 1) la pestaña y los números
    ctx,pg,errs=await nueva()
    R['tab_named_tu_plata']=await pg.evaluate("document.querySelector('.tab.on').textContent.trim()==='Tu plata'&&document.querySelector('#view h1').textContent==='Tu plata'")
    R['left_equals_freecash']=await pg.evaluate("document.querySelector('#moneyCard .big').textContent===money(freeCash())")
    R['week_rule']=await pg.evaluate("(()=>{const f=freeCash(),d=paydays().days,wk=weekAmount();return wk===Math.floor(7*Math.floor(f/d)/1000)*1000&&wk*d/7<=f&&wk%1000===0})()")
    R['week_shown']=await pg.evaluate("document.getElementById('mnWeek').textContent.includes(money(weekAmount()))")
    mc=await pg.inner_text('#moneyCard'); R['card_simple']=mc.count('\n\n')<=3 and 'por día' not in mc and 'quincena' not in mc  # v7.34 · pedido de Wilmer: número, una línea y el enlace
    R['card_one_font_line']=await pg.evaluate("document.querySelectorAll('#moneyCard p').length<=2")
    await pg.click('#moneyCard'); await w(pg)
    R['card_opens_receipt']=await pg.evaluate("document.querySelector('#sheetBody .receipt')!==null")
    rec=await pg.evaluate("[...document.querySelectorAll('#sheetBody .receipt .tot strong')].map(x=>x.textContent)")
    R['receipt_same_number']=await pg.evaluate(f"{json.dumps(rec)}.includes(money(freeCash()))")
    await pg.evaluate("closeSheet(true);tab='today';render()"); await w(pg)
    R['today_same_number']=await pg.evaluate("document.getElementById('untilCard').textContent.includes(money(freeCash()))")
    R['no_overflow_390']=await pg.evaluate("tab='savings';render();document.documentElement.scrollWidth<=innerWidth")
    R['errors_numbers']=errs; await ctx.close()

    # 2) casos: sin gastos básicos, y cuando no alcanza
    ctx,pg,errs=await nueva(320,'dark')
    R['no_overflow_320_dark']=await pg.evaluate("document.documentElement.scrollWidth<=innerWidth")
    await pg.evaluate("S.essentials=0;save();render()"); await w(pg)
    t0=await pg.inner_text('#moneyCard'); R['no_ess_asks']='Agregá tus gastos básicos' in t0 and not await pg.evaluate("!!document.getElementById('mnWeek')")
    await pg.evaluate("S.essentials=1400000;save();render()"); await w(pg)
    t1=await pg.inner_text('#moneyCard'); R['short_no_week']='no alcanza por' in t1.lower() and not await pg.evaluate("!!document.getElementById('mnWeek')") and 'Por semana' not in await pg.inner_text('#payOrder')
    R['errors_cases']=errs; await ctx.close()

    # 3) el orden: los ✓ salen de lo anotado y tocar no cambia números
    ctx,pg,errs=await nueva()
    await pg.evaluate("S.fund.log=[];save();render()"); await w(pg)
    before=await pg.evaluate("JSON.stringify([S.budget,S.fund,S.essentials,S.payments.length,freeCash()])")
    R['fund_not_done_without_log']='Apartado ✓' not in await pg.inner_text('#payOrder')
    R['debts_not_done_while_pending']='Pagadas este mes ✓' not in await pg.inner_text('#payOrder')
    await pg.click('#payOrder [data-action=fund]'); await w(pg); R['fund_row_opens_add']=await pg.evaluate("!!document.getElementById('fAmt')")
    await pg.evaluate("closeSheet(true)"); await w(pg)
    R['tap_changes_nothing']=await pg.evaluate(f"JSON.stringify([S.budget,S.fund,S.essentials,S.payments.length,freeCash()])==={json.dumps(before)}")
    await pg.click('#payOrder [data-action=fund]'); await w(pg); await pg.fill('#fAmt','60000'); await pg.click('[data-action=fund-save]'); await w(pg,500)
    await pg.evaluate("tab='savings';render()"); await w(pg)
    R['fund_done_after_add']='Apartado ✓' in await pg.inner_text('#payOrder')
    await pg.evaluate("monthPayments().filter(x=>!x.paid).forEach((x,i)=>S.payments.push({id:'t'+i,debt:x.d.id,date:localISO(),total:x.amount,interest:0,ins:0}));save();render()"); await w(pg)
    R['debts_done_after_paying']='Pagadas este mes ✓' in await pg.inner_text('#payOrder')
    R['ok_rows_not_struck']=await pg.evaluate("[...document.querySelectorAll('#payOrder .row-btn.ok .amt')].every(x=>getComputedStyle(x).textDecorationLine!=='line-through')")
    await pg.click('#payOrder [data-tab=today]'); await w(pg,500); R['debts_row_goes_to_today']=await pg.evaluate("tab==='today'")
    R['errors_order']=errs; await ctx.close()

    # 4) consejo, lo básico, salario, calendario, recorrido
    ctx,pg,errs=await nueva()
    R['tip_card_when_card']='tarjeta de crédito' in await pg.inner_text('#moneyTip')
    await pg.evaluate("S.debts=S.debts.filter(d=>debtType(d)!=='card');save();render()"); await w(pg)
    R['tip_fund_without_card']='Usarlo no es fallar' in await pg.inner_text('#moneyTip')
    await pg.evaluate("shEss()"); await w(pg); te=await pg.inner_text('#sheetBody')
    R['ess_examples']='pulpería' in te and 'ya están en Deudas' in te and 'lo de vez en cuando' in te
    await pg.evaluate("closeSheet(true);shSettings()"); await w(pg); R['settings_salary_hint']='por quincena, sumá las dos' in await pg.inner_text('#sheetBody')
    await pg.evaluate("closeSheet(true)")
    ics=await pg.evaluate("remindersICS()"); R['ics_payday']='UID:homecoming-payday' in ics and 'Hoy te pagan' in ics and ics.count('BEGIN:VEVENT')==await pg.evaluate("S.debts.filter(d=>d.balance>0).length")+1
    await pg.evaluate("S.tips={debts:1,progress:1,savings:true};save();tab='today';render()"); await w(pg)
    await pg.evaluate("tab='savings';render();tipsMaybe()"); await w(pg,1500)
    R['new_tips_even_if_old_seen']='Lo que te queda' in await pg.evaluate("(document.getElementById('tour')||{}).innerText||''")
    R['errors_misc']=errs; await ctx.close()

    # 5) bienvenida: la línea de quincena en la pregunta del salario
    ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR'); pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto(APP); await w(pg); await pg.evaluate("S.lang='es';onbStep=4;render()"); await w(pg)
    R['onb_salary_hint']='por quincena, sumá las dos' in await pg.inner_text('#view')
    R['errors_onb']=errs; await ctx.close()

    # 6) inglés
    ctx,pg,errs=await nueva()
    await pg.evaluate("S.lang='en';save();render()"); await w(pg)
    R['english_tab']=await pg.evaluate("document.querySelector('.tab.on').textContent.trim()==='Money'")&('Per week' in await pg.inner_text('#moneyCard'))
    R['errors_en']=errs; await ctx.close()
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=0))
  malos=[k for k,v in R.items() if v is False or (k.startswith('errors') and v)]
  assert not malos, malos
asyncio.run(main())
