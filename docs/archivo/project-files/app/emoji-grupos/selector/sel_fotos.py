import asyncio
from playwright.async_api import async_playwright
P='file:///tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/selector/prueba.html'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    for tema in ('light','dark'):
      c=await b.new_context(viewport={'width':440,'height':956},device_scale_factor=2,is_mobile=True,has_touch=True,color_scheme=tema)
      pg=await c.new_page(); errs=[]; pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None); pg.on('pageerror',lambda e: errs.append(str(e)))
      await pg.goto(P); await pg.wait_for_timeout(400)
      h=pg.locator('.hoja')
      await h.screenshot(path='/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/selector/f/1-inicio-'+tema+'.png')
      print(await pg.evaluate("()=>[innerWidth,document.querySelector('main').getBoundingClientRect().width,document.querySelector('.hoja').getBoundingClientRect().width]"))
      # deslizar hasta el helado (índice 11)
      await pg.evaluate("()=>{document.getElementById('fila').scrollLeft=11*56}"); await pg.wait_for_timeout(300)
      st=await pg.evaluate("()=>[...document.querySelectorAll('#cs .ci')].map(e=>e.textContent).join(' ')+' | '+document.getElementById('mEy').textContent")
      print(tema,'tras deslizar:',st)
      await h.screenshot(path='/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/selector/f/2-helado-'+tema+'.png')
      # a medio camino entre dos emojis
      await pg.evaluate("()=>{document.getElementById('fila').scrollLeft=4*56+22}"); await pg.wait_for_timeout(300)
      await h.screenshot(path='/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/selector/f/3-medio-'+tema+'.png')
      # cambiar a Casa y tocar la casa
      await pg.evaluate("()=>{document.getElementById('fila').scrollLeft=11*56}"); await pg.wait_for_timeout(200)
      await pg.click('#probar [data-g=casa]'); await pg.wait_for_timeout(200)
      await pg.evaluate("()=>document.querySelector('#fila .e[data-i=\\'1\\']').click()"); await pg.wait_for_timeout(900)
      st=await pg.evaluate("()=>[...document.querySelectorAll('#cs .ci')].map(e=>e.textContent).join(' ')+' | '+document.getElementById('mEy').textContent")
      print(tema,'casa tocada:',st)
      await h.screenshot(path='/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/selector/f/4-casa-'+tema+'.png')
      ow=await pg.evaluate("()=>document.documentElement.scrollWidth-innerWidth")
      print(tema,'desborde lateral:',ow,'errores:',errs)
      await c.close()
    await b.close()
asyncio.run(main())
