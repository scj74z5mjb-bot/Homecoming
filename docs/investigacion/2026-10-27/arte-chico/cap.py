# Captura cada lugar del arte chico a 440x956, DPR 3, con la imagen actual y con cada opción (solo en la página cargada).
import asyncio, os, sys, json, base64, io, glob
from PIL import Image
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath('beta/index.html'); CH='/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
VAR=sys.argv[1] if len(sys.argv)>1 else 'day'
LUG={
 'cards':("tab='debts';render();wizOpen()", None),
 'envelope':("tab='debts';render();shHist(S.debts[0].id)", '#sheet'),
 'tendedero':("tab='debts';render();shTotal()", '#sheet'),
 'receipt':("tab='savings';render()", '#yearlyCard'),
 'lamp':("tab='progress';render();shWay()", '#sheet'),
 'mug':("tab='today';render();justPaid=true;render()", '#tipCard'),
}
def data(p):
  im=Image.open(p).convert('RGBA'); b=io.BytesIO(); im.save(b,'WEBP',quality=90,method=6,exact=True)
  return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
async def shot(br,key,img,out):
  ctx=await br.new_context(viewport={'width':440,'height':956},device_scale_factor=3,locale='es-CR',color_scheme='dark' if VAR=='night' else 'light')
  pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
  await pg.goto(APP); await pg.wait_for_timeout(400)
  d=data(img) if img else None
  if d: await pg.evaluate("([k,v,d])=>{WEBP[k][v]=d}",[key,VAR,d])
  setup,sel=LUG[key]
  await pg.evaluate("S=sample();S.toured=true;S.tips={today:true,debts:true,savings:true,progress:true};loadDemo('cards');save();"+setup)
  await pg.wait_for_timeout(1400)
  await pg.add_style_tag(content='#toast{display:none!important}')
  await pg.wait_for_timeout(600)
  box=await pg.evaluate("""(k)=>{const i=[...document.querySelectorAll('.card-art img, .onb-art img')].find(i=>i.src===WEBP[k].day||i.src===WEBP[k].night);if(!i)return null;i.scrollIntoView({block:'center'});const c=(i.closest('#sheet .sheet-in')||i.closest('.sheet')||i.closest('section')||i.parentElement).getBoundingClientRect(),r=i.getBoundingClientRect();return {cx:c.x,cw:c.width,top:r.top,bot:r.bottom}}""",key)
  if not box: print(json.dumps({'key':key,'error':'sin imagen','errs':errs})); await ctx.close(); return
  await pg.wait_for_timeout(300)
  box=await pg.evaluate("""(k)=>{const i=[...document.querySelectorAll('.card-art img, .onb-art img')].find(i=>i.src===WEBP[k].day||i.src===WEBP[k].night);const c=(i.closest('section')||i.closest('#sheet')||i.parentElement).getBoundingClientRect(),r=i.getBoundingClientRect();return {cx:Math.max(c.x,0),cw:Math.min(c.width,440),top:r.top,bot:r.bottom}}""",key)
  y0=max(box['top']-30,0); clip={'x':box['cx'],'y':y0,'width':box['cw'],'height':min(box['bot']+110,956)-y0}
  await pg.screenshot(path=out,clip=clip)
  src=await pg.evaluate("(k)=>[...document.querySelectorAll('.card-art img, .onb-art img')].filter(i=>i.src===WEBP[k].day||i.src===WEBP[k].night).length",key)
  print(json.dumps({'key':key,'out':out,'img_en_pantalla':src,'errs':errs}))
  await ctx.close()
async def main():
  os.makedirs('caps',exist_ok=True)
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path=CH)
    for key in (sys.argv[2].split(',') if len(sys.argv)>2 else LUG):
      await shot(br,key,None,f'caps/{key}-hoy-{VAR}.png')
      for f in sorted(glob.glob(os.environ.get('DIR','fin2')+f'/{key}-*.png')):
        n=os.path.basename(f)[:-4]
        await shot(br,key,f,f'caps/{n}-{VAR}.png')
    await br.close()
asyncio.run(main())
