import asyncio,json
from playwright.async_api import async_playwright
from h import *
async def dump(pg):
  return await pg.evaluate("({step:onbStep,onb:onb(),wiz:!!wiz,acts:[...document.querySelectorAll('#view [data-action]')].map(e=>e.dataset.action+(e.dataset.v?'='+e.dataset.v:'')+(e.dataset.h?'h='+e.dataset.h:'')).join(','),inputs:[...document.querySelectorAll('#view input')].map(i=>i.id+':'+i.value).join(','),txt:document.getElementById('view').innerText.replace(/\\s+/g,' ').slice(0,200)})")
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    ctx,pg,errs=await nueva(b)
    for i in range(7):
      d=await dump(pg); print(json.dumps(d,ensure_ascii=False))
      if d['step']==1: await pg.fill('#onbName','Ana')
      if d['step'] in (2,3,4): await pg.fill('#onbIn',['','','3500000','180000','950000'][d['step']])
      if d['step']==5:
        await pg.evaluate("(document.querySelector('#view [data-action^=onb-h]')||{click(){}}).click()"); await pg.wait_for_timeout(300); print(json.dumps(await dump(pg),ensure_ascii=False))
      nx=await pg.locator('#view [data-action=onb-next]').count()
      if nx: await pg.click('#view [data-action=onb-next]'); await pg.wait_for_timeout(500)
    print(errs)
    # after finish
    await pg.click('[data-action=onb-finish]'); await pg.wait_for_timeout(900)
    print(json.dumps(await dump(pg),ensure_ascii=False))
    if await pg.locator('#tourSkip:visible').count(): await pg.click('#tourSkip'); await pg.wait_for_timeout(400)
    print(json.dumps(await dump(pg),ensure_ascii=False))
    await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(500)
    for i in range(6):
      d=await pg.evaluate("({step:wiz&&wiz.step,acts:[...document.querySelectorAll('#view [data-action]')].map(e=>e.dataset.action).join(','),inputs:[...document.querySelectorAll('#view input')].map(i=>i.id).join(','),txt:document.getElementById('view').innerText.replace(/\\s+/g,' ').slice(0,250)})")
      print('WIZ',json.dumps(d,ensure_ascii=False))
      break
asyncio.run(main())
