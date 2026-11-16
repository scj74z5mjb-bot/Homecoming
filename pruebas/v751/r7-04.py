import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R7-04 (y R3-06): recargar en la bienvenida no vuelve al paso 0 ni pierde las respuestas ni el idioma.
# El paso, las respuestas y el idioma se guardan en KEY+'.onb' como el borrador de Armá tu plan. Falla con v7.50. SOLO=b2 corre uno.
# Unión con el prototipo (spec 6l F2): la bienvenida va 0 bienvenida, 1–3 preguntas (deuda, pago, lo que te llega), 4 tus horas;
# el nombre se pregunta al llegar a Hoy (#hName) y Ajustes B guarda «Borrar todo» en «Más ›». El idioma es una píldora que dice
# el otro idioma: «langOn» es lo que dice la píldora («Español» con la app en inglés). Lo escrito a medias que vuelve (b3) es
# el monto de la pregunta, porque el nombre ya no está en la bienvenida.
import asyncio,json
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes
SOLO=_os.environ.get('SOLO')

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,clock='2026-09-30T10:00:00-06:00',locale='es-CR'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale=locale); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def recargar(pg): await pg.reload(); await pg.wait_for_timeout(500)
    async def estado(pg): return await pg.evaluate("({onb:document.body.classList.contains('onb-mode'),step:onbStep,lang:S.lang,html:document.documentElement.lang,data:JSON.parse(JSON.stringify(onbData)),eyebrow:(document.querySelector('.onb .eyebrow')||{}).textContent||'',langOn:(document.getElementById('langPill')||{}).textContent||'',draft:localStorage.getItem(KEY+'.onb')})")
    def quiero(k): return not SOLO or SOLO==k
    allerr=[]

    # b1 · elegir English en la bienvenida y recargar: sigue en inglés (R3-06)
    if quiero('b1'):
      ctx,pg,errs=await nueva()
      await pg.click('[data-action=onb-lang][data-l=en]'); await pg.wait_for_timeout(200)
      antes=await estado(pg); await recargar(pg); despues=await estado(pg)
      R['b1']={'antes':{k:antes[k] for k in ('lang','html','langOn')},'despues':{k:despues[k] for k in ('onb','step','lang','html','langOn')}}
      assert antes['lang']=='en' and antes['langOn']=='Español',R['b1']
      assert despues['onb'] and despues['step']==0 and despues['lang']=='en' and despues['html']=='en' and despues['langOn']=='Español',R['b1']
      allerr+=errs; await ctx.close()

    # b2 · nombre, deuda y pago escritos, recargar en la pregunta del salario: mismo paso y mismas respuestas; atrás las muestra; el final cuadra
    if quiero('b2'):
      ctx,pg,errs=await nueva()
      await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300); await pg.fill('#onbName','Ana'); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)
      await pg.fill('#onbIn','500000'); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)
      await pg.fill('#onbIn','60000'); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)
      antes=await estado(pg); await recargar(pg); despues=await estado(pg)
      R['b2']={'antes':{k:antes[k] for k in ('step','data','eyebrow')},'despues':{k:despues[k] for k in ('onb','step','data','eyebrow','lang')},'campo':await pg.evaluate("(document.getElementById('onbIn')||{}).value")}
      assert antes['step']==4 and antes['data']=={'debt':500000,'pay':60000,'sal':0,'name':'Ana','hw':0,'hwSup':False,'hwOther':False,'day':''},R['b2']   # v7.114 · spec 6bo.8 a: el borrador lleva también el día de pago (vacío hasta que lo escribís); v7.66 · U6: el borrador lleva también las horas
      assert despues['onb'] and despues['step']==4 and despues['data']==antes['data'] and despues['eyebrow']==antes['eyebrow'] and R['b2']['campo']=='',R['b2']
      await pg.click('[data-action=onb-back]'); await pg.wait_for_timeout(300)
      R['b2_atras']=await pg.evaluate("({step:onbStep,campo:document.getElementById('onbIn').value})")
      assert R['b2_atras']=={'step':3,'campo':'60,000'},R['b2_atras']
      await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)
      await pg.fill('#onbIn','950000'); await pg.select_option('#onbDay','15'); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(500)
      await pg.click('[data-action=onb-h-skip]'); await pg.wait_for_timeout(500)   # v7.66 · spec 6o.3 (U6): la pregunta de horas; «No sé» son 40 h (173 al mes), las horas de antes
      R['b2_final']=await pg.evaluate("({step:onbStep,horas:+document.getElementById('revealNum').dataset.roll,nombre:document.querySelector('.onb-reveal').textContent.includes('Ana')})")
      assert R['b2_final']=={'step':6,'horas':round(500000/(950000/173)),'nombre':True},R['b2_final']   # spec 6l N: el nombre se pregunta otra vez en la bienvenida
      await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip'); await pg.wait_for_timeout(400)
      R['b2_app']=await pg.evaluate("({onb:document.body.classList.contains('onb-mode'),name:S.name,salary:S.salary,budget:S.budget,balance:S.debts[0].balance,draft:localStorage.getItem(KEY+'.onb')})")
      assert R['b2_app']=={'onb':False,'name':'Ana','salary':950000,'budget':60000,'balance':500000,'draft':None},R['b2_app']
      await recargar(pg)
      R['b2_app_recarga']=await pg.evaluate("({onb:document.body.classList.contains('onb-mode'),step:onbStep,name:S.name,draft:localStorage.getItem(KEY+'.onb')})")
      assert R['b2_app_recarga']=={'onb':False,'step':0,'name':'Ana','draft':None},R['b2_app_recarga']
      allerr+=errs; await ctx.close()

    # b3 · el nombre a medio escribir (sin tocar Siguiente) también vuelve
    if quiero('b3'):
      ctx,pg,errs=await nueva()
      await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300); await pg.click('[data-action=onb-skip]'); await pg.wait_for_timeout(300); await pg.fill('#onbIn','500000'); await pg.wait_for_timeout(100)
      await recargar(pg)
      R['b3']=await pg.evaluate("({onb:document.body.classList.contains('onb-mode'),step:onbStep,campo:(document.getElementById('onbIn')||{}).value,debt:onbData.debt})")
      assert R['b3']=={'onb':True,'step':2,'campo':'500,000','debt':500000},R['b3']
      allerr+=errs; await ctx.close()

    # b4 · con la app en inglés, «Borrar todo» y recargar: la bienvenida sigue en inglés (R3-06)
    if quiero('b4'):
      ctx,pg,errs=await nueva()
      await pg.click('[data-action=onb-lang][data-l=en]'); await pg.wait_for_timeout(200)
      await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbStep=6;render()")   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
      await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip'); await pg.wait_for_timeout(300)
      await pg.evaluate("shSettings()"); await pg.wait_for_timeout(300); await pg.evaluate("(()=>{if(document.querySelector('#view .aj-grupo')){document.querySelectorAll('#view .aj-cab[aria-expanded=false]').forEach(b=>b.click());return}document.querySelector('#view [data-action=more],#sheet [data-action=more]').click()})()"); await pg.wait_for_timeout(300); await pg.click('[data-action=reset]'); await pg.wait_for_timeout(300); await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
      antes=await estado(pg); await recargar(pg); despues=await estado(pg)
      R['b4']={'antes':{k:antes[k] for k in ('onb','step','lang')},'despues':{k:despues[k] for k in ('onb','step','lang','html','langOn','data')}}
      assert antes['onb'] and antes['step']==0 and antes['lang']=='en',R['b4']
      assert despues['onb'] and despues['step']==0 and despues['lang']=='en' and despues['html']=='en' and despues['langOn']=='Español' and despues['data']=={'debt':0,'pay':0,'sal':0,'name':'','hw':0,'hwSup':False,'hwOther':False,'day':''},R['b4']
      allerr+=errs; await ctx.close()

    # b5 · borrador roto o malicioso: la app arranca, el paso se acota a lo respondido, los montos raros cuentan 0, el nombre no ejecuta HTML, un idioma raro se ignora
    if quiero('b5'):
      casos={
        'json_roto':('xx',{'step':0,'lang':'es','b':0,'debt':0}),
        'paso_sin_datos':('{"s":5,"d":{"debt":"<img src=x onerror=alert(1)>","pay":1e400,"sal":-5,"name":"x"},"l":"xx"}',{'step':2,'lang':'es','b':0,'debt':0}),
        'paso_5_sin_salario':('{"s":5,"d":{"debt":500000,"pay":60000,"sal":0,"name":""},"l":"es"}',{'step':4,'lang':'es','b':0,'debt':500000}),
        'paso_negativo':('{"s":-3,"d":{"debt":500000},"l":"en"}',{'step':0,'lang':'en','b':0,'debt':500000}),
        'nombre_html':('{"s":1,"d":{"name":"<b>Ana</b>"},"l":"es"}',{'step':1,'lang':'es','b':0,'debt':0}),
        'sin_objeto':('[1,2]',{'step':0,'lang':'es','b':0,'debt':0}),
      }
      R['b5']={}
      for k,(v,esp) in casos.items():
        ctx,pg,errs=await nueva()
        await pg.evaluate("v=>localStorage.setItem(KEY+'.onb',v)",v); await recargar(pg)
        r=await pg.evaluate("({onb:document.body.classList.contains('onb-mode'),step:onbStep,lang:S.lang,b:document.querySelectorAll('.onb b,.onb img[src=x]').length,debt:onbData.debt,campo:(document.getElementById('onbName')||{}).value,nombre:'name' in onbData,w:document.documentElement.scrollWidth<=innerWidth})")
        R['b5'][k]={'r':r,'errs':errs}
        assert r['onb'] and r['w'] and not errs and {x:r[x] for x in esp}==esp,(k,R['b5'][k])
        if k=='nombre_html': assert r['campo']=='<b>Ana</b>' and r['nombre'] is True and r['b']==0,(k,r)   # spec 6l N: el nombre vuelve a la bienvenida; entra como texto en el campo, sin HTML
        await ctx.close()
      # borrador completo y válido: se retoma en el resultado, en inglés, con las horas correctas
      ctx,pg,errs=await nueva()
      await pg.evaluate("localStorage.setItem(KEY+'.onb',JSON.stringify({s:5,d:{debt:500000,pay:60000,sal:950000,name:'Ana',day:'15'},l:'en'}))"); await recargar(pg)   # v7.114 · spec 6bo.8 a.5: un borrador sin día vuelve a la pregunta del día; este lleva el 15 para seguir midiendo lo de antes
      # v7.66 · spec 6o.3 (U6): un borrador de antes (sin horas) en el paso 5 se retoma en la pregunta de horas, no en el resultado; con «No sé» (40 h, 173 al mes) da las horas de antes
      R['b5_valido_horas']=await pg.evaluate("({onb:document.body.classList.contains('onb-mode'),step:onbStep,lang:S.lang,pregunta:document.querySelectorAll('[data-action=onb-hw]').length,rev:!!document.getElementById('revealNum')})")
      assert R['b5_valido_horas']=={'onb':True,'step':5,'lang':'en','pregunta':4,'rev':False},R['b5_valido_horas']
      await pg.click('[data-action=onb-h-skip]'); await pg.wait_for_timeout(500)
      R['b5_valido']=await pg.evaluate("({onb:document.body.classList.contains('onb-mode'),step:onbStep,lang:S.lang,horas:+document.getElementById('revealNum').dataset.roll,en:document.querySelector('.onb-reveal').textContent.includes(t('ob_enter'))})")
      assert R['b5_valido']=={'onb':True,'step':6,'lang':'en','horas':round(500000/(950000/173)),'en':True},R['b5_valido']
      allerr+=errs; await ctx.close()

    # b6 · con la app ya armada, un borrador viejo se ignora y se borra
    if quiero('b6'):
      ctx,pg,errs=await nueva()
      await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbStep=6;render()")   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
      await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip'); await pg.wait_for_timeout(300)
      await pg.evaluate("localStorage.setItem(KEY+'.onb',JSON.stringify({s:3,d:{debt:1,pay:1,sal:0,name:'Z'},l:'en'}))"); await recargar(pg)
      R['b6']=await pg.evaluate("({onb:document.body.classList.contains('onb-mode'),lang:S.lang,debts:S.debts.length,draft:localStorage.getItem(KEY+'.onb')})")
      assert R['b6']=={'onb':False,'lang':'es','debts':1,'draft':None},R['b6']
      allerr+=errs; await ctx.close()

    await b.close()
  R['errores']=allerr
  print(json.dumps(R,ensure_ascii=False,indent=0))
  assert not allerr,allerr
asyncio.run(main())
