import asyncio, os, json
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath('live/index.html'); CH='/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path=CH)
    for v in ('dark','light'):
      ctx=await br.new_context(viewport={'width':440,'height':956},device_scale_factor=3,locale='es-CR',color_scheme=v)
      pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto(APP); await pg.wait_for_timeout(500)
      await pg.evaluate("S=sample();S.toured=true;S.tips={today:true,debts:true,savings:true,progress:true};save();tab='today';render()")
      await pg.wait_for_timeout(2000)
      await pg.add_style_tag(content='#toast{display:none!important}')
      info=await pg.evaluate("""()=>[...document.querySelectorAll('.fr-art')].map(i=>{const r=i.getBoundingClientRect();const k=Object.keys(WEBP).find(k=>WEBP[k].day===i.src||WEBP[k].night===i.src);return {k,cls:i.parentElement.className,x:r.x,y:r.y,w:r.width,h:r.height,nw:i.naturalWidth,nh:i.naturalHeight}})""")
      await pg.screenshot(path=f'ven/hoy-{v}.png')
      print(json.dumps({'v':v,'info':info,'errs':errs}))
      await ctx.close()
    await br.close()
asyncio.run(main())
