import asyncio, os, json, sys, copy, re
sys.path.insert(0, os.path.abspath('pruebas'))
import v7106test as V
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath('idx.html'); KEY=V.T.KEY; MOCK=open('int2.js').read()
def palabras(t): return len(re.findall(r"[^\s|]+",t.replace('|',' ')))
async def una(b,tema,caso,nombre,mock,R,full=False):
  ctx=await b.new_context(viewport={'width':440,'height':956},device_scale_factor=2,is_mobile=True,has_touch=True,locale='es-CR',timezone_id='America/Costa_Rica',color_scheme=tema,reduced_motion='reduce')
  await ctx.add_init_script('window.HC_INTERESES=true;')
  pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)[:200]))
  await pg.clock.set_fixed_time('2026-11-06T10:00:00-06:00'); await pg.goto(APP); await pg.wait_for_timeout(400)
  e=V.de(caso,'es'); e['theme']='dark' if tema=='dark' else 'light'
  await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[KEY,json.dumps(e,ensure_ascii=False)])
  await pg.reload(); await pg.wait_for_timeout(700)
  await pg.add_style_tag(content='#toast{display:none!important}')
  if mock: await pg.add_script_tag(content=MOCK)
  await pg.evaluate("()=>{tab='progress';render(true);shInt()}"); await pg.wait_for_timeout(900)
  txt=await pg.evaluate("()=>document.getElementById('sheetBody').innerText.replace(/\\n+/g,' | ')")
  med=await pg.evaluate("()=>{const B=document.getElementById('sheetBody');return [B.scrollWidth,B.clientWidth,document.getElementById('sheet').scrollHeight]}")
  R[nombre]={'texto':txt,'palabras':palabras(txt),'ancho':med,'err':errs}
  await pg.screenshot(path=f'out/{nombre}.png'); await ctx.close()
async def main():
  os.makedirs('out',exist_ok=True); R={}
  g1=copy.deepcopy(V.EJ); g1['debts'][0]['aprUnknown']=True; g1['debts'][0]['apr']=36.48
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    for mock,pre in [(False,'hoy'),(True,'nueva')]:
      await una(b,'light',g1,f'{pre}-tasa-dia',mock,R)
      await una(b,'dark',g1,f'{pre}-tasa-noche',mock,R)
      await una(b,'light',V.EJ,f'{pre}-ejemplo-dia',mock,R)
      await una(b,'light',V.BORDES['never1'],f'{pre}-no-termina-dia',mock,R)
    await b.close()
  json.dump(R,open('out/int2.json','w'),ensure_ascii=False,indent=1)
  for k,v in R.items(): print(k,v['palabras'],v['ancho'],v['err']); print('   ',v['texto'])
asyncio.run(main())
