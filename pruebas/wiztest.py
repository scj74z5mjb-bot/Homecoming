import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
import asyncio,json
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes
URL=APP
LAYOUT='''(W)=>{const out=[],mis=[];document.querySelectorAll('#view input,#view select,#view button,#view .result,#view .wz-why,#view .wz-row,#view .step-row').forEach(e=>{if(!e.offsetParent)return;const q=e.getBoundingClientRect();if(q.right>W-1||q.left<-1)out.push((e.id||e.className||e.tagName)+' '+Math.round(q.left)+'-'+Math.round(q.right));});
 document.querySelectorAll('#view .two').forEach(t=>{const ins=[...t.querySelectorAll('input,select')].filter(x=>x.offsetParent).map(x=>Math.round(x.getBoundingClientRect().bottom));if(ins.length>1&&Math.max(...ins)-Math.min(...ins)>1)mis.push(ins.join('/'));});
 return {out,mis,docW:document.documentElement.scrollWidth};}'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME); R={}; lay=[]
    for W in [390,360,320]:
      ctx=await b.new_context(viewport={'width':W,'height':844},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.clock.install(time='2026-11-23T10:00:00-06:00')
      await pg.goto(URL); await pg.wait_for_timeout(400)
      async def chk(name):
        m=await pg.evaluate(LAYOUT,W)
        if m['out'] or m['mis'] or m['docW']>W: lay.append((W,name,m))
      async def shot(name):
        if W==390: await pg.screenshot(path=f'w-{name}.png')
      # onboarding quickly (real flow state)
      await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbStep=6;render()"); await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip');  # v7.24: el recorrido sale solo al entrar await pg.wait_for_timeout(500)   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
      await pg.evaluate("S.tips={debts:true,money:true,progress:true};save()")  # los consejos de cada pestaña no son de esta prueba: salen a los 700 ms y, con la máquina lenta, su capa (spec 6l A) atajaba el clic siguiente (ronda 1, M5)
      steps=await pg.evaluate("[...document.querySelectorAll('#stepsCard .step-row')].map(r=>r.dataset.step)")
      if W==390: R['steps_after_onboarding']=steps; R['counter']=await pg.evaluate("(document.querySelector('.steps-count')||{}).textContent")
      await shot('1-hoy-pasos'); await chk('hoy-steps')
      # Deudas banner
      await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(250)
      if W==390: R['debts_banner']=await pg.evaluate("!!document.getElementById('wizBanner')")
      await shot('2-deudas-aviso'); await chk('debts-banner')
      await pg.click('#wizBanner [data-action=wiz-open]'); await pg.wait_for_timeout(300); await shot('3-wiz-inicio'); await chk('wiz0')
      await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(300)
      await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(200)   # nothing entered -> error
      if W==390: R['empty_list_rejected']=await pg.evaluate("document.getElementById('wErr').textContent")
      # debt 1: card
      await pg.fill('#wName','Tarjeta BCR'); await pg.fill('#wBal','850000'); await pg.fill('#wMin','60000'); await pg.select_option('#wDue','8')
      await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(250)
      if W==390: R['missing_rate_rejected']=await pg.evaluate("document.getElementById('wErr').textContent")
      await pg.fill('#wApr','38'); await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(300)
      # debt 2: loan with insurance
      await pg.click('#wType [data-v=loan]'); await pg.wait_for_timeout(100)
      if W==390: R['loan_shows_ins']=await pg.evaluate("document.getElementById('wInsWrap').style.display!=='none'&&document.getElementById('wMinL').textContent")
      await pg.fill('#wName','Préstamo Coopenae'); await pg.fill('#wBal','2400000'); await pg.fill('#wApr','19'); await pg.fill('#wMin','85000'); await pg.select_option('#wDue','15'); await pg.fill('#wIns','6000')
      await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(300)
      # debt 3: card, rate unknown, entered and finished with "Ya anoté todas"
      await pg.fill('#wName','Tarjeta de tienda'); await pg.fill('#wBal','260000'); await pg.check('#wUnk'); await pg.click('#sheet.open [data-action=close]'); await pg.wait_for_timeout(800); await pg.fill('#wMin','20000'); await pg.select_option('#wDue','22')
      await shot('4-wiz-deuda'); await chk('wiz1')
      await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(300)
      wz=await pg.evaluate("wiz.debts.map(d=>[d.name,d.type,d.balance,d.apr,d.aprUnknown,d.min,d.due,d.ins])")
      if W==390: R['wizard_debts']=wz; R['budget_default']=await pg.evaluate("document.getElementById('wBudget').value")
      await pg.fill('#wBudget','0'); await pg.dispatch_event('#wBudget','input'); await pg.wait_for_timeout(100)
      if W==390: R['zero_line']=await pg.evaluate("document.getElementById('wBudgetR').textContent")
      m=await pg.evaluate("wizMins()"); await pg.fill('#wBudget',str(260000-m)); await pg.wait_for_timeout(100); await shot('5-wiz-pago'); await chk('wiz2')
      if W==390: R['extra_line']=await pg.evaluate("document.getElementById('wBudgetR').textContent")
      await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(300)
      await pg.fill('#wFund','20000'); await pg.wait_for_timeout(100); await shot('6-wiz-ahorro'); await chk('wiz3')
      if W==390: R['fund_line']=await pg.evaluate("document.getElementById('wFundR').textContent")
      await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(400); await shot('7-wiz-metodo'); await chk('wiz4')
      if W==390:
        R['method_screen']=await pg.evaluate('''()=>{const A=simulate(wiz.debts,wiz.budget,'avalanche'),Sn=simulate(wiz.debts,wiz.budget,'snowball');const txt=document.getElementById('view').textContent;
          const has=x=>txt.includes(x);return {snow_months:Sn.months,aval_months:A.months,snow_int:money(Sn.interest),aval_int:money(A.interest),diff_hours:Math.round((Sn.interest-A.interest)/hourly()),
          /* Camino C (spec 6l A, F4): el paso 4 dice la deuda sugerida, la diferencia de intereses en plata y ofrece la otra en una fila-puerta */
          shows_diff:Math.abs(Sn.interest-A.interest)<hourly()?/casi igual/.test(txt):has(money(Math.abs(Sn.interest-A.interest))),shows_target:has(wizTarget(wiz.pick).name),says_sugiero:/Te sugiero empezar por/.test(txt),other_door:document.querySelectorAll('.wz-sug [data-action=wiz-choose]').length>1,no_nicknames:!/Bola de nieve|Avalancha|camino/.test(txt),recommended:(document.querySelector('.wz-sug')||{dataset:{}}).dataset.sug};}''')
      await pg.click('.wiz [data-action=wiz-choose]'); await pg.wait_for_timeout(300); await shot('8-wiz-plan'); await chk('wiz5')
      if W==390:
        R['result_rows_sum']=await pg.evaluate("[...document.querySelectorAll('.wz-row strong')].reduce((s,e)=>s+Number(e.textContent.replace(/[^\\d]/g,'')),0)")
        R['result_budget']=await pg.evaluate("wiz.budget")
      await pg.click('[data-action=wiz-finish]'); await pg.wait_for_timeout(600)
      if W==390: R['q54_sale']=await pg.locator('#sheet.open #q54Save').count()==1
      if await pg.locator('#sheet.open #q54Save').count():
        await pg.click('#q54Save'); await pg.wait_for_timeout(450)
      if W==390:
        R['q54_cerrada_sin_pagos']=await pg.evaluate("S.payments.length===0&&!document.getElementById('sheet').classList.contains('open')")
        R['after']=await pg.evaluate("({tab,planDone:S.planDone,debts:S.debts.map(d=>d.name),budget:S.budget,fund:S.fund.monthly,method:S.method,sumMonth:monthPayments().reduce((s,x)=>s+x.amount,0),banner:!!document.getElementById('wizBanner')})")
      await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(250)
      # Desde Hoy A (spec 6l, F4) «Tus próximos pasos» pinta un solo paso y el paso «pay» ya no existe: steps_after_plan, after_ess, yearly_step y after_dismiss traen 0 o 1 elemento (antes 3, 3, 2 y 1); stepsList() entero sale en steps_all
      steps2=await pg.evaluate("[...document.querySelectorAll('#stepsCard .step-row')].map(r=>r.dataset.step)")
      if W==390: R['steps_all']=await pg.evaluate("typeof stepsList==='function'?stepsList().map(s=>s.k):null")
      # v7.114 · spec 6bn.8 b (reemplaza a 6bn.8): del 1 nov al 20 dic, sin el aguinaldo de este año, el paso «Tu aguinaldo» va después de los urgentes («no cubre», «Armá tu plan») y antes de los demás.
      # Aquí el plan está recién armado y el pago cubre: no hay paso urgente, así que va primero y Hoy pinta solo ese, que no trae «No tengo» (con un urgente saldrían dos: v7114/agui_q.py).
      # Se comprueba aquí, y después se anota el aguinaldo de este año para que lo que sigue (ess → rate → yearly → «No tengo» → sin pasos) compruebe lo mismo en cualquier fecha.
      agui=await pg.evaluate("(n=>({en_fecha:n.getMonth()===10||(n.getMonth()===11&&n.getDate()<=20),lista:stepsList().map(s=>s.k),pinta:[...document.querySelectorAll('#stepsCard .step-row')].map(r=>r.dataset.step)}))(today())")
      if W==390: R['agui_primero']=agui
      assert (agui['lista'][0]=='agui' and agui['pinta']==['agui'] and agui['lista'].count('agui')==1) if agui['en_fecha'] else ('agui' not in agui['lista']), agui
      await pg.evaluate("S.aguinaldo=S.salary;S.aguiYear=today().getFullYear();save();render()"); await pg.wait_for_timeout(250)
      steps2=await pg.evaluate("[...document.querySelectorAll('#stepsCard .step-row')].map(r=>r.dataset.step)")
      if W==390: R['steps_all']=await pg.evaluate("stepsList().map(s=>s.k)")
      if W==390: R['steps_after_plan']=steps2; R['counter2']=await pg.evaluate("(document.querySelector('.steps-count')||{}).textContent")
      await shot('9-hoy-pasos-despues'); await chk('hoy-steps-2')
      if W==390:
        await pg.evaluate("S.essentials=450000;save();render()"); await pg.wait_for_timeout(150); R['after_ess']=await pg.evaluate("[...document.querySelectorAll('#stepsCard .step-row')].map(r=>r.dataset.step)")
        await pg.evaluate("S.debts.forEach(d=>{d.aprUnknown=false});S.yearly=[];save();render()"); await pg.wait_for_timeout(150); R['yearly_step']=await pg.evaluate("[...document.querySelectorAll('#stepsCard .step-row')].map(r=>r.dataset.step)")
        await pg.click('[data-action=dismiss]'); await pg.wait_for_timeout(400); R['after_dismiss']=await pg.evaluate("[...document.querySelectorAll('#stepsCard .step-row')].map(r=>r.dataset.step)")
        await pg.evaluate("wizOpen()")
        for _ in range(10):
          acts=await pg.evaluate("[...document.querySelectorAll('#view [data-action]')].map(e=>e.dataset.action)")
          if 'wiz-finish' in acts: break
          sel='.wiz [data-action=wiz-choose]' if 'wiz-choose' in acts else '.wiz [data-action=wiz-next]'
          await pg.click(sel); await pg.wait_for_timeout(300)
        await pg.click('[data-action=wiz-finish]'); await pg.wait_for_timeout(400)
        R['q54_no_sale_al_revisar']=await pg.locator('#sheet.open #q54Save').count()==0
        if await pg.locator('#sheet.open #q54Save').count(): await pg.click('#q54Save')
        ym=await pg.evaluate("new Date().toISOString().slice(0,10)")
        await pg.evaluate(f"S.payments.push(...S.debts.map(d=>({{id:'q'+d.id,debt:d.id,date:'{ym}',total:d.min,interest:0,ins:0}})));save();render()"); await pg.wait_for_timeout(200)
        R['all_done_card_gone']=await pg.evaluate("!document.getElementById('stepsCard')")
        await shot('10-hoy-sin-pasos')
        await pg.evaluate("S.lang='en';wizOpen()"); await pg.wait_for_timeout(200); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(200)
        R['en_wizard']=await pg.evaluate("document.getElementById('view').textContent.includes('Step 1 of 4')"); await pg.evaluate("wiz=null;S.lang='es';render()")
        assert R['q54_sale'] and R['q54_cerrada_sin_pagos'] and R['q54_no_sale_al_revisar'], {k: R[k] for k in ('q54_sale', 'q54_cerrada_sin_pagos', 'q54_no_sale_al_revisar')}
      R[f'errors_{W}']=errs; await ctx.close()
    await b.close(); R['layout_problems']=lay; print(json.dumps(R,ensure_ascii=False,indent=0))
asyncio.run(main())
