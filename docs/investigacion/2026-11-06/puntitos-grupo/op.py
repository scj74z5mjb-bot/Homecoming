import asyncio, os, io
from PIL import Image, ImageDraw, ImageFont
from playwright.async_api import async_playwright
APP=os.path.abspath('idx.html')
PEN='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20h4L19 9a2.1 2.1 0 0 0-4-4L4 16z"/><path d="M13.5 6.5l4 4"/></svg>'
OPS={
 '0':'',
 '1':'.sheet input.bg-name{background:none}.bg-sp-f{position:relative}.bg-sp-f>.mx-pen{position:absolute;color:var(--muted);pointer-events:none;line-height:0}',
 '2':'.sheet input.bg-name{background:linear-gradient(var(--muted),var(--muted)) left bottom 5px/100% 1px no-repeat}',
 '3':'.sheet input.bg-name{background:none}',
}
async def main():
  os.makedirs('out',exist_ok=True)
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',60)
    for sch in ['light','dark']:
      for k,css in OPS.items():
        pg=await (await b.new_context(viewport={'width':440,'height':956},device_scale_factor=2,reduced_motion='reduce',color_scheme=sch)).new_page()
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('file://'+APP); await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{S=sample();S.tourDone=true;S.pro={on:true,g:[]};save();render(true);const t=document.getElementById('toast');if(t)t.style.display='none'}")
        ok=await pg.evaluate("()=>pfReady()")
        await pg.evaluate("()=>shBgSplit()"); await pg.wait_for_timeout(800)
        if css: await pg.add_style_tag(content=css)
        if k=='1': await pg.evaluate("s=>document.querySelectorAll('#sheetBody .bg-name').forEach(i=>{i.insertAdjacentHTML('afterend','<span class=mx-pen>'+s+'</span>');const p=i.nextElementSibling;p.style.left=(i.offsetLeft+i.offsetWidth+6)+'px';p.style.top=(i.offsetTop+i.offsetHeight-7-19)+'px';})",PEN)
        await pg.wait_for_timeout(300)
        im=Image.open(io.BytesIO(await pg.screenshot())).convert('RGB')
        print(sch,k,'pfReady',ok,errs,await pg.evaluate("()=>[...document.querySelectorAll('#sheetBody input[id^=bgA_]')].map(e=>Math.round(e.getBoundingClientRect().top)).join(',')"))
        W,H=im.size; bg=(255,255,255) if sch=='light' else (24,26,34)
        out=Image.new('RGB',(W,H+110),bg); out.paste(im,(0,110)); ImageDraw.Draw(out).text((30,20),k,font=f,fill=(20,20,20) if sch=='light' else (235,235,235))
        out.save(f'out/{k}-{sch}.jpg',quality=88); await pg.close()
    await b.close()
asyncio.run(main())
