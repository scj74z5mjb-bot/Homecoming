import asyncio,json
from playwright.async_api import async_playwright
from h import *
D="({step:wiz&&wiz.step,n:wiz&&wiz.debts.length,acts:[...document.querySelectorAll('#view [data-action]')].map(e=>e.dataset.action+(e.dataset.m?'='+e.dataset.m:'')+(e.dataset.v?'='+e.dataset.v:'')).join(','),inputs:[...document.querySelectorAll('#view input,#view select')].map(i=>i.id+':'+i.type+':'+i.value).join(','),txt:document.getElementById('view').innerText.replace(/\\s+/g,' ').slice(0,300)})"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    ctx,pg,errs=await nueva(b); await al_hoy(pg)
    await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(500)
    print(json.dumps(await pg.evaluate(D),ensure_ascii=False))
    await pg.click('#view [data-action=wiz-next]'); await pg.wait_for_timeout(500)
    print(json.dumps(await pg.evaluate(D),ensure_ascii=False))
asyncio.run(main())
