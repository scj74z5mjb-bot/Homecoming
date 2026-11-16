import os,json,asyncio
W=os.path.dirname(os.path.abspath(__file__))
APPDIR=os.environ.get('APP') or os.path.join(W,'app787')
APP='file://'+os.path.join(APPDIR,'index.html')
CHROME=os.environ.get('CHROME','/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
HOY='2026-11-02T10:00:00-06:00'
async def block(route):
  await route.abort()
async def nueva(b,W_=390,H=844,tema='light',url=None,clock=True):
  ctx=await b.new_context(viewport={'width':W_,'height':H},device_scale_factor=1,locale='es-CR',timezone_id='America/Costa_Rica',color_scheme=tema,accept_downloads=True)
  await ctx.route('http://**/*',block); await ctx.route('https://**/*',block)
  pg=await ctx.new_page(); errs=[]
  pg.on('pageerror',lambda e:errs.append('PAGEERROR '+str(e)))
  pg.on('console',lambda m:errs.append('CONSOLE '+m.text) if m.type=='error' else None)
  if clock: await pg.clock.set_fixed_time(HOY)
  await pg.goto(url or APP); await pg.wait_for_timeout(500)
  return ctx,pg,errs
async def al_hoy(pg):
  await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbData.hw=48;onbStep=6;render()"); await pg.wait_for_timeout(300)
  await pg.click('[data-action=onb-finish]'); await pg.wait_for_timeout(800)
  if await pg.locator('#tourSkip:visible').count(): await pg.click('#tourSkip'); await pg.wait_for_timeout(400)
async def state(pg):
  return await pg.evaluate("JSON.parse(JSON.stringify(S))")
async def ls(pg):
  return await pg.evaluate("localStorage.getItem(KEY)")
