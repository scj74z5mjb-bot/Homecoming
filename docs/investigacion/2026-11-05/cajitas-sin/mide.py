import asyncio, os
from playwright.async_api import async_playwright
APP=os.path.abspath('app/index.html'); MOCK=open('mock.js').read()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    pg=await (await b.new_context(viewport={'width':440,'height':956},device_scale_factor=2,reduced_motion='reduce')).new_page()
    await pg.goto('file://'+APP); await pg.wait_for_timeout(1500)
    await pg.evaluate("()=>{S=sample();S.tourDone=true;save();render(true);}")
    await pg.add_script_tag(content=MOCK); await pg.evaluate("()=>{window.FILAS=1}")
    for fn in ['shSavNext()','shPerDay()','shMove()','shPays()']:
      await pg.evaluate("()=>{if(sheetOpen())closeSheet(true);}"); await pg.wait_for_timeout(300)
      if fn=='shMove()': await pg.evaluate("()=>{const l=leftNow();if(l>=0){S.essentials+=l+383708;save();render(true);}}")
      await pg.evaluate(f"()=>{{window.MV=1;{fn}}}"); await pg.wait_for_timeout(700)
      r=await pg.evaluate("""()=>{const sh=document.getElementById('sheet');const h=sh.querySelector('h3'),bg=sh.querySelector('.big');if(!h||!bg)return null;const a=h.getBoundingClientRect(),c=bg.getBoundingClientRect();const cs=getComputedStyle(bg),hs=getComputedStyle(h);
        const lab=bg.previousElementSibling;return {titulo:h.textContent.trim(),h_bottom:a.bottom,big_top:c.top,gap:+(c.top-a.bottom).toFixed(1),big_size:cs.fontSize,ls:cs.letterSpacing,lh:cs.lineHeight,h_size:hs.fontSize,lab:lab?lab.textContent.trim().slice(0,30):''};}""")
      print(fn,r)
    await pg.evaluate("()=>{if(sheetOpen())closeSheet(true);}")
    await pg.evaluate("()=>{if(sheetOpen())closeSheet(true);}"); await pg.evaluate("()=>shSavNext()"); await pg.wait_for_timeout(700)
    await pg.screenshot(path='tallado.png')
    await b.close()
asyncio.run(main())
