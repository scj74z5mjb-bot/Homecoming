# Área 3b: flujo real — recorrido de Hoy completo, consejos de Deudas que salen solos, recargar a mitad del paso del atajo y volver a Deudas
import asyncio,json
from playwright.async_api import async_playwright
from h import *
from tour import DATA,ROW
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    for where in ('paso3_demo','paso1','paso2'):
      ctx,pg,errs=await nueva(b)
      await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbData.hw=48;onbStep=6;render()"); await pg.wait_for_timeout(300)
      await pg.click('[data-action=onb-finish]'); await pg.wait_for_timeout(1500)
      for k in range(6):
        if await pg.evaluate("tourI<0"): break
        await pg.click('#tourNext'); await pg.wait_for_timeout(1300)
      st=await pg.evaluate("({toured:S.toured,tips:S.tips})")
      await pg.evaluate("(()=>{const D=demoData('cards');S.debts=D.debts;S.payments=D.payments;S.budget=D.budget;S.fund=D.fund;save();render();})()"); await pg.wait_for_timeout(400)
      d0=await pg.evaluate(DATA)
      await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(2500)
      auto=await pg.evaluate("({tour:tourI,len:tourL.length})")
      target={'paso1':0,'paso2':1,'paso3_demo':2}[where]
      for k in range(4):
        if await pg.evaluate(f"tourI>={target}") or await pg.evaluate("tourI<0"): break
        await pg.click('#tourNext'); await pg.wait_for_timeout(1400)
      await pg.wait_for_timeout(1200); mid=await pg.evaluate(ROW)
      await pg.reload(); await pg.wait_for_timeout(2000); a=await pg.evaluate(ROW)
      await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(3500); again=await pg.evaluate(ROW)
      R[where]={'after_hoy_tour':st,'auto_tips':auto,'mid':mid,'after_reload':a,'back_to_debts':again,'data_same':d0==await pg.evaluate(DATA),'errs':errs[:4]}
      await ctx.close()
    await b.close()
  print(json.dumps(R,indent=1,ensure_ascii=False))
if __name__=='__main__': asyncio.run(main())
