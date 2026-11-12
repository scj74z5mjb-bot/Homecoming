import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R6-08 · el manifiesto dice lang es-CR y traía la descripción en inglés
# (docs/investigacion/2026-09-30/revision-codigo/R6.md). Falla con v7.50: la descripción empezaba «Your debt…».
import asyncio,json,re
from playwright.async_api import async_playwright

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]
    await pg.clock.install(time='2026-09-30T10:00:00-06:00')
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    await pg.goto(APP); await pg.wait_for_timeout(400)
    html_lang=await pg.evaluate("document.documentElement.lang")
    href=await pg.evaluate("document.querySelector('link[rel=manifest]').href")
    # el manifiesto se lee como lo lee el navegador: por la URL a la que apunta el <link>
    await pg.goto(href); await pg.wait_for_timeout(200)
    crudo=await pg.evaluate("document.body.innerText")
    m=json.loads(crudo)
    desc=m.get('description','')
    R['html_lang']=html_lang; R['manifest_lang']=m.get('lang'); R['description']=desc
    ingles=re.compile(r'\b(your|debt|hours|life|plan that|cushion|surprises)\b',re.I)
    R['tiene_ingles']=bool(ingles.search(desc))
    R['tiene_espanol']=all(w in desc.lower() for w in ('deuda','horas','vida','colchón'))
    R['calzan']=(m.get('lang') or '').split('-')[0]=='es' and html_lang.split('-')[0]=='es'
    # 1) lang del manifiesto y del <html> son español
    assert R['calzan'],R
    # 2) la descripción habla ese idioma, sin restos del texto en inglés
    assert not R['tiene_ingles'] and R['tiene_espanol'],R
    # 3) el resto del manifiesto no cambió
    R['claves']=sorted(m.keys()); R['iconos']=len(m.get('icons',[]))
    assert m['name']=='Homecoming' and m['short_name']=='Homecoming' and m['display']=='standalone' and m['start_url']=='./' and R['iconos']==3,R
    R['errores_consola']=errs
    assert not errs,errs
    await ctx.close(); await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
