import asyncio, os, sys
from playwright.async_api import async_playwright
APP=os.path.abspath('app/index.html'); MOCK=open('mock.js').read(); OUT='fotos'; os.makedirs(OUT,exist_ok=True)
SHEETS=[(k,f) for k,f in [('month','shMonth()'),('move','shMove()'),('pays','shPays()'),('why','shWhy()')] if k in os.environ.get('SOLO','month,move,pays,why')]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    for sch in ['light','dark']:
      ctx=await b.new_context(viewport={'width':440,'height':956},device_scale_factor=2,color_scheme=sch,reduced_motion='reduce')
      pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
      await pg.goto('file://'+APP); await pg.wait_for_timeout(1500)
      await pg.evaluate("()=>{S=sample();S.tourDone=true;save();render(true);}")
      await pg.wait_for_timeout(800)
      info=await pg.evaluate("()=>({left:leftNow(),ess:S.essentials})"); print(sch,info)
      for v in [int(x) for x in os.environ.get('VS','0,1,2').split(',')]:
        for k,fn in SHEETS:
          await pg.evaluate(f"()=>{{if(sheetOpen())closeSheet(true);}}"); await pg.wait_for_timeout(400)
          if k=='move': await pg.evaluate("()=>{const l=leftNow();if(l>=0){S.essentials=S.essentials+l+383708;save();render(true);}}")
          if v>0 and not await pg.evaluate("()=>!!window.MOCKED"): await pg.add_script_tag(content=MOCK); await pg.evaluate("()=>window.MOCKED=1")
          await pg.evaluate(f"()=>{{window.MV={v or 1};{fn};}}"); await pg.wait_for_timeout(900); await pg.evaluate("()=>{const e=document.getElementById('toast');if(e)e.style.display='none';}")
          await pg.screenshot(path=f'{OUT}/{k}-{"cajitas" if v==0 else "v"+str(v)}-{sch}.png')
      print(sch,'errores',errs[:5]); await ctx.close()
    await b.close()
asyncio.run(main())
