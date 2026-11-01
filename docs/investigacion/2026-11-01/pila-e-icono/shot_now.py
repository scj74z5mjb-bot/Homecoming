import asyncio, os, sys
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath('app/index.html')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for theme in ['light','dark']:
      c=await b.new_context(viewport={'width':440,'height':956},device_scale_factor=3,color_scheme=theme)
      pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.add_init_script("Date.now=(()=>{const o=Date.now;const d=new Date('2026-11-03T10:00:00-06:00').getTime()-o();return ()=>o()+d})();")
      await pg.goto(APP); await pg.wait_for_timeout(800)
      await pg.evaluate("()=>{const s=sample();s.theme='%s';s.seenTour=true;localStorage.setItem(KEY,JSON.stringify(s));}"%theme)
      await pg.reload(); await pg.wait_for_timeout(1500); await pg.evaluate("()=>document.querySelectorAll('.toast,#toast').forEach(e=>e.remove())")
      await pg.screenshot(path=f'now-hoy-{theme}.png')
      print(theme, errs[:3])
    await b.close()
asyncio.run(main())
