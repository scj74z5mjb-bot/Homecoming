import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
import asyncio,json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME); R={}; bad=[]
    for W in [390,360,320]:
      ctx=await b.new_context(viewport={'width':W,'height':800},device_scale_factor=2); pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(300)
      await pg.evaluate("S=sample();save();render()")
      sheets={'pay_card':"shPay('d1',55500)",'pay_loan':"shPay('d3',215000)",'debt_card':"shDebt('d1')",'debt_loan':"shDebt('d3')",'debt_new':"shDebt('')",'extra':"shExtra()",
              'fund':"shFund('add')",'yearly':"shYearly('y1')",'settings':"shSettings();shSetField('sal')",   # spec 6l T4d: Ajustes es una pantalla; su hoja es la de cada dato
              'ingreso_campos':"shSettings();shIng(true)",   # v7.66 · spec 6o.2 b: los campos de «Lo que te llega al mes» salen con «Cambiar» (Día de pago y Aguinaldo en fila de dos)
              'whatif':"shWhatIf('extra')",'budget':"shBudget()"}
      for name,js in sheets.items():
        await pg.evaluate("closeSheet(true)"); await pg.evaluate(js); await pg.wait_for_timeout(420)   # spec 6l T4d: «cerrar todo» sale también de la pantalla de Ajustes
        m=await pg.evaluate('''()=>{const sh=document.getElementById('sheet'),r=sh.getBoundingClientRect(),cs=getComputedStyle(sh),padR=parseFloat(cs.paddingRight);
          const out=[];document.querySelectorAll('#sheetBody input,#sheetBody select,#sheetBody button,#sheetBody .result').forEach(e=>{if(!e.offsetParent)return;const q=e.getBoundingClientRect();if(q.right>r.right-padR+1||q.left<r.left-1)out.push((e.id||e.tagName)+' '+Math.round(q.left)+'-'+Math.round(q.right)+' sheet '+Math.round(r.left)+'-'+Math.round(r.right-padR));});
          const mis=[];document.querySelectorAll('#sheetBody .two').forEach(t=>{const ins=[...t.querySelectorAll('input,select')].filter(x=>x.offsetParent).map(x=>Math.round(x.getBoundingClientRect().bottom));if(ins.length>1&&Math.max(...ins)-Math.min(...ins)>1)mis.push(ins.join('/'));});
          return {overflow:out,misaligned:mis,hasIns:!!document.getElementById('pIns')||!!(document.getElementById('dInsWrap')&&document.getElementById('dInsWrap').style.display!=='none'),docW:document.documentElement.scrollWidth};}''')
        if m['overflow'] or m['misaligned'] or m['docW']>W: bad.append((W,name,m))
        if W==390: R[f'{name}_insurance_shown']=m['hasIns']
        if W==360 and name in ('pay_card','pay_loan','debt_card','extra','yearly','settings'): await pg.screenshot(path=f'x-{name}.png')
      if W==390:
        await pg.evaluate("closeSheet();shDebt('d1')"); await pg.wait_for_timeout(300); await pg.click('#dType [data-v=loan]')
        R['toggle_shows_ins']=await pg.evaluate("document.getElementById('dInsWrap').style.display!=='none'")
        await pg.click('#dType [data-v=card]'); await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(300)
        R['card_saved_ins0']=await pg.evaluate("S.debts.find(d=>d.id==='d1').type==='card'&&S.debts.find(d=>d.id==='d1').ins===0")
        before=await pg.evaluate("({b:S.debts.find(d=>d.id==='d1').balance,paid:monthPayments().find(x=>x.d.id==='d1').paid?1:0,n:S.payments.length})")
        await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(200)
        R['extra_button_on_focus']=await pg.evaluate("!!document.querySelector('#extraCard [data-action=extra]')")
        await pg.evaluate("document.querySelector('#extraCard [data-action=extra]').click()"); await pg.wait_for_timeout(400)
        await pg.fill('#xAmt','100000'); await pg.select_option('#xDebt','d1'); await pg.wait_for_timeout(100)
        R['extra_preview']=await pg.evaluate("document.getElementById('xPrev').textContent")
        await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «¿De dónde salió esta plata?» → «De otro lado», el pago extra de siempre (K175, 29 nov)
        await pg.click('[data-action=extra-confirm]'); await pg.wait_for_timeout(700)
        after=await pg.evaluate("({b:S.debts.find(d=>d.id==='d1').balance,paid:monthPayments().find(x=>x.d.id==='d1').paid?1:0,n:S.payments.length,last:S.payments[S.payments.length-1]})")
        R['extra_lowers_balance']=after['b']==before['b']-100000; R['extra_not_monthly']=after['paid']==before['paid']; R['extra_flag']=after['last'].get('extra')==True
        # K233 · spec 6l S «Pago a medias» (P6 a, v7.59; lo explica el docstring de monthPayments): un pago menor que la parte del plan de la deuda la deja pendiente. Antes el estado «todo pagado» pagaba d.min a cada deuda;
        # la tarjeta d1 recibe más que su mínimo (plan 140,000 contra min 55,500) y quedaba pendiente, con «Ya pagué» en Hoy. Ahora cada deuda paga su parte (plan): el estado es el que la clave dice.
        # #extraCard no salió: sigue en la página, escondido con lg-oculto (6v8.1 filas 23 y 26: «siguen en la página escondidos para que la fila los toque»), así que la mitad extraCard de la clave se mide igual.
        await pg.evaluate("S.payments=S.payments.filter(p=>p.date.slice(0,7)!==new Date().toISOString().slice(0,7));const pl=monthPayments();S.payments.push(...S.debts.map(d=>({id:'m'+d.id,debt:d.id,date:new Date().toISOString().slice(0,10),total:(pl.find(x=>x.d.id===d.id)||{plan:d.min}).plan,interest:0,ins:0})));save();tab='today';render()"); await pg.wait_for_timeout(300)
        R['done_state_extra']=await pg.evaluate("!!document.querySelector('#extraCard [data-action=extra]')&&!document.querySelector('.focus-card [data-action=pay]')")
        await pg.screenshot(path='x-today-done.png')
        await pg.evaluate("S=sample();S.debts=[{id:'u',name:'Todas mis deudas',type:'loan',balance:10000000,apr:20,min:50000,due:15,ins:0}];S.budget=50000;S.payments=[];save();tab='today';render()"); await pg.wait_for_timeout(200)
        # v7.114 · spec 6bn.8 b (Wilmer «q», 11 nov 14:30:34Z; reemplaza a 6bn.8): del 1 nov al 20 dic, sin el aguinaldo de este año, el aviso «no cubre los intereses» (urgente) va primero
        # en la lista y el paso «Tu aguinaldo» después; Hoy pinta los dos, el urgente arriba (01) y el del aguinaldo debajo (02). Fuera de esas fechas, un solo paso, sin aguinaldo.
        # Se comprueba eso (next_step_agui), y después, con el aguinaldo de este año anotado, lo mismo de siempre en cualquier fecha (next_step_honest).
        R['next_step_agui']=await pg.evaluate("((n,L,P,N)=>(n.getMonth()===10||(n.getMonth()===11&&n.getDate()<=20))?L[0]==='under'&&L[1]==='agui'&&P.join()==='under,agui'&&N.join()==='01,02':L[0]==='under'&&!L.includes('agui')&&P.join()==='under')(today(),stepsList().map(s=>s.k),[...document.querySelectorAll('#stepsCard .step-row')].map(r=>r.dataset.step),[...document.querySelectorAll('#stepsCard .step-row .n')].map(e=>e.textContent.trim()))")
        await pg.evaluate("S.aguinaldo=S.salary;S.aguiYear=today().getFullYear();save();render()"); await pg.wait_for_timeout(200)
        R['next_step_honest']=await pg.evaluate("document.getElementById('view').textContent.includes('no cubre los intereses')&&!document.getElementById('view').textContent.includes('Agregá una deuda para armar')")
        await pg.evaluate("S=sample();S.debts.forEach(d=>delete d.type);save()"); R['legacy_types']=await pg.evaluate("S.debts.map(debtType).join(',')")
      R[f'errors_{W}']=errs; await ctx.close()
    await b.close(); R['layout_problems']=bad; print(json.dumps(R,ensure_ascii=False,indent=0))
asyncio.run(main())
