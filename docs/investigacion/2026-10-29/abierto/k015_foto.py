import asyncio, sys, os
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for v in ('viejo','nuevo'):
      ctx=await b.new_context(viewport={'width':440,'height':956},device_scale_factor=3,color_scheme='dark',locale='es-CR')
      pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:120]))
      await pg.clock.install(time='2026-10-29T10:00:00-06:00')
      await pg.goto('file://'+D+'/'+v+'.html'); await pg.wait_for_timeout(800)
      await pg.evaluate("()=>{S=sample();S.toured=true;S.tips={today:true,debts:true,savings:true,progress:true};S.theme='dark';save();tab='today';render();window.scrollTo(0,0)}")
      await pg.wait_for_timeout(1200)
      th=await pg.evaluate("document.documentElement.getAttribute('data-theme')||document.body.className")
      n=await pg.evaluate("document.querySelectorAll('.fr-art svg, .fr-art img').length")
      await pg.screenshot(path=f'{D}/{v}-hoy.png')
      el=await pg.query_selector('.fr-art')
      if el: await el.screenshot(path=f'{D}/{v}-arte.png')
      print(v,th,n,bool(el),errs)
      await ctx.close()
    await b.close()
asyncio.run(m())
