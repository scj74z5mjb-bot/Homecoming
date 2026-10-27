import asyncio, os, json, base64, io, sys
from PIL import Image
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath('live/index.html'); CH='/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
def data(p):
  im=Image.open(p).convert('RGBA'); b=io.BytesIO(); im.save(b,'WEBP',quality=90,method=6,exact=True)
  return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path=CH)
    for name,img in (('antes',None),('despues','cal/calendar-night-nueva.png')):
      ctx=await br.new_context(viewport={'width':440,'height':956},device_scale_factor=3,locale='es-CR',color_scheme='dark')
      pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto(APP); await pg.wait_for_timeout(500)
      if img: await pg.evaluate("d=>{WEBP.calendar.night=d}",data(img))
      await pg.evaluate("S=sample();S.toured=true;S.tips={today:true,debts:true,savings:true,progress:true};save();tab='today';render();shMonth()")
      await pg.wait_for_timeout(1500)
      box=await pg.evaluate("()=>{const i=document.querySelector('#sheet .card-art img, .sheet .card-art img');if(!i)return null;const r=i.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height}}")
      y0=max(box['y']-40,0)
      await pg.screenshot(path=f'cal/hoja-{name}.png',clip={'x':0,'y':y0,'width':440,'height':260})
      print(json.dumps({'n':name,'box':box,'errs':errs}))
      await ctx.close()
    await br.close()
asyncio.run(main())
