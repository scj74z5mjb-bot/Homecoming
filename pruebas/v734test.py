# v7.34 · «Tu plata» (spec 6e9 B, fase 1): los números cuadran con Hoy y el recibo, por semana (desde la v7.66, por día: spec 6o.1), el orden cuando te pagan con ✓ que salen de lo anotado,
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
    R['tab_named_tu_plata']=await pg.evaluate("document.querySelector('.tab.on').lastChild.textContent.trim()==='Tu plata'&&document.querySelector('#view h1').textContent==='Tu plata'")
    R['left_equals_freecash']=await pg.evaluate("document.querySelector('#moneyCard .big').textContent===money(freeCash())")
    # v7.66 · spec 6o.1 (C1, C2, C7): «Por semana» se quitó; en su lugar la cajita «Por día» (lo que te queda ÷ los días del período, a la centena hacia abajo)
    R['week_rule']=await pg.evaluate("(()=>{const f=freeCash(),d=paydays().days,dy=dayAmount();return dy===Math.floor(Math.floor(f/d)/100)*100&&dy*d<=f&&dy%100===0&&!document.getElementById('mnWeek')})()")
    R['week_shown']=await pg.evaluate("document.getElementById('mnDay').textContent.includes(money(dayAmount()))")
    mc=await pg.inner_text('#moneyCard'); R['card_simple']=mc.count('\n\n')<=3 and 'por día' not in mc and 'quincena' not in mc  # v7.34 · pedido de Wilmer: número, una línea y el enlace
    R['card_one_font_line']=await pg.evaluate("document.querySelectorAll('#moneyCard p').length<=2")
    R['card_no_door']=await pg.evaluate("!document.querySelector('#moneyCard .door,#moneyCard [data-action=until]')")  # spec 6l R (R2): Tu plata ya no tiene «Ver de dónde sale ›»; Hoy lo conserva
    await pg.evaluate("tab='today';render()"); await w(pg); await pg.click('#untilCard[data-action=until]'); await w(pg,900)   # v7.64 · 6m.2 a: la cajita es el botón  # spec 6l T6 opción A: el recibo se fue; Hoy lleva a «Tu mes» (antes card_opens_receipt y receipt_same_number)
    R['card_opens_tu_mes']=await pg.evaluate("tab==='savings'&&!sheetOpen()&&!!document.getElementById('payOrder')")
    R['tu_mes_same_number']=await pg.evaluate("document.getElementById('mnTot').textContent.includes(money(freeCash()))")
    await pg.evaluate("closeSheet(true);tab='today';render()"); await w(pg)
    R['today_same_number']=await pg.evaluate("document.getElementById('untilCard').textContent.includes(money(freeCash()))")
    R['no_overflow_390']=await pg.evaluate("tab='savings';render();document.documentElement.scrollWidth<=innerWidth")
    R['errors_numbers']=errs; await ctx.close()

    # 2) casos: sin gastos básicos, y cuando no alcanza
    ctx,pg,errs=await nueva(320,'dark')
    R['no_overflow_320_dark']=await pg.evaluate("document.documentElement.scrollWidth<=innerWidth")
    await pg.evaluate("S.essentials=0;save();render()"); await w(pg)
    t0=await pg.inner_text('#moneyCard'); R['no_ess_asks']='Anotá lo básico' in t0 and not await pg.evaluate("!!document.getElementById('mnDay')")   # v7.66 · 6o.1 C5: sin lo básico no hay «Por día» (antes mnWeek)
    await pg.evaluate("S.essentials=1400000;save();render()"); await w(pg)
    t1=await pg.evaluate("(document.querySelector('.cr-franja')||document.getElementById('moneyCard')).innerText")   # K344: en la v8 «No alcanza por» va arriba del número, en la franja y fuera de #moneyCard (fila 35 punto 4 c, Wil 14 nov 09:08:48Z)
    R['short_no_week']='no alcanza por' in t1.lower() and not await pg.evaluate("!!document.getElementById('mnDay')") and 'Por semana' not in await pg.inner_text('#payOrder')
    R['errors_cases']=errs; await ctx.close()

    # 3) el orden: los ✓ salen de lo anotado y tocar no cambia números
    ctx,pg,errs=await nueva()
    await pg.evaluate("S.fund.log=[];save();render()"); await w(pg)
    before=await pg.evaluate("JSON.stringify([S.budget,S.fund,S.essentials,S.payments.length,freeCash()])")
    R['fund_not_done_without_log']='Apartado ✓' not in await pg.inner_text('#payOrder')
    R['debts_not_done_while_pending']='Pagadas ✓' not in await pg.inner_text('#payOrder')   # v7.116 · 6bw.4 (opción 13): el rótulo es «Pagadas ✓»; con el viejo esta línea pasaba sola (6bw.6)
    await pg.evaluate("tab='progress';render()"); await w(pg)  # v7.83 · spec 6z.1: «Agregué» y «Usé» están en la tarjeta del ahorro de Progreso
    await pg.click('#fundBtns [data-action=fund][data-k=add]'); await w(pg); R['fund_row_opens_add']=await pg.evaluate("!!document.getElementById('fAmt')")  # spec 6l R (R4 a): la fila del ahorro baja a la tarjeta; «Agregué» de la tarjeta abre la hoja
    await pg.evaluate("closeSheet(true)"); await w(pg)
    R['tap_changes_nothing']=await pg.evaluate(f"JSON.stringify([S.budget,S.fund,S.essentials,S.payments.length,freeCash()])==={json.dumps(before)}")
    await pg.click('#fundBtns [data-action=fund][data-k=add]'); await w(pg); await pg.fill('#fAmt','60000'); await pg.click('[data-action=fund-save]'); await w(pg,500)  # 6l R (R4 a)
    await pg.evaluate("tab='savings';render()"); await w(pg)
    R['fund_done_after_add']='Apartado ✓' in await pg.inner_text('#payOrder')
    await pg.evaluate("monthPayments().filter(x=>!x.paid).forEach((x,i)=>S.payments.push({id:'t'+i,debt:x.d.id,date:localISO(),total:x.amount,interest:0,ins:0}));save();render()"); await w(pg)
    R['debts_done_after_paying']='Pagadas ✓' in await pg.inner_text('#payOrder')   # v7.116 · 6bw.4 (opción 13): «Pagadas este mes ✓» pasa a «Pagadas ✓»
    R['ok_rows_not_struck']=await pg.evaluate("[...document.querySelectorAll('#payOrder .row-btn.ok .amt')].every(x=>getComputedStyle(x).textDecorationLine!=='line-through')")
    await pg.click('#payOrder [data-action=month]'); await w(pg,500); R['debts_row_opens_month_here']=await pg.evaluate("tab==='savings'&&sheetOpen()&&document.querySelector('#sheetBody h3').textContent===t('this_month')")  # spec 6l R (R5): antes saltaba a Hoy (debts_row_goes_to_today); ahora abre «Pagos de este mes» encima de Tu plata
    R['errors_order']=errs; await ctx.close()

    # 4) consejo, lo básico, salario, calendario, recorrido
    ctx,pg,errs=await nueva()
    # v7.35 · la frase del día (6e9 E). v7.64 · 6m.1 j (Q4): el consejo sale siempre al final de Hoy (#dayTip) y ya no está en Tu plata (L32; prueba de 6m «Tu plata: sin el consejo»)
    R['tip_not_in_tu_plata']=await pg.evaluate("!document.getElementById('moneyTip')&&!document.getElementById('view').innerHTML.includes(tipOfDay().txt)")
    R['tip_rotates_daily']=await pg.evaluate("(tab='today',render(),document.querySelector('#dayTip .body').innerHTML===tipOfDay().txt)")
    await pg.evaluate("tab='savings';render()")
    await pg.evaluate("S.debts=S.debts.filter(d=>debtType(d)!=='card');save();render()"); await w(pg)
    # spec 6l T6: cambiar_before_amount era del recibo (shUntil), que se quitó
    R['agui_suggests']=await pg.evaluate("(S.aguinaldo=500000,S.aguiYear=today().getFullYear(),shSetField('sal'),(document.getElementById('ingSug')||{}).textContent||'').includes('te sugiero')")   # v7.66 · spec 6o.2 c: la sugerencia en filas de la hoja del ingreso (agui_plan se borró)
    await pg.evaluate("closeSheet(true);S.aguinaldo=0;save()")
    await pg.evaluate("shEss()"); await w(pg); te=await pg.inner_text('#sheetBody')
    R['ess_examples']='Casa, comida, pasajes, recibos' in te and 'ya está en Deudas' in te and 'Lo de vez en cuando' in te  # v7.65 (6n.9 e y anexo A): ess_sheet_b, ess_help y ess_help2 cortas
    await pg.evaluate("closeSheet(true);shSettings('sSal')"); await w(pg); R['settings_salary_hint']='por quincena, sumá las dos' in await pg.inner_text('#sheetBody')
    await pg.evaluate("closeSheet(true)")
    ics=await pg.evaluate("remindersICS()"); R['ics_payday']='UID:homecoming-payday' in ics and 'SUMMARY:Día de pago' in ics and ics.count('BEGIN:VEVENT')==await pg.evaluate("S.debts.filter(d=>d.balance>0).length")+1
    await pg.evaluate("S.tips={debts:1,progress:1,savings:true};save();tab='today';render()"); await w(pg)
    await pg.evaluate("tab='savings';render();tipsMaybe()"); await w(pg,1500)
    R['new_tips_even_if_old_seen']='Lo que te queda' in await pg.evaluate("(document.getElementById('tour')||{}).innerText||''")
    R['errors_misc']=errs; await ctx.close()

    # 5) bienvenida: la línea de quincena en la pregunta del salario
    ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR'); pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto(APP); await w(pg); await pg.evaluate("S.lang='es';onbStep=4;render()"); await w(pg)
    R['onb_salary_hint']='Quincena: sumá las dos' in await pg.inner_text('#view')
    R['errors_onb']=errs; await ctx.close()

    # 7) arreglos de la revisión adversarial (6e9 D)
    ctx,pg,errs=await nueva()
    # grave: después de la bienvenida el pago no se duplica
    await pg.evaluate("localStorage.clear();S=sample();S.lang='es';S.onboarded=false;Object.assign(onbData,{name:'',debt:3000000,pay:200000,sal:900000});onbFinish();S.toured=true;S.tips={debts:1,progress:1,money:1};save();wizOpen()"); await w(pg)
    R['onb_more_empty']=await pg.evaluate("wiz.more===null")
    await pg.evaluate("wiz.debts=[{id:'a',name:'Tarjeta A',type:'card',balance:900000,apr:36,min:120000,due:5,ins:0},{id:'b',name:'Préstamo B',type:'loan',balance:2100000,apr:20,min:80000,due:15,ins:0}];wiz.step=1;render()"); await w(pg)
    await pg.click('.wiz [data-action=wiz-next]'); await w(pg)
    R['onb_no_double']=await pg.evaluate("wiz.step===2&&$('wBudget').value===''&&wiz.budget===200000")
    # grave: recargar dentro de Armá tu plan no saca ni pierde lo escrito
    await pg.reload(); await w(pg,500)
    R['reload_keeps_wizard']=await pg.evaluate("!!wiz&&wiz.step===2&&wiz.debts.length===2&&!!document.getElementById('wBudget')")
    # Atrás guarda lo escrito
    await pg.fill('#wBudget','30000'); await pg.click('.wiz [data-action=wiz-back]'); await w(pg); await pg.click('.wiz [data-action=wiz-next]'); await w(pg)
    R['back_keeps_value']=await pg.evaluate("$('wBudget').value==='30,000'")
    # el total escrito: solo el aviso
    await pg.evaluate("$('wBudget').value=String(wizMins());wizBudgetPreview()"); tq=await pg.inner_text('#wBudgetR')
    R['total_hint_alone']='Escribiste el total' in tq and 'antes' not in tq
    # {need} alcanza para los dos caminos
    await pg.evaluate("wiz.debts=[{id:'p',name:'Préstamo',type:'loan',balance:11060562,apr:40.42,min:253926,due:5,ins:2165},{id:'t',name:'Tarjeta',type:'card',balance:1472692,apr:.43,min:1000,due:9,ins:0}];wiz.method='avalanche';render();$('wBudget').value='9601';wizBudgetPreview()")
    nd=await pg.evaluate("+(document.querySelector('#wBudgetR [data-action=wiz-use-need]')||{dataset:{v:0}}).dataset.v")   # 12.1 (6l Q): el monto está en la frase y en el botón «Usar»; se lee del botón
    R['need_both_paths']=await pg.evaluate(f"simulate(wiz.debts,wizMins()+{nd},'snowball').ok&&simulate(wiz.debts,wizMins()+{nd},'avalanche').ok&&!(simulate(wiz.debts,wizMins()+{nd}-1000,'snowball').ok&&simulate(wiz.debts,wizMins()+{nd}-1000,'avalanche').ok)")
    await pg.evaluate("wiz=null;render()"); await w(pg)
    R['draft_cleared']=await pg.evaluate("localStorage.getItem(KEY+'.wiz')===null")
    # Cambiar mi pago: la frase dice el mínimo y no sale si ya no está incluido
    await pg.evaluate("loadDemo('base');S.lang='es';S.debts[0].balance=0;save();tab='debts';render();shBudget()"); await w(pg)
    fb=await pg.inner_text('#sheetBody'); R['freed_says_minimum']='Incluye ₡55,500 de Tarjeta, que ya está en cero' in fb  # v7.96 · spec 6as: la d1 del ejemplo es «Tarjeta» (sh_budget_freed: «… de {name}, que ya está en cero.»); v7.52 · sin la palabra «mínimo»: «Incluye los {freed} de {name}» (spec 6l A)
    await pg.evaluate("S.budget=mins();save();closeSheet(true);shBudget()"); await w(pg)
    R['freed_hidden_when_not_included']='Incluye' not in await pg.inner_text('#sheetBody')
    await pg.evaluate("closeSheet(true)")
    # ✓ de deudas solo si lo pagado cubre el pago del mes
    await pg.evaluate("loadDemo('base');S.lang='es';monthPayments().filter(x=>!x.paid).forEach((x,i)=>S.payments.push({id:'q'+i,debt:x.d.id,date:localISO(),total:Math.round(x.amount/2),interest:0,ins:0}));save();tab='savings';render()"); await w(pg)
    R['partial_no_check']='Pagadas ✓' not in await pg.inner_text('#payOrder')   # v7.116 · 6bw.4 (opción 13): el rótulo es «Pagadas ✓»; con el viejo esta línea pasaba sola (6bw.6)
    # por día en dólares (v7.66 · 6o.1 C2: a la unidad; antes por semana)
    await pg.evaluate("S.cur='$';S.salary=3000;S.essentials=1500;S.budget=600;S.fund.monthly=100;S.yearly=[];S.debts.forEach(d=>{d.min=Math.min(d.min,150)});S.payments=[];save();render()"); await w(pg)
    # v7.95 · sin los pagos en colones del ejemplo: desde la v7.93 (spec 6ak.1) cada fila de deudas cuenta máx(su parte, lo pagado), y los pagos del ejemplo (₡305,000 este mes) dejaban «Lo que te queda» en negativo
    # v7.95 · desde la v7.80 (spec 6u B7) el por día sale de leftNow() (lo que te queda menos lo gastado), no de freeCash(); en dólares, a la unidad
    R['week_in_dollars']=await pg.evaluate("dayAmount()>0&&dayAmount()===Math.floor(leftNow()/paydays().days)&&!!document.getElementById('mnDay')")
    R['errors_fixes']=errs; await ctx.close()

    # 6) inglés
    ctx,pg,errs=await nueva()
    await pg.evaluate("S.lang='en';save();render()"); await w(pg)
    R['english_tab']=await pg.evaluate("document.querySelector('.tab.on').lastChild.textContent.trim()==='Money'")&('per day' in (await pg.inner_text('#mnTop')).lower())&('per week' not in (await pg.inner_text('#mnTop')).lower())   # v7.66 · 6o.1: antes «Per week»; v8 (6v8.4): el rótulo va en mayúsculas, se compara sin ellas
    R['errors_en']=errs; await ctx.close()
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=0))
  malos=[k for k,v in R.items() if v is False or (k.startswith('errors') and v)]
  assert not malos, malos
asyncio.run(main())
