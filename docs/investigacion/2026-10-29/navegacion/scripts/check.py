import asyncio, sys
from playwright.async_api import async_playwright
P=sys.argv[1]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for w in (420,980):
      for sch in ('light','dark'):
        pg=await b.new_page(viewport={'width':w,'height':900},color_scheme=sch)
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
        await pg.goto('file://'+P); await pg.wait_for_timeout(500)
        r=await pg.evaluate('''()=>{const W=document.documentElement.clientWidth;const over=[...document.querySelectorAll('body *')].filter(e=>{const b=e.getBoundingClientRect();return b.right>W+1&&!e.closest('.scrollx,pre,table')}).map(e=>e.tagName+'.'+e.className).slice(0,5);
        const imgs=[...document.images];const broken=imgs.filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.getAttribute('src'));
        return {sw:document.documentElement.scrollWidth,W,over,imgs:imgs.length,broken}}''')
        filt={}
        for lab in await pg.evaluate("()=>[...document.querySelectorAll('[data-f]')].map(b=>b.dataset.f)"):
          await pg.click(f'[data-f="{lab}"]'); await pg.wait_for_timeout(100)
          filt[lab]=await pg.evaluate("()=>[...document.querySelectorAll('.inv > *')].filter(e=>e.offsetParent!==null).length")
        print(w,sch,r,filt,errs)
        if w==420 and sch=='light': await pg.screenshot(path=P.replace('.html','-420.png'),full_page=True)
        await pg.close()
    await b.close()
asyncio.run(main())
