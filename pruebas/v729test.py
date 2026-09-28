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
    R['receipt_texts']=txt.startswith('Te quedan hasta') and '«Te quedan» baja' in txt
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
    box=await pg.evaluate("(()=>{const i=document.querySelector('#tourArt img,#tourArt svg');if(!i)return null;const r=i.getBoundingClientRect();return [r.width,r.height]})()")
    R['tour_art_small']=box is not None and box[0]<=80 and box[1]<=60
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
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=0))
  malos=[k for k,v in R.items() if v is False or (k.startswith('errors') and v)]
  assert not malos, malos
asyncio.run(main())
