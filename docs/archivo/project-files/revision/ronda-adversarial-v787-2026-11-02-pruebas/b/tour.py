# Área 3: el recorrido de «Ya pagué» (atajo en Deudas, 6s) y el paso «Ya pagué» de Hoy
import asyncio,json
from playwright.async_api import async_playwright
from h import *
DATA="JSON.stringify({d:S.debts,p:S.payments,f:S.fund,b:S.budget,y:S.yearly,e:S.essentials,s:S.salary,pro:S.pro||null})"
ROW="""(()=>{const r=document.querySelector('#view #dList .sw-row');const b=r&&r.querySelector('.row-btn');return {tour:tourI,tab:tab,len:tourL.length,swt:tourI>=0&&!!(tourL[tourI]||{}).swt,dList:dList,dots:document.querySelectorAll('.sw-tdot').length,rowTf:b?getComputedStyle(b).transform:null,rowAnims:r?r.getAnimations({subtree:true}).length:0,ariaHidden:r?r.getAttribute('aria-hidden'):null,sheet:typeof sheetOpen==='function'?sheetOpen():null,carousel:!!document.querySelector('#view .debt-carousel,#view [data-car]'),tourStep:S.tourStep||null}})()"""
async def js_theme(pg):
  await pg.evaluate("document.querySelector('header [data-action=theme]').click()"); await pg.wait_for_timeout(400)
async def setup(b,Wd=390,H=844,tema='light',demo='cards'):
  ctx,pg,errs=await nueva(b,Wd,H,tema); await al_hoy(pg)
  await pg.evaluate(f"loadDemo('{demo}');save();render()"); await pg.wait_for_timeout(400)
  return ctx,pg,errs
