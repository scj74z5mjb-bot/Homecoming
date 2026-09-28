import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.29 · spec 6e8: volver a donde estabas, «Cambiar» al campo exacto, una sola hoja por deuda y arreglos (usa assert). Reloj fijo en hora de Costa Rica.
import asyncio,json
from playwright.async_api import async_playwright

HOY='2026-09-28T10:00:00-06:00'
ST="(()=>({tab,sheet:sheetOpen(),stack:SH.length,cur:SHCUR&&SHCUR.k,h:NAV.h,body:document.getElementById('sheetBody').innerText.slice(0,80)}))()"

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,tema='light',H=844):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR',timezone_id='America/Costa_Rica',color_scheme=tema)
      pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.clock.set_fixed_time(HOY); await pg.goto(APP); await pg.wait_for_timeout(300)
      await pg.evaluate("loadDemo('base');S.toured=true;S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='today';render()"); await pg.wait_for_timeout(300)
      return ctx,pg,errs
    async def st(pg): return await pg.evaluate(ST)
    async def w(pg,ms=350): await pg.wait_for_timeout(ms)

    # 1) recibo: «Cambiar» lleva al campo exacto y guardar vuelve al recibo
    ctx,pg,errs=await nueva()
    await pg.click('#untilCard'); await w(pg)
    await pg.click('.receipt .rc-row:nth-child(1) .rc-edit'); await w(pg,500)
    R['income_focuses_salary']=await pg.evaluate("document.activeElement&&document.activeElement.id")=='sSal'
    await pg.click('[data-action=settings-save]'); await w(pg)
    s=await st(pg); R['settings_save_returns_to_receipt']=s['sheet'] and s['cur']=='until' and s['stack']==0
    await pg.click('.receipt .rc-row:nth-child(2) .rc-edit'); await w(pg)
    await pg.fill('#eEss','810000'); await pg.click('[data-action=ess-save]'); await w(pg)
    s=await st(pg); R['ess_save_returns_to_receipt']=s['cur']=='until' and '810,000' in await pg.inner_text('#sheetBody')
    await pg.click('.receipt .rc-row:nth-child(3) .rc-edit'); await w(pg)
    await pg.click('[data-action=budget-save]'); await w(pg)
    R['budget_save_returns_to_receipt']=(await st(pg))['cur']=='until'
    fund=await pg.locator('.receipt .rc-edit[data-f=sFund]').count()
    if fund:
      await pg.click('.receipt .rc-edit[data-f=sFund]'); await w(pg,500)
      R['fund_focuses_fund']=await pg.evaluate("document.activeElement&&document.activeElement.id")=='sFund'
      await pg.evaluate("closeSheet()"); await w(pg)
    R['close_child_returns_parent']=(await st(pg))['cur']=='until'
    await pg.go_back(); await w(pg); R['back_closes_receipt']=not (await st(pg))['sheet']
    txt=await pg.evaluate("I18N.es.r_left+' | '+I18N.es.r_honest")
    R['receipt_texts']=txt.startswith('Te quedan hasta') and 'te va a quedar menos de {amount}' in txt
    R['errors_receipt']=errs; await ctx.close()

    # 2) una sola hoja por deuda, desde todas partes, con «Cambiar» que vuelve
    ctx,pg,errs=await nueva()
    await pg.evaluate("tab='debts';render()"); await w(pg)
    acts=await pg.evaluate("[...document.querySelectorAll('#view [data-id]')].filter(e=>S.debts.some(d=>d.id===e.dataset.id)).map(e=>e.dataset.action)")
    R['debt_taps_all_dhist']=len(acts)>0 and all(a in ('dhist','pay') for a in acts)
    await pg.click('#view .row-btn[data-action=dhist] >> nth=0'); await w(pg)
    body=(await pg.inner_text('#sheetBody')).lower()
    R['debt_view_has_data']=all(x.lower() in body for x in ('Tu deuda','Sus datos','Saldo','Tasa al año','Pago mínimo','Día de pago','Historial de pagos'))
    await pg.click('#sheetBody .dv .rc-edit'); await w(pg)
    R['change_opens_form']=await pg.evaluate("!!document.querySelector('#sheetBody #dBal')")
    await pg.fill('#dBal','600000'); await pg.click('[data-action=debt-save]'); await w(pg)
    s=await st(pg); R['form_save_returns_to_debt']=s['cur'] and s['cur'].startswith('hist:') and '600,000' in await pg.inner_text('#sheetBody')
    await pg.evaluate("closeSheet(true)"); await w(pg)
    await pg.click('#totalCard'); await w(pg)
    await pg.click('#sheetBody .row-btn >> nth=0'); await w(pg)
    s=await st(pg); R['total_row_opens_debt_view']=s['cur'].startswith('hist:') and s['stack']==1
    await pg.go_back(); await w(pg)
    R['back_returns_to_total']=(await st(pg))['cur']=='total'
    await pg.evaluate("closeSheet(true)"); await w(pg)
    await pg.click('#planCard .wz-tap >> nth=0'); await w(pg)
    R['plan_row_opens_debt_view']=(await st(pg))['cur'].startswith('hist:')
    await pg.evaluate("document.querySelector('.tabs [data-tab=today]').click()"); await w(pg)
    R['tab_closes_all']=not (await st(pg))['sheet'] and (await st(pg))['stack']==0
    R['errors_debt']=errs; await ctx.close()

    # 3) arreglos visuales y textos
    ctx,pg,errs=await nueva(1000,'dark',850)
    await pg.evaluate("startTour()"); await w(pg,700)
    R['tour_no_giant_art']=await pg.evaluate("!document.querySelector('#tourArt img,#tourArt svg')&&[...document.querySelectorAll('img')].every(i=>{const r=i.getBoundingClientRect();return r.width<=innerWidth})")
    await pg.evaluate("endTour();tab='debts';render();shTotal()"); await w(pg)
    R['ring_say_left']=await pg.evaluate("getComputedStyle(document.querySelector('.ring-say')).textAlign")in('start','left')
    await pg.evaluate("closeSheet(true);tab='progress';render()"); await w(pg,600)
    face=await pg.evaluate("(()=>{const h=document.getElementById('jarHero');h.querySelector('svg').outerHTML=jarSVG(1);const m=h.querySelector('.jar-mouth path');return m?[getComputedStyle(m).stroke,getComputedStyle(m).strokeWidth]:null})()")
    R['jar_mouth_halo']=face is not None and face[1]=='16px'
    es=await pg.evaluate("[I18N.es.wz_rec_aval,I18N.es.wz_rec_snow,I18N.es.wz5_first].join(' | ')")
    R['rec_says_pagar']='Te recomendamos pagar primero la más cara' in es and 'recomendamos pagar primero la más pequeña' in es and '{next}' in es
    R['errors_visual']=errs; await ctx.close()

    # 4) paso 5 de Armá tu plan nombra la deuda que sigue
    ctx,pg,errs=await nueva()
    await pg.evaluate("loadDemo('cards');save();tab='debts';render();wizOpen();wiz.method=S.method;wiz.step=5;render()"); await w(pg,500)
    t5=await pg.inner_text('.wiz')
    nxt=await pg.evaluate("(()=>{const R=simulate(wiz.debts,wiz.budget,wiz.method),f=firstToFall(wiz.debts,R,wiz.method);return rank(wiz.debts,wiz.method).map(i=>wiz.debts[i]).find(o=>o!==f&&!(R.payoff[o.id]<=R.payoff[f.id])).name})()")
    R['step5_names_next']=f'se suma al de {nxt}' in t5
    R['errors_step5']=errs; await ctx.close()
    # 5) tanda 2 (spec 6e8 B): gastos del año, stickers que faltan, ¿Y si…?, ahorro por escalones, monedas, ejemplo nuevo, frases, cohesión
    ctx,pg,errs=await nueva()
    await pg.evaluate("S.yearly=[{id:'y1',name:'Útiles',amount:120000,month:2},{id:'y2',name:'Marchamo',amount:210000,month:12}];save();tab='savings';render()"); await w(pg)
    ym0=await pg.evaluate("yearlyMonthly()"); fc0=await pg.evaluate("freeCash()")
    await pg.click('#yearlyCard .row-btn[data-id=y1]'); await w(pg)
    body=await pg.inner_text('#sheetBody')
    R['yearly_view']=all(x.lower() in body.lower() for x in ('Gasto del año','Sus datos','Monto','¿Cada cuánto?','Apartá al mes','Ya lo pagué')) and 'faltan 5 meses' in body
    await pg.click('#sheetBody .dv .rc-edit'); await w(pg)
    await pg.click('#yRep button[data-v="1"]'); await pg.click('[data-action=yearly-save]'); await w(pg)
    R['yearly_form_returns']=(await st(pg))['cur']=='yv:y1'
    await pg.click('[data-action=yearly-paid]'); await w(pg)
    ym1=await pg.evaluate("yearlyMonthly()"); fc1=await pg.evaluate("freeCash()")
    R['yearly_once_paid_stops_counting']=ym1==ym0-10000 and fc1==fc0+10000 and 'Pagado ✓' in await pg.inner_text('#sheetBody')
    await pg.click('[data-action=yearly-unpaid]'); await w(pg)
    R['yearly_undo']=await pg.evaluate("yearlyMonthly()")==ym0
    await pg.evaluate("closeSheet(true);tab='progress';render()"); await w(pg,500)
    await pg.click('#view .ach-slot:not(.on) >> nth=0'); await w(pg)
    R['empty_sticker_opens']=await pg.evaluate("sheetOpen()&&!!document.querySelector('#sheetBody .slot-big')")
    await pg.evaluate("closeSheet(true);tab='debts';render();shWhatIf('extra')"); await w(pg)
    inp=await pg.evaluate("document.querySelector('#sheetBody input').id")
    await pg.fill('#'+inp,'1000000'); await pg.dispatch_event('#'+inp,'input'); await w(pg,250)
    wi=await pg.inner_text('#sheetBody')
    need=await pg.evaluate("(()=>{const a0=simulate(S.debts,S.budget,S.method,{trace:true}).alloc,a1=simulate(S.debts,S.budget,S.method,{oneTime:1000000,trace:true}).alloc;return money(Math.round(a1[0]-a0[0]))})()")
    R['whatif_spill']=f'Con {need}, Tarjeta BAC queda pagada' in wi and 'van a Préstamo Popular' in wi and 'en dos veces' in wi
    await pg.fill('#'+inp,'100000'); await pg.dispatch_event('#'+inp,'input'); await w(pg,250)
    R['whatif_small_says_interest']='Te ahorrás' in await pg.inner_text('#sheetBody')
    await pg.evaluate("closeSheet(true);S.fund.balance=0;S.essentials=520000;save();tab='savings';render()"); await w(pg)
    R['fund_first_step_week']='Primer paso: una semana' in await pg.inner_text('#fundCard')
    await pg.evaluate("S.fund.balance=130000;save();render()"); await w(pg)
    R['fund_next_step_month']='Siguiente paso: un mes' in await pg.inner_text('#fundCard')
    coin=await pg.evaluate("burstCoin(0)")
    R['burst_coins_are_jar_coins']=await pg.evaluate("JAR.coins[0].p")in coin and '₡' in coin
    sp=await pg.evaluate("(()=>{loadDemo('split');const A=simulate(S.debts,S.budget,'avalanche'),Sn=simulate(S.debts,S.budget,'snowball');return [firstToFall(S.debts,Sn,'snowball').name,firstToFall(S.debts,A,'avalanche').name]})()")
    R['split_first_differs']=sp[0]!=sp[1]
    await pg.evaluate("save();tab='debts';render()"); await w(pg)
    R['plan_says_first_each_path']='La primera en quedar en cero: si pagás primero la más pequeña' in await pg.inner_text('#view')
    tips=await pg.evaluate("[TIP_T.length,Object.keys(I18N.es).filter(k=>/^tip\\d\\d$/.test(k)).length,Object.keys(I18N.en).filter(k=>/^tip\\d\\d$/.test(k)).length,tipOfDay().k]")
    R['tips_56']=tips[0]==56 and tips[1]==56 and tips[2]==56 and tips[3] in 'csv'
    es=await pg.evaluate("Object.keys(I18N.es).filter(k=>/^tip\\d\\d$/.test(k)).map(k=>I18N.es[k]).join(' ')")
    R['tips_no_extra']=' extra' not in es and 'chiquit' not in es.lower()
    R['rate_step_focuses_rate']=await pg.evaluate("(()=>{S.debts[0].aprUnknown=true;save();tab='today';render();const b=document.querySelector('#view [data-action=edit][data-f=dApr]');return !!b})()")
    R['no_view_payments_loop']=await pg.evaluate("!('dh_open' in I18N.es)")
    R['errors_tanda2']=errs; await ctx.close()

    # 6) recorrido nuevo (spec 6e8 C): 4 en Hoy, consejos una vez por pestaña, enlace para volver a verlo, atrás lo cierra
    ctx,pg,errs=await nueva()
    await pg.evaluate("S.toured=false;delete S.tips;save();tab='today';render();startTour()"); await w(pg,700)
    n=await pg.evaluate("tourL.length"); ok=[]
    for i in range(n):
      ok.append(await pg.evaluate("(()=>{const e=tourEl(),c=document.getElementById('tour').getBoundingClientRect(),tb=document.querySelector('.tabs').getBoundingClientRect(),h=document.getElementById('tourHole');return !!e&&!h.hidden&&c.bottom<=tb.top+1})()"))
      await pg.click('#tourNext'); await w(pg,600)
    R['today_tour_4']=n==4 and all(ok)
    R['tips_pending_after_today']=await pg.evaluate("S.toured===true&&!!S.tips&&!S.tips.debts")
    await pg.evaluate("document.querySelector('.tabs [data-tab=savings]').click()"); await w(pg,1400)
    R['savings_tips_auto']=await pg.evaluate("tourI===0&&tourTab==='savings'&&tourL.length===2")
    await pg.go_back(); await w(pg,500)
    R['back_ends_tips']=await pg.evaluate("tourI<0&&S.tips.savings===true")
    await pg.evaluate("tab='savings';render()"); await w(pg,1200)
    R['tips_once']=await pg.evaluate("tourI<0")
    await pg.click('#view .how'); await w(pg,600)
    R['how_link_reopens']=await pg.evaluate("tourI===0&&tourTab==='savings'")
    await pg.click('#tourSkip'); await w(pg)
    R['errors_tour']=errs; await ctx.close()

    # 7) puerta blanca de noche en «¿Y si…?» (el arte viejo da menos de 10 %)
    import base64,io
    from PIL import Image
    linea=[l for l in open(APP[7:],encoding='utf-8').read().split('\n') if l.startswith('const WEBP=')][0]
    im=Image.open(io.BytesIO(base64.b64decode(json.loads(linea[len('const WEBP='):-1])['umbrella']['night'].split(',',1)[1]))).convert('RGBA'); W_,H_=im.size
    caja=im.crop((int(.66*W_),int(.40*H_),int(.74*W_),int(.50*H_)))
    px=[q for q in (caja.getpixel((x,y)) for x in range(caja.width) for y in range(caja.height)) if q[3]>200]
    R['door_white_at_night']=sum(1 for q in px if min(q[:3])>170)/max(1,len(px))>.8

    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=0))
  malos=[k for k,v in R.items() if v is False or (k.startswith('errors') and v)]
  assert not malos, malos
asyncio.run(main())
