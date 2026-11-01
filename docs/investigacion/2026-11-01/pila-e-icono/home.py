import asyncio,base64,os
from playwright.async_api import async_playwright
OPC={'A-ventana':'icono/A2-ventana-cerca.png','B-puerta':'icono/B2-puerta-cerca.png','C-h-actual':'icono/C-h-actual.png'}
def u(f): return 'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
COL=['#C9D3E6','#E8C9B5','#BFD8D2','#D9CBE8','#E6DDB8','#C4CBD6','#D8BFC6','#BCC9DE']
def page(icon,dark):
  wall='linear-gradient(160deg,#2B3550,#151A28 60%,#0E111B)' if dark else 'linear-gradient(160deg,#F3E2D3,#D9E2EF 55%,#C8D4E8)'
  cells=''
  for i in range(20):
    if i==9: cells+=f'<div class=c><img src="{u(icon)}"><span>Homecoming</span></div>'
    else: cells+=f'<div class=c><i style="background:{COL[i%8]};opacity:{.55 if dark else .8}"></i><span>&nbsp;</span></div>'
  return f'''<html><body style="margin:0;width:440px;height:956px;background:{wall};font-family:-apple-system,system-ui,sans-serif;overflow:hidden">
<div style="height:62px;color:{'#fff' if dark else '#111'};font-weight:600;font-size:17px;padding:20px 34px 0">9:41</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);row-gap:22px;padding:28px 26px">{cells}</div>
<style>.c{{display:flex;flex-direction:column;align-items:center;gap:6px}}.c img,.c i{{display:block;width:66px;height:66px;border-radius:15px;box-shadow:0 1px 3px rgba(0,0,0,.18)}}.c span{{font-size:12px;color:{'#fff' if dark else '#111'};text-shadow:{'0 1px 2px rgba(0,0,0,.5)' if dark else 'none'}}}</style></body></html>'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    pg=await b.new_page(viewport={'width':440,'height':956},device_scale_factor=3)
    os.makedirs('icono/home',exist_ok=True)
    for k,f in OPC.items():
      for dk in (False,True):
        await pg.set_content(page(f,dk)); await pg.wait_for_timeout(150)
        await pg.screenshot(path=f'icono/home/{k}-{"noche" if dk else "dia"}.png')
    await b.close()
asyncio.run(main())
