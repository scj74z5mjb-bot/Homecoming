import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.25 · spec 6e5: la matemática cuadra en todas las pantallas y los pedidos del 27 de setiembre (usa assert).
# Reloj fijo en hora de Costa Rica para que «este mes» no dependa del día en que se corre.
import asyncio,json
from playwright.async_api import async_playwright

HOY='2026-09-27T20:30:00-06:00'   # 8:30 p. m. en Costa Rica = 02:30 del 28 en UTC
MONEY="s=>+String(s).replace(/[^\\d]/g,'')"
LIMPIO="""()=>{const x=document.body.innerText;return !/Infinity|NaN|undefined|\\{[a-z_]+\\}/.test(x)}"""

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,tema='light',cuando=HOY):
      ctx=await b.new_context(viewport={'width':W,'height':844},device_scale_factor=2,locale='es-CR',timezone_id='America/Costa_Rica',color_scheme=tema)
      pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.clock.set_fixed_time(cuando); await pg.goto(APP); await pg.wait_for_timeout(300)
      return ctx,pg,errs
    async def estado(pg,js='',tb='today'):
      await pg.evaluate(f"S=sample();S.onboarded=true;S.toured=true;{js};S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='{tb}';render()"); await pg.wait_for_timeout(250)

    # 1) fechas locales y montos con punto de miles
    ctx,pg,errs=await nueva()
    await estado(pg)
    R['date_local']=await pg.evaluate("localISO()")=='2026-09-27'
    await pg.click('#payList [data-action=pay] >> nth=0'); await pg.wait_for_timeout(350)
    R['pay_date_local']=await pg.evaluate("$('pDate').value")=='2026-09-27'
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    casos={'60.000':60000,'1.450.000':1450000,'36.48':36.48,'36,48':36.48,'₡ 60,000':60000,'1,450,000':1450000,'12.5':12.5,'':0,'abc':0}
    got=await pg.evaluate("(C)=>{document.body.insertAdjacentHTML('beforeend','<input id=tNum hidden>');const o={};for(const k of Object.keys(C)){$('tNum').value=k;o[k]=num('tNum');}$('tNum').remove();return o}",casos)
    R['num_parse']=[k for k,v in casos.items() if abs(got[k]-v)>1e-9]==[]
    R['errors_1']=errs; await ctx.close()

    # 2) invariante 1: los pagos del mes suman el pago mensual y son la misma lista en Hoy y en Tu plan
    escenarios={
      'base':'',
      'inicio_de_mes':'S.payments=S.payments.filter(p=>!p.date.startsWith("2026-09"))',
      'deuda_en_cero':'S.debts[0].balance=0;S.payments=S.payments.filter(p=>p.id!=="p6")',
      'casi_cero':'S.debts[0].balance=.004;S.payments=S.payments.filter(p=>p.id!=="p6")',
      'prestamo_poliza_en_cero':'S.debts[2].balance=0;S.payments=S.payments.filter(p=>!p.date.startsWith("2026-09"))',
      'bac_termina':'S.debts[0].balance=90000;S.payments=S.payments.filter(p=>!p.date.startsWith("2026-09"))',
      'avalancha':'S.method="avalanche";S.payments=S.payments.filter(p=>!p.date.startsWith("2026-09"))',
    }
    inv={}
    ctx,pg,errs=await nueva()
    for k,js in escenarios.items():
      await estado(pg,js)
      hoy=await pg.evaluate(f"(()=>{{const m={MONEY};return [...document.querySelectorAll('#payList .row-btn')].map(r=>[r.querySelector('.name').firstChild.textContent,m(r.querySelector('.amt').textContent)])}})()")
      mp=await pg.evaluate("monthPayments().map(x=>[x.d.name,Math.round(x.paid?x.paidTotal:x.amount),x.d.balance>.005])")
      budget=await pg.evaluate("S.budget")
      await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(150)
      plan=await pg.evaluate(f"(()=>{{const m={MONEY};return [...document.querySelectorAll('#planCard .wz-row')].map(r=>[r.querySelector('span').firstChild.textContent,m(r.querySelector('strong').textContent)])}})()")
      vivas=await pg.evaluate("S.debts.filter(d=>d.balance>.005).length")
      limpio=await pg.evaluate(LIMPIO)
      suma=sum(a for _,a in hoy)
      ok_sum=suma==budget
      ok_same=[list(x) for x in hoy]==[[n,a] for n,a,_ in mp] and (plan==hoy or vivas<2)
      ok_cero=all(v or a>0 for _,a,v in mp) and not any(n=='Tarjeta BAC' for n,_ in hoy) if k in('deuda_en_cero','casi_cero') else True
      ok_poliza=not any(n=='Carro' for n,_ in hoy) if k=='prestamo_poliza_en_cero' else True
      inv[k]={'sum':suma,'budget':budget,'ok':ok_sum and ok_same and ok_cero and ok_poliza and limpio}
    R['inv1']=inv; R['inv1_ok']=all(v['ok'] for v in inv.values())
    # el texto de la suma dice la verdad: «terminás de pagar todo» solo si todo queda en cero este mes
    await estado(pg,'S.debts[2].balance=0',tb='debts')
    txt=await pg.evaluate("document.getElementById('planCard').textContent")
    R['split_last_only_if_true']=('terminás de pagar todo' not in txt) and 'Tus deudas ya tienen su pago de este mes; los otros ₡215,000' in txt
    R['libera_plan_amount']='libera ₡355,000 al mes' in txt   # 520,000 − 165,000 del Popular: lo del plan, no los 140,000 que se pagaron
    await estado(pg,'S.payments.find(p=>p.id==="p6").total=400000',tb='debts')
    txt=await pg.evaluate("document.getElementById('planCard').textContent")
    R['split_over_says_why']='Suman ₡780,000: más que tu pago del mes (₡520,000)' in txt
    await estado(pg,'',tb='debts')
    txt=await pg.evaluate("document.getElementById('planCard').textContent")
    R['split_sum_base']='Suman ₡520,000, tu pago del mes' in txt and 'libera ₡140,000 al mes' in txt
    await estado(pg,'S.debts=[{...S.debts[0],balance:200000},{...S.debts[1],balance:150000}];S.payments=S.payments.filter(p=>!p.date.startsWith("2026-09"))',tb='debts')
    txt=await pg.evaluate("document.getElementById('planCard').textContent")
    R['split_last_when_true']='terminás de pagar todo' in txt
    R['errors_2']=errs; await ctx.close()

    # 3) pago menor que los mínimos: no hay plan; Hoy lista los mínimos; «¿Y si…?» lo dice
    ctx,pg,errs=await nueva()
    await estado(pg,'S.budget=400000;S.payments=S.payments.filter(p=>!p.date.startsWith("2026-09"))',tb='debts')
    R['short_no_plan']=await pg.evaluate("plan().short===true&&!document.querySelector('#planCard .wz-rows')&&document.getElementById('planCard').textContent.includes('Faltan ₡35,500')")
    await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(150)
    R['short_today_mins']=await pg.evaluate(f"(()=>{{const m={MONEY};const a=[...document.querySelectorAll('#payList .amt')].map(e=>m(e.textContent));return a.join()===S.debts.map(d=>d.min).join()}})()")
    await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(150)
    wi={}
    for k in ('extra','raise','surprise'):
      await pg.evaluate(f"shWhatIf('{k}')"); await pg.wait_for_timeout(300)
      wi[k]=await pg.evaluate("$('wRes').textContent")
    R['short_whatif']=all('Primero hay que cubrir los mínimos' in v for v in wi.values())
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    # pago que no cubre intereses ni pólizas: no hay plan posible
    await estado(pg,'S.debts=[{id:"x",name:"Grande",type:"loan",balance:10000000,apr:20,min:150000,due:10,ins:20000}];S.payments=[];S.budget=170000',tb='debts')
    R['under_warns']=await pg.evaluate("document.getElementById('planCard').textContent.includes('así la deuda crece')")
    salida={}
    for k,v in (('extra','300000'),('raise','10'),('surprise','5000000'),('job','')):
      await pg.evaluate(f"shWhatIf('{k}')"); await pg.wait_for_timeout(300)
      if v: await pg.fill('#wAmt',v); await pg.wait_for_timeout(100)
      salida[k]=await pg.evaluate("$('wRes').textContent")
    R['whatif_no_plan']=all('el plan no termina' in salida[k] for k in ('extra','raise','surprise'))
    R['whatif_clean']=await pg.evaluate(LIMPIO) and all(not any(z in v for z in ('Infinity','NaN','undefined')) for v in salida.values())
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    # sin gastos básicos: se piden, no «NaN»
    await estado(pg,'S.essentials=0',tb='debts')
    s0={}
    for k,v in (('surprise','100000'),('job','')):
      await pg.evaluate(f"shWhatIf('{k}')"); await pg.wait_for_timeout(300)
      if v: await pg.fill('#wAmt',v); await pg.wait_for_timeout(100)
      s0[k]=await pg.evaluate("$('wRes').textContent")
    R['whatif_needs_ess']=all('gastos básicos' in v for v in s0.values())
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    R['errors_3']=errs; await ctx.close()

    # 4) pago mayor que el saldo y deshacer; horas que cuadran en Hoy, Progreso, historial y tarrito
    ctx,pg,errs=await nueva()
    await estado(pg)
    await pg.evaluate("shPay('d1',700000)"); await pg.wait_for_timeout(350)
    await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(900)
    last=await pg.evaluate("(()=>{const p=S.payments[S.payments.length-1];return {bal:S.debts[0].balance,pr:principalOf(p),int:p.interest}})()")
    R['overpay_capped']=last=={'bal':0,'pr':620000,'int':80000}
    h=await pg.evaluate("hoursFloor()")
    rows=await pg.evaluate("Object.values(payHours()).reduce((a,x)=>a+x,0)")
    await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(2300)
    hoy_h=await pg.evaluate(f"({MONEY})(document.querySelector('#hoursCard .runway strong').textContent)")
    await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(2300)
    prog=await pg.evaluate(f"(()=>{{const m={MONEY};return {{jar:m(document.querySelector('#jarHero .big').textContent),rows:[...document.querySelectorAll('[data-action=dhist][data-p] .amt small')].reduce((a,e)=>a+m(e.textContent),0)}}}})()")
    R['hours']={'floor':h,'payHours':rows,'hoy':hoy_h,**prog}
    R['hours_match']=h==rows==hoy_h==prog['jar']==prog['rows']
    await pg.click('[data-action=undo-pay]'); await pg.wait_for_timeout(300); await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
    R['undo_exact']=await pg.evaluate("S.debts[0].balance===620000&&S.payments.length===5")
    # con céntimos: 6,874,207.80 − 1,753,398.23 y deshacer vuelve exacto (sumar sin redondear daba 6874207.800000001)
    await estado(pg,'S.debts[0].balance=6874207.8')
    await pg.evaluate("shPay('d1',0)"); await pg.wait_for_timeout(350); await pg.fill('#pTotal','1753398.23'); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)
    await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(200)
    await pg.click('[data-action=undo-pay]'); await pg.wait_for_timeout(300); await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
    R['undo_exact_cents']=await pg.evaluate("S.debts[0].balance")==6874207.8
    R['errors_4']=errs; await ctx.close()

    # 5) historial de una deuda: totales = suma de filas; el pago tocado queda marcado
    ctx,pg,errs=await nueva()
    await estado(pg,tb='progress')
    await pg.click('[data-action=dhist][data-p=p3]'); await pg.wait_for_timeout(700)
    dh=await pg.evaluate(f"""(()=>{{const m={MONEY},sh=document.getElementById('sheet');const tot=[...sh.querySelectorAll('.result .runway strong')].map(e=>m(e.textContent));
      const rows=[...sh.querySelectorAll('#dhList .row-btn')];return {{name:sh.querySelector('h3').textContent,tot,n:rows.length,amt:rows.reduce((a,r)=>a+m(r.querySelector('.amt').firstChild.textContent),0),
      hrs:rows.reduce((a,r)=>a+m(r.querySelector('.amt small').textContent),0),on:sh.querySelectorAll('.dh-on').length,onIsP3:!!rows.find(r=>r.classList.contains('dh-on')&&r.textContent.includes('agosto'))}}}})()""")
    R['hist']=dh
    R['hist_ok']=dh['name']=='Tarjeta BAC' and dh['n']==2 and dh['tot'][0]==dh['amt']==280000 and dh['tot'][1]+dh['tot'][2]==dh['tot'][0] and dh['tot'][3]==dh['hrs'] and dh['tot'][4]==2 and dh['on']==1 and dh['onIsP3']
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(200)
    await pg.click('#payList button.name >> nth=0'); await pg.wait_for_timeout(500)
    R['hist_from_today']=await pg.evaluate("document.getElementById('sheet').classList.contains('open')&&!!document.getElementById('dhList')")
    R['errors_5']=errs; await ctx.close()

    # 6) ahorro: marcas, entradas y salidas, no usar más de lo que hay, deshacer
    ctx,pg,errs=await nueva()
    await estado(pg,tb='savings')
    R['fund_marks']=await pg.evaluate("[...document.querySelectorAll('.fundmarks span')].map(e=>e.textContent+(e.classList.contains('on')?'✓':''))")==['1 mes✓','2 meses✓','3 meses']
    R['months_down']=await pg.evaluate("monthsText(2.25)")=='2.2 meses'
    await pg.click('[data-action=fund][data-k=use]'); await pg.wait_for_timeout(350)
    await pg.fill('#fAmt','2.000.000'); await pg.click('[data-action=fund-save]'); await pg.wait_for_timeout(300)
    R['fund_use_over_blocked']=await pg.evaluate("S.fund.balance===1800000&&$('fErr').textContent.includes('No podés usar más')")
    await pg.fill('#fAmt','50.000'); await pg.click('[data-action=fund-save]'); await pg.wait_for_timeout(400)
    R['fund_logged']=await pg.evaluate("(()=>{const x=S.fund.log[S.fund.log.length-1];return S.fund.balance===1750000&&x.amount===-50000&&x.date==='2026-09-27'})()")
    await pg.click('[data-action=fund-log]'); await pg.wait_for_timeout(450)
    fl=await pg.evaluate(f"""(()=>{{const m={MONEY},sh=document.getElementById('sheet'),rows=[...sh.querySelectorAll('.row-btn')];
      const signed=rows.map(r=>{{const t=r.querySelector('.amt').textContent;return (t.includes('−')?-1:1)*m(t)}});return {{n:rows.length,sum:signed.reduce((a,x)=>a+x,0),now:m(sh.querySelector('.runway strong').textContent)}}}})()""")
    R['fund_log_sheet']=fl
    R['fund_log_adds_up']=fl['n']==6 and fl['sum']==fl['now']==1750000
    await pg.click('[data-action=fund-undo]'); await pg.wait_for_timeout(300); await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
    R['fund_undo']=await pg.evaluate("S.fund.balance===1800000&&S.fund.log.length===4")
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    await estado(pg,'S.essentials=0',tb='savings')
    R['fund_ess0']=await pg.evaluate("!document.querySelector('.fundbar')&&!!document.querySelector('#view [data-action=ess]')")
    R['yearly_sum']=await pg.evaluate("yearlyMonthly()===S.yearly.reduce((a,y)=>a+Math.round(y.amount/12),0)")
    R['errors_6']=errs; await ctx.close()
    # la fecha de la meta no se salta un mes a fin de mes (31 de agosto + 1 mes = setiembre, no octubre)
    ctx,pg,errs=await nueva(cuando='2026-08-31T10:00:00-06:00')
    await estado(pg,'S.fund.balance=2340000;S.fund.monthly=60000',tb='savings')
    R['eta_month']=await pg.evaluate("document.getElementById('view').textContent.includes('septiembre 2026')")
    R['errors_eta']=errs; await ctx.close()

    # 7) cambiar el orden no sube la página
    ctx,pg,errs=await nueva()
    await estado(pg,tb='debts')
    await pg.evaluate("document.querySelector('#planCard .chips').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(200)
    y0=await pg.evaluate("scrollY")
    await pg.click('#planCard [data-m=avalanche]'); await pg.wait_for_timeout(400)
    y1=await pg.evaluate("scrollY")
    R['scroll_kept']={'antes':y0,'despues':y1}; R['scroll_kept_ok']=y0>100 and abs(y1-y0)<=2 and await pg.evaluate("S.method")=='avalanche'
    R['errors_7']=errs; await ctx.close()

    # 8) álbum: cajitas «homecoming No. NN»; sticker de cerca; el de 960 se pide solo al tocar
    ctx,pg,errs=await nueva()
    reqs=[]; pg.on('request',lambda r:reqs.append(r.url.rsplit('/',2)[-2:]) if '/stk/' in r.url else None)
    await estado(pg,tb='progress')
    sl=await pg.evaluate("achievements().map(a=>{const r=[...document.querySelectorAll('.ach-row')][a.i];const s=r.querySelector('.ach-slot');return [a.ok,s.textContent,s.tagName]})")
    R['album_empty_numbered']=all(t==f'homecomingNo. {i+1:02d}' and tag=='DIV' for i,(ok,t,tag) in enumerate(sl) if not ok)
    R['album_earned_buttons']=all(tag=='BUTTON' for ok,_,tag in sl if ok)
    R['album_secret_numbered']=await pg.evaluate("[...document.querySelectorAll('.ach-row')].slice(-3).map(r=>r.querySelector('.ach-slot').textContent)")==['homecomingNo. 24','homecomingNo. 25','homecomingNo. 26']
    R['no_big_before_tap']=reqs==[]
    await pg.click('button.ach-slot.on >> nth=0'); await pg.wait_for_timeout(800)
    z=await pg.evaluate("(()=>{const sh=document.getElementById('sheet'),i=$('stkBig');return {meta:sh.querySelector('.stk-meta').textContent,name:sh.querySelector('h3').textContent,w:i?i.naturalWidth:0}})()")
    R['zoom']=z; R['zoom_ok']=z=={'meta':'Para arrancar · No. 01','name':'Tu plan armado','w':960} and reqs==[['stk','stk-01.webp']]
    await pg.click('#sheet [data-action=close]'); await pg.wait_for_timeout(350)
    i=await pg.evaluate("[...document.querySelectorAll('button.ach-slot.on')].findIndex(b=>!WEBP['stk_'+b.dataset.id])")
    await pg.evaluate(f"document.querySelectorAll('button.ach-slot.on')[{i}].scrollIntoView({{block:'center'}})")
    await pg.click(f'button.ach-slot.on >> nth={i}'); await pg.wait_for_timeout(500)
    R['zoom_code_ids_unique']=await pg.evaluate("(()=>{const ids=[...document.querySelectorAll('[id]')].map(e=>e.id);return !!document.querySelector('.stk-zoom.code svg')&&ids.length===new Set(ids).size})()")
    await pg.evaluate("closeSheet();S.lang='en';render()"); await pg.wait_for_timeout(350)
    await pg.click('button.ach-slot.on >> nth=0'); await pg.wait_for_timeout(400)
    R['zoom_en']=await pg.evaluate("document.querySelector('#sheet .stk-meta').textContent==='Getting started · No. 01'&&document.querySelector('#sheet [data-action=close]').textContent==='Close'")
    R['errors_8']=errs; await ctx.close()

    # 9) tarrito: los lentes quedan en tinta de noche (con borde crema) y de día no cambian
    for tema,want in (('dark',['rgb(37, 43, 58)','rgb(246, 241, 231)']),('light',['rgb(37, 43, 58)','none'])):
      ctx,pg,errs=await nueva(tema=tema)
      await estado(pg,tb='progress')
      L=await pg.evaluate("[...document.querySelectorAll('#jarHero .jar-lens')].map(e=>{const c=getComputedStyle(e);return [c.fill,c.stroke]})")
      R[f'jar_lens_{tema}']=len(L)==2 and all(x==want for x in L)
      R[f'errors_jar_{tema}']=errs; await ctx.close()

    # 10) lo ganado se queda; salario en 0 no se acepta; plan sin deudas; números grandes a 320 px
    ctx,pg,errs=await nueva(W=320)
    await estado(pg)
    await pg.evaluate("S.salary=5000000;save();tab='progress';render()"); await pg.wait_for_timeout(200)
    R['earned_kept']=await pg.evaluate("!ACH.find(a=>a.id==='h40').done()&&achievements().find(a=>a.id==='h40').ok")
    await pg.evaluate("S.salary=1450000;save();render()")
    await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(350)
    await pg.fill('#sSal','0'); await pg.click('[data-action=settings-save]'); await pg.wait_for_timeout(350)
    R['salary0_kept']=await pg.evaluate("S.salary")==1450000
    for tb in ('today','debts','savings','progress'):
      await pg.evaluate(f"S.debts[2].balance=16220000;tab='{tb}';render()"); await pg.wait_for_timeout(2200)
      R[f'big_one_line_{tb}']=await pg.evaluate("[...document.querySelectorAll('#view .big')].every(e=>{const g=document.createRange();g.selectNodeContents(e);const tops=new Set([...g.getClientRects()].map(r=>Math.round(r.top)));return tops.size<=1})&&document.documentElement.scrollWidth<=320")
    await estado(pg,'S.debts=[];S.payments=[]')
    R['no_debts_plan_step']=await pg.evaluate("needsPlan()&&!!document.querySelector('#stepsCard [data-action=wiz-open]')")
    R['errors_10']=errs; await ctx.close()
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=0))
  malos=[k for k,v in R.items() if v is False or (k.startswith('errors') and v)]
  assert not malos, malos
asyncio.run(main())
