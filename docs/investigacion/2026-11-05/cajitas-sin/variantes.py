import asyncio, os
from playwright.async_api import async_playwright
APP=os.path.abspath('app/index.html'); MOCK=open('mock.js').read(); OUT='r3'; os.makedirs(OUT,exist_ok=True)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    for sch in ['light','dark']:
      ctx=await b.new_context(viewport={'width':440,'height':956},device_scale_factor=2,color_scheme=sch,reduced_motion='reduce')
      pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto('file://'+APP); await pg.wait_for_timeout(1500)
      await pg.evaluate("()=>{S=sample();S.tourDone=true;if(!S.pro)S.pro={on:true,g:[]};S.pro.on=true;save();render(true);try{proAdd(8000,'otros','','mano');proAdd(12450,'comida','','mano');}catch(e){}}"); await pg.wait_for_timeout(800)
      await pg.add_script_tag(content=MOCK); await pg.evaluate("()=>{window.FILAS=1;window.HERO=1;}")
      for v in [1,2,3,4]:
        for k,fn in [('hist',f'window.HV={v};shHist(S.payments[0].debt)'),('otros',f"window.OV={v};shBgList('otros')")]:
          await pg.evaluate("()=>{if(sheetOpen())closeSheet(true);}"); await pg.wait_for_timeout(350)
          await pg.evaluate(f"()=>{{{fn};}}"); await pg.wait_for_timeout(700)
          await pg.evaluate("()=>{const e=document.getElementById('toast');if(e)e.style.display='none';}")
          await pg.screenshot(path=f'{OUT}/{k}-{v}-{sch}.png')
      print(sch,'errores',errs[:3]); await ctx.close()
    await b.close()
asyncio.run(main())
