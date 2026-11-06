import asyncio, os, json, sys
sys.path.insert(0, os.path.abspath('pruebas'))
import v7106test as V
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath('idx.html'); KEY=V.T.KEY; L=open('lay.js').read(); G=open('logro2.js').read()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    for tema in ['light','dark']:
      ctx=await b.new_context(viewport={'width':440,'height':956},device_scale_factor=2,is_mobile=True,has_touch=True,locale='es-CR',timezone_id='America/Costa_Rica',color_scheme=tema,reduced_motion='reduce')
      await ctx.add_init_script('window.HC_INTERESES=true;')
      pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)[:200]))
      await pg.clock.set_fixed_time('2026-11-06T10:00:00-06:00'); await pg.goto(APP); await pg.wait_for_timeout(400)
      e=V.de(V.EJ,'es'); e['theme']='dark' if tema=='dark' else 'light'
      await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[KEY,json.dumps(e,ensure_ascii=False)])
      await pg.reload(); await pg.wait_for_timeout(700)
      await pg.evaluate("()=>{S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();render()}"); await pg.wait_for_timeout(300)
      await pg.click('.tabs [data-tab=progress]'); await pg.wait_for_timeout(900)
      await pg.add_style_tag(content='#toast:not(.on){display:none!important}')
      await pg.add_script_tag(content=L); await pg.evaluate("()=>LAY2()"); await pg.wait_for_timeout(400)
      await pg.evaluate("()=>{const e=document.getElementById('toast');e.classList.remove('on');clearTimeout(e._t)}"); await pg.add_style_tag(content='#paysRow{margin-bottom:14px}'); await pg.wait_for_timeout(300); await pg.screenshot(path=f'out/Y2-{tema}-full.png',full_page=True); print(tema,await pg.evaluate("()=>[document.documentElement.scrollHeight,document.getElementById('fundProg').getBoundingClientRect().height,document.documentElement.scrollWidth]"))
      await pg.add_script_tag(content=G); await pg.evaluate("()=>LOGRO2()"); await pg.wait_for_timeout(300)
      await pg.screenshot(path=f'out/G2-{tema}.png'); print(errs)
      await ctx.close()
    await b.close()
asyncio.run(main())
