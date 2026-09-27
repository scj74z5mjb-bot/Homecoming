import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.23 · spec 6e3: logo a Hoy, «Hola, {name}» como título, orden de Hoy, carrete alineado, chanchito de noche.
import asyncio,json,base64,io
from PIL import Image
from playwright.async_api import async_playwright

ALINEA="""()=>{const out={};for(const [k,sel] of [['fila','.runway strong'],['grande','#hoursCard .big']]){const el=document.querySelector(sel);const reels=el.querySelectorAll('.reel');if(!reels.length){out[k]=null;continue;}const r=reels[reels.length-1];const st=r.firstChild;const m=new DOMMatrix(getComputedStyle(st).transform);const idx=Math.round(-m.m42/r.getBoundingClientRect().height);const dig=st.children[idx].getBoundingClientRect();
 const tn=[...el.childNodes].find(n=>n.nodeType===3&&n.textContent.includes('h'));const rg=document.createRange();const p=tn.textContent.indexOf('h');rg.setStart(tn,p);rg.setEnd(tn,p+1);out[k]=+(dig.bottom-rg.getBoundingClientRect().bottom).toFixed(1);}return out;}"""

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,**kw):
      ctx=await b.new_context(viewport={'width':W,'height':844},device_scale_factor=2,locale='es-CR',**kw); pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg,errs
    ctx,pg,errs=await nueva()
    # logo: no hace nada en la bienvenida ni en Armá tu plan
    await pg.click('header [data-action=home]'); await pg.wait_for_timeout(300)
    R['logo_welcome_stays']=await pg.evaluate("onb()&&onbStep===0")
    await pg.evaluate("S=sample();S.onboarded=true;S.name='Wilmer';S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='debts';render()"); await pg.wait_for_timeout(300)
    R['logo_is_button_44']=await pg.evaluate("(()=>{const b=document.querySelector('header [data-action=home]');return b.tagName==='BUTTON'&&b.getBoundingClientRect().height>=44})()")
    # logo desde otra pestaña, con una hoja abierta
    await pg.click('header [data-action=home]'); await pg.wait_for_timeout(350)
    R['logo_goes_today']=await pg.evaluate("tab==='today'")
    # con una hoja abierta, tocar arriba la cierra primero (el fondo oscuro tapa el encabezado)
    await pg.evaluate("tab='debts';render()"); await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(350)
    await pg.mouse.click(60,30); await pg.wait_for_timeout(350)
    R['tap_top_closes_sheet']=await pg.evaluate("!document.getElementById('sheet').classList.contains('open')")
    await pg.click('header [data-action=home]'); await pg.wait_for_timeout(350)
    R['then_logo_today']=await pg.evaluate("tab==='today'")
    # logo durante el recorrido: lo cierra y va a Hoy
    await pg.evaluate("startTour()"); await pg.wait_for_timeout(300); await pg.evaluate("tourStep(1)"); await pg.wait_for_timeout(300)
    await pg.click('header [data-action=home]'); await pg.wait_for_timeout(350)
    R['logo_ends_tour']=await pg.evaluate("tab==='today'&&tourI===-1&&document.getElementById('tour').hidden")
    # título y orden de Hoy
    R['h1_hola_name']=await pg.evaluate("document.querySelector('#view > h1').textContent")=='Hola, Wilmer'
    R['lead_today_is']=(await pg.evaluate("document.querySelector('#view > p.lead').textContent")).startswith('Hoy es ')
    orden=await pg.evaluate("[...document.getElementById('view').children].map(e=>e.id||e.className.split(' ')[0]||e.tagName)")
    R['orden']=orden
    def pos(x): return next((i for i,v in enumerate(orden) if x in v),-1)
    R['steps_before_until']=0<=pos('stepsCard')<pos('untilCard') and pos('hoursCard')<pos('stepsCard') and pos('untilCard')<pos('payList')
    await pg.evaluate("S.name='';render()"); await pg.wait_for_timeout(200)
    R['h1_hola_sin_nombre']=await pg.evaluate("document.querySelector('#view > h1').textContent")=='Hola'
    await pg.evaluate("S.lang='en';S.name='Wilmer';render()"); await pg.wait_for_timeout(200)
    R['h1_english']=await pg.evaluate("document.querySelector('#view > h1').textContent")=='Hi, Wilmer'
    # logo en Armá tu plan: no saca de ahí
    await pg.evaluate("S.lang='es';wizOpen()"); await pg.wait_for_timeout(300)
    await pg.click('header [data-action=home]'); await pg.wait_for_timeout(300)
    R['logo_wizard_stays']=await pg.evaluate("!!wiz")
    R['errors_1']=errs; await ctx.close()
    # carrete alineado con la «h», claro y oscuro
    for t in ('light','dark'):
      ctx,pg,errs=await nueva(color_scheme=t)
      await pg.evaluate("S=sample();S.onboarded=true;save();tab='today';render()"); await pg.wait_for_timeout(2800)
      d=await pg.evaluate(ALINEA); R[f'reel_{t}']=d
      R[f'reel_aligned_{t}']=all(v is not None and abs(v)<=1 for v in d.values())
      R[f'errors_{t}']=errs; await ctx.close()
    # chanchito de noche: se ven los ojos y el hocico (tinta dentro del cuerpo)
    ctx,pg,errs=await nueva()
    uri=await pg.evaluate("WEBP.piggy.night"); await ctx.close()
    im=Image.open(io.BytesIO(base64.b64decode(uri.split(',',1)[1]))).convert('RGBA')
    import numpy as np; caja=np.array(im.crop((559,200,907,465))).astype(int); oscuros=int(((caja[...,3]>200)&(caja[...,:3].mean(-1)<90)).sum())
    R['piggy_night_dark_px']=oscuros; R['piggy_night_face']=oscuros>1500
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=0))
  malos=[k for k,v in R.items() if v is False or (k.startswith('errors') and v)]
  assert not malos, malos
asyncio.run(main())
