import asyncio, os, io
from PIL import Image, ImageDraw, ImageFont
from playwright.async_api import async_playwright
APP=os.path.abspath('idx.html'); C=open('caso.js').read()
B_ES="Con tu pago de ahora la deuda no empieza a bajar. Primero hay que subir el pago."
async def una(b,v):
  pg=await (await b.new_context(viewport={'width':440,'height':956},device_scale_factor=2,reduced_motion='reduce',color_scheme='light')).new_page()
  errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
  await pg.goto('file://'+APP); await pg.wait_for_timeout(1500)
  await pg.add_script_tag(content=C); await pg.evaluate("()=>{CASO();const t=document.getElementById('toast');if(t)t.style.display='none'}")
  if v=='B': await pg.evaluate("s=>{I18N.es.wi_no_plan=s}",B_ES)
  if v=='C': await pg.evaluate("()=>REGLA_C()")
  await pg.evaluate("()=>{tab='debts';render(true);shWhatIf('extra')}"); await pg.wait_for_timeout(500)
  await pg.fill('#wAmt','50000'); await pg.wait_for_timeout(600)
  if v=='C': await pg.evaluate("()=>{const P=plan();const r=document.getElementById('wRes');r.innerHTML=`<strong>Con tu pago de ahora terminás en ${P.months} meses (unos ${Math.round(P.months/12)} años).</strong><br><br>`+r.innerHTML}")
  await pg.wait_for_timeout(300)
  txt=await pg.evaluate("()=>document.getElementById('wRes').innerText")
  im=Image.open(io.BytesIO(await pg.screenshot())).convert('RGB'); await pg.close()
  return im,txt,errs
async def main():
  os.makedirs('out',exist_ok=True)
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',64)
    for v in 'ABC':
      im,txt,errs=await una(b,v); print(v,repr(txt),errs)
      w,h=im.size; out=Image.new('RGB',(w,h+120),'white'); out.paste(im,(0,120)); ImageDraw.Draw(out).text((30,22),v,font=f,fill=(20,20,20))
      out.save(f'out/{v}.jpg',quality=88)
    await b.close()
asyncio.run(main())