async def to_swt(pg):
  await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(1500)
  if await pg.evaluate("tourI<0"): await pg.evaluate("startTour('debts')"); await pg.wait_for_timeout(1500)
  for k in range(5):
    if await pg.evaluate("tourI>=0&&!!(tourL[tourI]||{}).swt"): return True
    if await pg.evaluate("tourI<0"): return False
    await pg.click('#tourNext'); await pg.wait_for_timeout(1400)
  return await pg.evaluate("tourI>=0&&!!(tourL[tourI]||{}).swt")
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    for Wd,H,tema in ((390,844,'light'),(320,568,'dark')):
      tag=f'{Wd}_{tema}'
      # A · tema a mitad de la demo
      ctx,pg,errs=await setup(b,Wd,H,tema); d0=await pg.evaluate(DATA)
      ok=await to_swt(pg); await pg.wait_for_timeout(1300); mid=await pg.evaluate(ROW)
      await js_theme(pg); afterT=await pg.evaluate(ROW); await pg.wait_for_timeout(4500); later=await pg.evaluate(ROW)
      await pg.click('#tourNext'); await pg.wait_for_timeout(900); end=await pg.evaluate(ROW)
      R[tag+'_A_tema']={'reached':ok,'mid':mid,'after_theme':afterT,'later':later,'after_listo':end,'data_same':d0==await pg.evaluate(DATA),'errs':errs[:4]}
      await ctx.close()
      # B · recargar a mitad de la demo
      ctx,pg,errs=await setup(b,Wd,H,tema); d0=await pg.evaluate(DATA)
      ok=await to_swt(pg); await pg.wait_for_timeout(1300); mid=await pg.evaluate(ROW)
      await pg.reload(); await pg.wait_for_timeout(2500); after=await pg.evaluate(ROW)
      lsd=await pg.evaluate(DATA)
      # volver a Deudas
      await pg.click('.tabs [data-tab=debts]') if await pg.evaluate("tourI<0") else None
      await pg.wait_for_timeout(2500); again=await pg.evaluate(ROW)
      R[tag+'_B_recarga']={'reached':ok,'mid':mid,'after_reload':after,'again_in_debts':again,'data_same':d0==lsd,'errs':errs[:4]}
      await ctx.close()
      # C · Saltar a mitad de la demo
      ctx,pg,errs=await setup(b,Wd,H,tema); d0=await pg.evaluate(DATA)
      ok=await to_swt(pg); await pg.wait_for_timeout(1300)
      await pg.click('#tourSkip'); await pg.wait_for_timeout(700); s=await pg.evaluate(ROW)
      await pg.wait_for_timeout(3000); s2=await pg.evaluate(ROW)
      R[tag+'_C_saltar']={'reached':ok,'after_skip':s,'later':s2,'data_same':d0==await pg.evaluate(DATA),'errs':errs[:4]}
      # D · dos veces más (¿Cómo funciona esta pantalla?)
      res=[]
      for k in range(2):
        ok2=await to_swt(pg); await pg.wait_for_timeout(4200); x=await pg.evaluate(ROW)
        await pg.click('#tourNext'); await pg.wait_for_timeout(900); y=await pg.evaluate(ROW)
        res.append({'reached':ok2,'end_demo':x,'after_listo':y})
      R[tag+'_D_dos_veces']={'runs':res,'data_same':d0==await pg.evaluate(DATA),'ls_same':d0==await pg.evaluate("(()=>{const o=JSON.parse(localStorage.getItem(KEY));return JSON.stringify({d:o.debts,p:o.payments,f:o.fund,b:o.budget,y:o.yearly,e:o.essentials,s:o.salary,pro:o.pro||null})})()"),'errs':errs[:4]}
      await ctx.close()
    # E · sin deudas / una deuda / todo pagado
    for case,js in (('sin_deudas',"S.debts=[];S.payments=[];S.budget=0;save();render()"),('una_deuda',"S.debts=S.debts.slice(0,1);save();render()")):
      ctx,pg,errs=await setup(b)
      await pg.evaluate(js); await pg.wait_for_timeout(300); d0=await pg.evaluate(DATA)
      await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(1500)
      st=await pg.evaluate("({tour:tourI,len:tourL.length,keys:tourL.map(x=>x.t)})")
      for k in range(4):
        if await pg.evaluate("tourI>=0"): await pg.click('#tourNext'); await pg.wait_for_timeout(1300)
      R['E_'+case]={'tips':st,'end':await pg.evaluate(ROW),'data_same':d0==await pg.evaluate(DATA),'errs':errs[:4]}
      await ctx.close()
    # F · Hoy: el paso «Ya pagué»; recargar en medio; tocar el «Ya pagué» de verdad y cerrar sin guardar
    ctx,pg,errs=await setup(b); d0=await pg.evaluate(DATA)
    await pg.evaluate("startTour('today')"); await pg.wait_for_timeout(1500)
    await pg.click('#tourNext'); await pg.wait_for_timeout(1500)
    s1=await pg.evaluate("({tour:tourI,t:(tourL[tourI]||{}).t,taps:document.querySelectorAll('.tour-tap').length})")
    await js_theme(pg); s1t=await pg.evaluate("({tour:tourI,t:(tourL[tourI]||{}).t,taps:document.querySelectorAll('.tour-tap').length})")
    await pg.reload(); await pg.wait_for_timeout(2500)
    s2=await pg.evaluate("({tour:tourI,t:(tourL[tourI]||{}).t,taps:document.querySelectorAll('.tour-tap').length,step:S.tourStep||null})")
    # tocar el botón de verdad, si se puede
    clicked=False
    try:
      await pg.click('#view .focus-card [data-action=pay]',timeout=2000); clicked=True
    except Exception as e: clicked='bloqueado'
    await pg.wait_for_timeout(800); sh=await pg.evaluate("typeof sheetOpen==='function'?sheetOpen():null")
    await pg.evaluate("closeSheet&&closeSheet()"); await pg.wait_for_timeout(1500)
    s3=await pg.evaluate("({tour:tourI,t:(tourL[tourI]||{}).t,taps:document.querySelectorAll('.tour-tap').length})")
    R['F_hoy_ya_pague']={'step2':s1,'after_theme':s1t,'after_reload':s2,'clicked_real_pay':clicked,'sheet_opened':sh,'after_close':s3,'data_same':d0==await pg.evaluate(DATA),'errs':errs[:4]}
    await ctx.close()
    await b.close()
  print(json.dumps(R,indent=1,ensure_ascii=False))
if __name__=="__main__": asyncio.run(main())
