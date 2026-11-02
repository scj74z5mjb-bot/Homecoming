import asyncio,sys
from playwright.async_api import async_playwright
P=sys.argv[1].rstrip("/")
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for t in ('light','dark'):
      c=await b.new_context(viewport={'width':390,'height':844},color_scheme=t); pg=await c.new_page()
      e=[];pg.on('console',lambda x:e.append(x.text) if x.type=='error' else None)
      await pg.goto('file://'+P+'/index.html'); await pg.wait_for_timeout(500)
      await pg.evaluate("()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');document.querySelectorAll('details').forEach(d=>d.open=true)}"); await pg.wait_for_timeout(800)
      sw=await pg.evaluate("document.documentElement.scrollWidth"); bad=await pg.evaluate("[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)")
      print(t,'scrollWidth',sw,'broken',bad,'errors',e)
      await pg.screenshot(path=P+f'/../pag-{t}.png',full_page=True); await c.close()
    await b.close()
asyncio.run(m())
