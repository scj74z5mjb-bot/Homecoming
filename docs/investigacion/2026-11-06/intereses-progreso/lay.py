import asyncio, os, json, sys
sys.path.insert(0, os.path.abspath('pruebas'))
import v7106test as V
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath('idx.html'); KEY=V.T.KEY; L=open('lay.js').read()
INV=r"""()=>{const v=document.getElementById('view');return {total:document.documentElement.scrollHeight,items:[...v.children].filter(c=>c.getBoundingClientRect().height>0).map(c=>[c.id||c.tagName,Math.round(c.getBoundingClientRect().top+scrollY),Math.round(c.getBoundingClientRect().height)])}}"""
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    for k in ['hoy','X','Y','Z']:
      for tema in (['light','dark'] if k=='X' else ['light']):
        ctx=await b.new_context(viewport={'width':440,'height':956},device_scale_factor=2,is_mobile=True,has_touch=True,locale='es-CR',timezone_id='America/Costa_Rica',color_scheme=tema,reduced_motion='reduce')
        await ctx.add_init_script('window.HC_INTERESES=true;')
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)[:200]))
        await pg.clock.set_fixed_time('2026-11-06T10:00:00-06:00'); await pg.goto(APP); await pg.wait_for_timeout(400)
        e=V.de(V.EJ,'es'); e['theme']='dark' if tema=='dark' else 'light'
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[KEY,json.dumps(e,ensure_ascii=False)])
        await pg.reload(); await pg.wait_for_timeout(700)
        await pg.evaluate("()=>{S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();render()}"); await pg.wait_for_timeout(300)
        await pg.add_style_tag(content='#toast{display:none!important}')
        await pg.click('.tabs [data-tab=progress]'); await pg.wait_for_timeout(900)
        if k!='hoy': await pg.add_script_tag(content=L); await pg.evaluate(f"()=>LAY('{k}')"); await pg.wait_for_timeout(400)
        R[f'{k}-{tema}']={'inv':await pg.evaluate(INV),'err':errs,'ancho':await pg.evaluate("()=>[document.documentElement.scrollWidth,document.documentElement.clientWidth]")}
        await pg.screenshot(path=f'out/prog-{k}-{tema}.png'); await pg.screenshot(path=f'out/prog-{k}-{tema}-full.png',full_page=True)
        await ctx.close()
    await b.close()
  json.dump(R,open('out/lay.json','w'),ensure_ascii=False,indent=1)
  for k,v in R.items(): print(k,v['inv']['total'],v['ancho'],v['err'],[x for x in v['inv']['items']])
asyncio.run(main())
