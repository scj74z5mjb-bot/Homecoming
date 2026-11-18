import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R6-01 / R10-05: los botones Tema y Ajustes del encabezado se nombran en el idioma de la app,
# y el del tema dice cuál está puesto. Falla con v7.50 (aria-label fijos «Tema» y «Ajustes»).
import asyncio,json
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,clock='2026-09-30T10:00:00-06:00',scheme='light'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR',color_scheme=scheme); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def bienvenida(pg):
      await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbStep=6;render()")   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
      await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip'); await pg.wait_for_timeout(300)
      # los consejos de cada pestaña salen a los 700 ms y, con la máquina lenta, tapaban el encabezado: se dan por vistos (como journey.py)
      await pg.evaluate("S.tips={debts:true,savings:true,money:true,progress:true};save()")
    LABELS="({tema:document.querySelector('[data-action=theme]').getAttribute('aria-label'),ajustes:document.querySelector('[data-action=settings]').getAttribute('aria-label'),oscuro:isDark(),lang:document.documentElement.lang})"
    # v7.114 · spec 6bq.5b 3 (M3): con las pestañas ya no hay botón del tema arriba; el tema se cambia en Ajustes › Tema. Mismo cambio (claro ↔ oscuro), con toques, y de vuelta a la pestaña.
    async def tema_por_ajustes(pg):
      assert await pg.evaluate("(e=>!e||e.getClientRects().length===0)(document.querySelector('header [data-action=theme]'))"),'con las pestañas el botón del tema no se ve (6bq.5b 3)'
      a=await pg.evaluate("isDark()")
      await pg.click('[data-action=settings]'); await pg.wait_for_timeout(400)
      await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=app] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla app (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open [data-action=set-f][data-k=theme]'); await pg.wait_for_timeout(400)
      await pg.click('#sheet [data-action=theme-set][data-t=%s]'%('light' if a else 'dark')); await pg.wait_for_timeout(300)
      await pg.click('#sheet [data-action=set-back]'); await pg.wait_for_timeout(400)
      await pg.click('#sheet.open .set-back [data-action=sheet-back]'); await pg.wait_for_timeout(400)   # fila 45 (6v8.40): la hoja del tema vuelve a «Preferencias»; su «Atrás», a Ajustes
      await pg.click('[data-action=set-close]'); await pg.wait_for_timeout(500)
      assert await pg.evaluate("isDark()")!=a and not await pg.evaluate("sheetOpen()||!!setScr"),'el tema no cambió o Ajustes sigue abierto'
    ESP={'light':'Tema: Claro','dark':'Tema: Oscuro'}; ING={'light':'Theme: Light','dark':'Theme: Dark'}
    def espera(l,dic): return dic['dark' if l['oscuro'] else 'light']
    allerr=[]

    # 1 · bienvenida (renderOnb): en español y en inglés
    ctx,pg,errs=await nueva()
    R['onb_es']=await pg.evaluate(LABELS)
    assert R['onb_es']['tema']==espera(R['onb_es'],ESP) and R['onb_es']['ajustes']=='Ajustes',R['onb_es']
    await pg.click('[data-action=onb-lang][data-l=en]'); await pg.wait_for_timeout(200)
    R['onb_en']=await pg.evaluate(LABELS)
    assert R['onb_en']['lang']=='en' and R['onb_en']['tema']==espera(R['onb_en'],ING) and R['onb_en']['ajustes']=='Settings',R['onb_en']
    await pg.click('[data-action=onb-lang][data-l=es]'); await pg.wait_for_timeout(200)

    # 2 · pestañas (render): cambiar idioma desde Ajustes y volver
    await bienvenida(pg)
    R['hoy_es']=await pg.evaluate(LABELS)
    assert R['hoy_es']['tema']==espera(R['hoy_es'],ESP) and R['hoy_es']['ajustes']=='Ajustes',R['hoy_es']
    await pg.evaluate("shSettings();shSetField('lang')"); await pg.wait_for_timeout(300); await pg.click('[data-action=lang][data-l=en]'); await pg.wait_for_timeout(300); await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(200)   # 16a (6l Q): Idioma en su hoja chica
    R['hoy_en']=await pg.evaluate(LABELS)
    assert R['hoy_en']['lang']=='en' and R['hoy_en']['tema']==espera(R['hoy_en'],ING) and R['hoy_en']['ajustes']=='Settings',R['hoy_en']
    # en las cuatro pestañas
    for tb in ('debts','savings','progress','today'):
      await pg.evaluate(f"tab='{tb}';render()"); await pg.wait_for_timeout(150)
      l=await pg.evaluate(LABELS); R['tab_'+tb]=l
      assert l['tema']==espera(l,ING) and l['ajustes']=='Settings',(tb,l)

    # 3 · tocar el tema cambia lo que dice el botón (claro ↔ oscuro)
    # v7.114 · spec 6bq.5b 3 (M3): con las pestañas el tema se cambia en Ajustes › Tema (el botón de arriba no se ve); su nombre sigue al tema y se oye otra vez donde sí se ve (Armá tu plan, punto 4, con toque real)
    antes=await pg.evaluate(LABELS); await tema_por_ajustes(pg); despues=await pg.evaluate(LABELS)
    R['toque_tema']={'antes':antes,'despues':despues}
    assert antes['oscuro']!=despues['oscuro'] and despues['tema']==espera(despues,ING) and antes['tema']!=despues['tema'],R['toque_tema']
    # sobrevive a recargar
    await pg.reload(); await pg.wait_for_timeout(500); R['recarga']=await pg.evaluate(LABELS)
    assert R['recarga']['tema']==espera(R['recarga'],ING) and R['recarga']['ajustes']=='Settings',R['recarga']

    # 4 · Armá tu plan (renderWiz)
    await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(300); R['wiz_en']=await pg.evaluate(LABELS)
    assert await pg.evaluate("!!wiz") and R['wiz_en']['tema']==espera(R['wiz_en'],ING) and R['wiz_en']['ajustes']=='Settings',R['wiz_en']
    assert await pg.evaluate("(e=>!!e&&e.getClientRects().length>0)(document.querySelector('header [data-action=theme]'))"),'en Armá tu plan (sin engranaje) el botón del tema se ve (6bq.5b 3)'
    await pg.click('[data-action=theme]'); await pg.wait_for_timeout(300); R['wiz_toque']=await pg.evaluate(LABELS)
    assert await pg.evaluate("!!wiz") and R['wiz_toque']['oscuro']!=R['wiz_en']['oscuro'] and R['wiz_toque']['tema']==espera(R['wiz_toque'],ING),R['wiz_toque']
    await pg.evaluate("wiz=null;S.lang='es';save();render()"); await pg.wait_for_timeout(200); R['vuelta_es']=await pg.evaluate(LABELS)
    assert R['vuelta_es']['tema']==espera(R['vuelta_es'],ESP) and R['vuelta_es']['ajustes']=='Ajustes',R['vuelta_es']

    # 5 · tema Auto con el sistema de noche: el botón dice Oscuro
    await pg.evaluate("S.theme='auto';save()"); await ctx.close()
    ctx2,pg2,e2=await nueva(scheme='dark'); R['auto_noche']=await pg2.evaluate(LABELS)
    assert R['auto_noche']['oscuro'] and R['auto_noche']['tema']=='Tema: Oscuro',R['auto_noche']

    # 6 · diccionario: las claves nuevas en los dos idiomas, sin hueco, y ninguna etiqueta del encabezado con ⟨clave⟩
    R['i18n']=await pg2.evaluate("({...i18nCheck(),aria:['aria_theme','aria_settings'].map(k=>[I18N.es[k],I18N.en[k]])})")
    assert R['i18n']['ok'] and R['i18n']['es']==R['i18n']['en'] and all(a and b for a,b in R['i18n']['aria']),R['i18n']
    allerr+=errs+e2; await ctx2.close()

    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
