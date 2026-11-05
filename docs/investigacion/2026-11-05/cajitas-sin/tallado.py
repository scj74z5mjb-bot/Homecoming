import asyncio, os
from playwright.async_api import async_playwright
APP=os.path.abspath('app/index.html'); MOCK=open('mock.js').read()
V={'1':'','2':'#sheet h3+.big{margin-top:14px!important;margin-bottom:16px!important}','3':'#sheet h3+.big{margin-top:14px!important;margin-bottom:16px!important;letter-spacing:-.025em!important}'}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    pg=await (await b.new_context(viewport={'width':440,'height':956},device_scale_factor=2,reduced_motion='reduce')).new_page()
    await pg.goto('file://'+APP); await pg.wait_for_timeout(1500)
    await pg.evaluate("()=>{S=sample();S.tourDone=true;save();render(true);}")
    await pg.add_script_tag(content=MOCK); await pg.evaluate("()=>{window.FILAS=1}")
    for k,css in V.items():
      await pg.evaluate("(c)=>{let s=document.getElementById('tv');if(!s){s=document.createElement('style');s.id='tv';document.head.appendChild(s);}s.textContent=c;}",css)
      await pg.evaluate("()=>{if(sheetOpen())closeSheet(true);}"); await pg.wait_for_timeout(300)
      await pg.evaluate("()=>shSavNext()"); await pg.wait_for_timeout(700)
      await pg.evaluate("()=>{const e=document.getElementById('toast');if(e)e.style.display='none';}")
      await pg.screenshot(path=f'tallado-{k}.png')
    await b.close()
asyncio.run(main())
