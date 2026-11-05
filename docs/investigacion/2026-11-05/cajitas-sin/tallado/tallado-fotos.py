import asyncio, os, io
from PIL import Image, ImageDraw, ImageFont
from playwright.async_api import async_playwright
APP=os.path.abspath('app/index.html'); MOCK=open('mock.js').read(); FIX=open('tallado-arreglo.css').read()
CASOS=[('siguiente-paso',"shSavNext()"),('pagos-del-mes',"window.MV=1;shMonth()"),('prestamo',"window.HV=3;shHist(S.payments[0].debt)")]
async def foto(pg,abrir,fix):
  await pg.evaluate("()=>{if(sheetOpen())closeSheet(true);document.getElementById('fx')?.remove()}"); await pg.wait_for_timeout(300)
  if fix: await pg.evaluate("c=>{const s=document.createElement('style');s.id='fx';s.textContent=c;document.head.appendChild(s)}",FIX)
  await pg.evaluate(f"()=>{{{abrir};}}"); await pg.wait_for_timeout(900)
  return Image.open(io.BytesIO(await pg.screenshot())).convert('RGB')
async def main():
  os.makedirs('r4',exist_ok=True)
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    for sch in ['light','dark']:
      pg=await (await b.new_context(viewport={'width':440,'height':956},device_scale_factor=2,reduced_motion='reduce',color_scheme=sch)).new_page()
      await pg.goto('file://'+APP); await pg.wait_for_timeout(1500)
      await pg.evaluate("()=>{S=sample();S.tourDone=true;save();render(true);}")
      await pg.add_script_tag(content=MOCK); await pg.evaluate("()=>{window.FILAS=1;window.HERO=1;const t=document.getElementById('toast');if(t)t.style.display='none'}")
      for k,abrir in CASOS:
        a=await foto(pg,abrir,False); d=await foto(pg,abrir,True)
        W,H=a.size; out=Image.new('RGB',(W*2+40,H+90),(255,255,255) if sch=='light' else (20,22,30))
        out.paste(a,(0,90)); out.paste(d,(W+40,90)); dr=ImageDraw.Draw(out)
        f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',44)
        col=(30,30,30) if sch=='light' else (230,230,230)
        dr.text((20,20),'Antes',font=f,fill=col); dr.text((W+60,20),'Después',font=f,fill=col)
        out.save(f'r4/{k}-{sch}.jpg',quality=85)
      await pg.close()
    await b.close()
asyncio.run(main())
