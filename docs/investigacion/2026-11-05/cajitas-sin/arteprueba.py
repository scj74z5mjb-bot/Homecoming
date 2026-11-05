import asyncio, os, base64
from playwright.async_api import async_playwright
APP=os.path.abspath('app/index.html'); MOCK=open('mock.js').read()
def du(f): return 'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
ARTS={'light':du('weave/monedas_1200.png'),'dark':du('weave/monedas_1200_noche.png')}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    for sch,u in ARTS.items():
      ctx=await b.new_context(viewport={'width':440,'height':956},device_scale_factor=2,color_scheme=sch,reduced_motion='reduce')
      pg=await ctx.new_page(); await pg.goto('file://'+APP); await pg.wait_for_timeout(1500)
      await pg.evaluate("()=>{S=sample();S.tourDone=true;save();render(true);const l=leftNow();S.essentials=S.essentials+l+383708;save();render(true);}")
      await pg.add_script_tag(content=MOCK); await pg.evaluate("()=>{window.MV=1}")
      await pg.evaluate("()=>shMove()"); await pg.wait_for_timeout(800)
      n=await pg.evaluate("(u)=>{const i=document.querySelector('#sheet .card-art img');if(!i)return 'no';i.src=u;return 'img';}",u)
      await pg.evaluate("()=>{const e=document.getElementById('toast');if(e)e.style.display='none';}"); await pg.wait_for_timeout(400)
      print(sch,n); await pg.screenshot(path=f'weave/mover_monedas_{sch}.png'); await ctx.close()
    await b.close()
asyncio.run(main())
