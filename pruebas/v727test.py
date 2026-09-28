import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.27 · spec 6e7: pedidos del 28 de setiembre (usa assert). Reloj fijo en hora de Costa Rica.
import asyncio,json
from playwright.async_api import async_playwright

HOY='2026-09-28T10:00:00-06:00'
ST="(()=>({tab,sheet:sheetOpen(),ask:askOpen(),wiz:wiz?wiz.step:null,onb:onb()?onbStep:null,tour:tourI,h:NAV.h,state:history.state&&history.state.h}))()"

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
    async def atras(pg): await pg.go_back(); await pg.wait_for_timeout(250); return await pg.evaluate(ST)

    # 1) atrás con el historial (gesto del iPhone, botón de Safari o de Android)
    ctx,pg,errs=await nueva()
    await pg.click('[data-action=onb-next]'); await pg.wait_for_timeout(200); await pg.click('[data-action=onb-skip]'); await pg.wait_for_timeout(200)
    s=await atras(pg); R['back_onboarding_step']=s['onb']==1
    await estado(pg)
    await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(200); await pg.click('#planCard .wz-tap >> nth=0'); await pg.wait_for_timeout(300)
    s=await atras(pg); R['back_closes_sheet']=s['tab']=='debts' and not s['sheet']
    s=await atras(pg); R['back_tab_to_today']=s['tab']=='today' and s['h']==0
    await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(300); await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    R['x_lowers_history']=(await pg.evaluate(ST))['state']==0
    await pg.click('.tabs [data-tab=progress]'); await pg.wait_for_timeout(300); await pg.click('[data-action=undo-pay]'); await pg.wait_for_timeout(300)
    n=await pg.evaluate("S.payments.length"); s=await atras(pg)
    R['back_cancels_confirm']=not s['ask'] and s['tab']=='progress' and await pg.evaluate("S.payments.length")==n
    await atras(pg)
    await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(250); await pg.click('#planCard [data-action=wiz-open]'); await pg.wait_for_timeout(250)
    for i in range(3): await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(250)
    s=await atras(pg); R['back_wizard_step']=s['wiz']==2
    await atras(pg); await atras(pg); s=await atras(pg); R['back_wizard_exits_unchanged']=s['wiz'] is None and s['tab']=='debts'
    await pg.go_forward(); await pg.wait_for_timeout(300); s=await pg.evaluate(ST); R['forward_ignored']=s['wiz'] is None and s['h']==1
    L0=await pg.evaluate("history.length")
    for i in range(30): await pg.evaluate("shSettings()"); await pg.wait_for_timeout(20); await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(50)
    await pg.wait_for_timeout(300); R['history_does_not_grow']=await pg.evaluate("history.length")<=L0
    await pg.reload(); await pg.wait_for_timeout(500); R['reload_at_base']=(await pg.evaluate(ST))['state']==0
    R['errors_nav']=errs; await ctx.close()

    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=0))
  malos=[k for k,v in R.items() if v is False or (k.startswith('errors') and v)]
  assert not malos, malos
asyncio.run(main())
