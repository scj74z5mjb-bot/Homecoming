import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · EN-05-T3 (docs/investigacion/2026-09-30/ingles/05-progreso.md): en los stickers de código la etiqueta de arriba
# quedaba cortada por la forma (ONE DOWN, EXTRA CASH, EARLY BIRD…) y a debt1 se le cortaban las puntas contra el borde del SVG.
# Falla con v7.50 y pasa con el arreglo. Mide en los dos idiomas, todos los stickers que no son de Astra.
# Unión con el prototipo (spec 6l F4, Progreso B): Progreso muestra tres stickers y el álbum entero vive en su hoja
# («Tu álbum ›»); las 26 cajitas y la de debt1 se miran ahí.
import asyncio,json
from playwright.async_api import async_playwright

# Por cada sticker de código: las esquinas de la etiqueta (caja de avance, de la altura de las mayúsculas a la línea base)
# tienen que caer dentro de la forma, y la forma con su borde de 7 tiene que caber en el SVG.
JS=r"""
(lang)=>{S.lang=lang;const out={};const host=document.createElement('div');host.style.cssText='position:fixed;left:0;top:0;width:320px;height:220px';document.body.appendChild(host);
for(const a of achievements()){const w=WEBP['stk_'+a.id];if(w&&w.day)continue;host.innerHTML=stickerFR(a,a.i,'t');
  const svg=host.querySelector('svg'),txt=svg.querySelector('text'),shape=svg.querySelectorAll('path')[1],bb=txt.getBBox(),fs=+txt.getAttribute('font-size'),ty=+txt.getAttribute('y'),pt=svg.createSVGPoint();
  const inside=(x,y)=>{pt.x=x;pt.y=y;return shape.isPointInFill(pt)};const top=ty-.72*fs,mid=(top+ty)/2,x0=bb.x,x1=bb.x+bb.width;
  const pts=[[x0,top],[x1,top],[x0,ty],[x1,ty],[x0,mid],[x1,mid]],fuera=pts.filter(p=>!inside(...p)).map(p=>p.map(v=>+v.toFixed(1)));
  const sr=shape.getBoundingClientRect(),vr=svg.getBoundingClientRect(),k=vr.width/160,m=3.5*k-.5;
  const borde=[sr.left-m<vr.left,sr.top-m<vr.top,sr.right+m>vr.right,sr.bottom+m>vr.bottom].some(Boolean);
  out[a.id]={label:txt.textContent,fs:+fs.toFixed(2),fuera,borde,rect:[sr.left-vr.left,sr.top-vr.top,sr.right-vr.left,sr.bottom-vr.top].map(v=>+(v/k).toFixed(1))};}
host.remove();return out;}
"""
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]
    await pg.clock.install(time='2026-09-30T10:00:00-06:00')
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    await pg.goto(APP); await pg.wait_for_timeout(400)
    await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
    await pg.evaluate("ACH.slice(8).forEach(a=>{delete WEBP['stk_'+a.id]});render()"); await pg.wait_for_timeout(200)  # v7.61 (spec 6i, «09 a 26»): los 26 tienen imagen; se quitan 09 a 26 en la página para seguir midiendo el sticker de código, que queda de respaldo
    malos=[]
    for lang in ('en','es'):
      r=await pg.evaluate(JS,lang); R[lang]=r
      assert len(r)>=12,('pocos stickers de código',len(r))
      for k,v in r.items():
        if v['fuera'] or v['borde']: malos.append((lang,k,v['label'],v['fuera'],v['borde']))
    R['cortados']=malos
    # el álbum de verdad: todo ganado, se dibuja sin errores y la cajita de debt1 abre su hoja de cerca
    await pg.evaluate("S.lang='en';S.earned=ACH.map(a=>a.id);save();tab='progress';render()"); await pg.wait_for_timeout(500)
    await pg.click('#stkCard [data-action=album]'); await pg.wait_for_timeout(500)
    R['cajitas_con_sticker']=await pg.evaluate("document.querySelectorAll('#sheet .ach-slot.on').length")
    await pg.click('#sheet .ach-slot[data-id=debt1]'); await pg.wait_for_timeout(500)
    R['zoom_debt1']=await pg.evaluate("[!!document.querySelector('.stk-zoom.code svg'),document.querySelector('.stk-zoom text')&&document.querySelector('.stk-zoom text').textContent]")
    R['errores_consola']=errs
    print(json.dumps(R,ensure_ascii=False,indent=1))
    assert not malos,malos
    assert R['cajitas_con_sticker']==26 and R['zoom_debt1'][0] and R['zoom_debt1'][1]=='ONE DOWN',R['zoom_debt1']
    assert not errs,errs
    await b.close()
asyncio.run(main())
