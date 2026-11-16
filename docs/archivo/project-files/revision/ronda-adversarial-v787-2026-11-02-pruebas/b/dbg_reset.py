import asyncio,json
from playwright.async_api import async_playwright
from h import *
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    ctx,pg,errs=await nueva(b); await al_hoy(pg)
    await pg.evaluate("document.querySelector('header [data-action=settings]').click()"); await pg.wait_for_timeout(400)
    print(await pg.evaluate("[...document.querySelectorAll('[data-action]')].map(e=>e.dataset.action).join(',')"))
    await pg.evaluate("document.querySelector('[data-action=reset]').click()"); await pg.wait_for_timeout(300)
    print(await pg.evaluate("document.getElementById('confirm').classList.contains('open')"))
    await pg.click('#confirmYes'); await pg.wait_for_timeout(900)
    print(await pg.evaluate("[onb(),onbStep,document.getElementById('view').innerText.slice(0,200)]"), errs)
asyncio.run(main())
