import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.40 · spec 6e9 H: la casa de la bienvenida se mueve (usa assert).
# Piezas presentes y cargadas, de día y de noche; se mueven; con «reducir movimiento» no; la mecedora se recorta en la baranda;
# el fondo más las piezas, sin mover, reproduce la casa aprobada (diferencia media chica).
# v7.98 (spec 6av = 6p, tanda única 1A): la bienvenida es la calle y ya no lleva la casa. houseArt() sigue en el código (regla 2: no se borra lo que funciona),
# así que la prueba la pone a mano en un div aparte (PON) y mide lo mismo de antes; además pide que la bienvenida no tenga la casa (welcome_sin_casa).
import asyncio,json,io,base64
PON="(()=>{let d=document.getElementById('v740');if(d)d.remove();d=document.createElement('div');d.id='v740';d.className='onb-art';d.innerHTML=houseArt();document.body.appendChild(d);})()"
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
RAIZ=_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..'))

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    for tema in ('light','dark'):
      ctx=await b.new_context(viewport={'width':390,'height':844},color_scheme=tema); pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(500)
      R[f'welcome_sin_casa_{tema}']=await pg.evaluate("onb()&&onbStep===0&&!!document.querySelector('#view .onb-barrio .bz-escena')&&!document.querySelector('#view .house-r')")
      await pg.evaluate(PON)
      i=await pg.evaluate("""(()=>{const h=document.querySelector('#v740 .house-r');if(!h)return null;const k=isDark()?'night':'day';
        return {n:h.querySelectorAll('.hp').length,loaded:[...h.querySelectorAll('img')].every(x=>x.complete&&x.naturalWidth>0),
          srcs:[...h.querySelectorAll('img')].every(x=>Object.values(WEBP).some(v=>v[k]===x.src)),
          anim:[...h.querySelectorAll('.hp img')].map(x=>getComputedStyle(x).animationName),
          clip:getComputedStyle(h.querySelector('.hp-chair')).clipPath,
          aria:h.getAttribute('aria-hidden')}})()""")
      R[f'house_{tema}']=bool(i) and i['n']==3 and i['loaded'] and i['srcs'] and i['anim']==['hcSway','hcSway2','hcRock'] and 'inset' in i['clip'] and i['aria']=='true'
      await pg.evaluate("S.theme=S.theme==='dark'?'light':'dark';applyTheme();render()"); await pg.wait_for_timeout(300); await pg.evaluate(PON)
      R[f'house_theme_switch_{tema}']=await pg.evaluate("(()=>{const k=isDark()?'night':'day';return onb()&&[...document.querySelectorAll('.house-r img')].every(x=>Object.values(WEBP).some(v=>v[k]===x.src))})()")
      R[f'errors_{tema}']=errs; await ctx.close()
    ctx=await b.new_context(viewport={'width':390,'height':844},reduced_motion='reduce'); pg=await ctx.new_page(); await pg.goto(APP); await pg.wait_for_timeout(300); await pg.evaluate(PON)
    R['reduced_motion_still']=await pg.evaluate("[...document.querySelectorAll('.house-r .hp img')].every(i=>getComputedStyle(i).animationName==='none')")
    for W in (320,360):
      await pg.set_viewport_size({'width':W,'height':700}); await pg.wait_for_timeout(150)
      R[f'fits_{W}']=await pg.evaluate("(()=>{const r=document.querySelector('.house-r').getBoundingClientRect();return r.left>=0&&r.right<=innerWidth&&document.documentElement.scrollWidth<=innerWidth})()")
    # el fondo más las piezas quietas reproduce la casa aprobada
    W_=json.loads(await pg.evaluate("JSON.stringify({b:WEBP.houseBase.day,c:WEBP.house_chair.day,u:WEBP.house_bush.day,a:WEBP.house_agave.day,old:WEBP.house.day,L:HOUSE_L})"))
    await ctx.close()
  dec=lambda u:Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')
  base=dec(W_['b']);Wd,Hd=base.size
  for k,key in (('bush','u'),('agave','a'),('chair','c')):
    L=W_['L'][k];pc=dec(W_[key]).resize((round(L['w']/100*Wd),round(L['h']/100*Hd)))
    if 'c' in L: pc=pc.crop((0,0,pc.width,round(L['c']/100*Hd)))
    base.alpha_composite(pc,(round(L['x']/100*Wd),round(L['y']/100*Hd)))
  O=Image.open(_os.path.join(RAIZ,'arte','aprobadas','1-nuevas-11-dia','house-day.png')).convert('RGBa').resize((Wd,Hd),Image.LANCZOS).convert('RGBA')
  o=np.array(O).astype(int);m=o[...,3]>200
  err=lambda im:np.abs(np.array(im).astype(int)[...,:3]-o[...,:3]).max(-1)[m]
  d,ref=err(base),err(dec(W_['old']))   # ref: la casa de antes (aprobada), que ya trae el error de la compresión
  R['recompose_mean_diff']=round(float(d.mean()),2); R['old_house_mean_diff']=round(float(ref.mean()),2); R['recompose_p99']=float(np.percentile(d,99)); R['old_p99']=float(np.percentile(ref,99))
  R['recompose_ok']=R['recompose_mean_diff']<=R['old_house_mean_diff']+1 and R['recompose_p99']<=R['old_p99']+15
  print(json.dumps(R,ensure_ascii=False,indent=1))
  bad=[k for k,v in R.items() if v is False or (k.startswith('errors') and v)]
  assert not bad,bad
asyncio.run(main())
