import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.20 · tu nombre (spec 6e2): saludo en Hoy, cambio en Ajustes.
# spec 6l N (Wilmer, 3 oct): VUELVE la pantalla del nombre en la bienvenida (opcional, con «Saltar», con emojis); deshace lo de 6l A (F2, D2).
# Las verificaciones de «ya no hay pantalla del nombre» (v7.52) se actualizaron a lo de v7.51: pantalla del nombre, Atrás conserva, revelación con nombre.
# La tarjeta del nombre en Hoy (S.nameAsked) solo sale para datos que nunca pasaron por la bienvenida: se fuerza desde el estado.
import asyncio,json
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,**kw):
      ctx=await b.new_context(viewport={'width':W,'height':844},device_scale_factor=2,locale='es-CR',**kw); pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def preguntas(pg):
      for v in ('3500000','180000','950000'):
        await pg.fill('#onbIn',v); await pg.select_option('#onbDay', '15') if await pg.locator('#onbDay').count() else None; await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(350)
      await pg.click('[data-action=onb-h-skip]'); await pg.wait_for_timeout(350)   # v7.66 · spec 6o.3 (U6): la pregunta de horas; «No sé» = 40 h (173 al mes, como antes)
    lead="document.querySelector('#view > p.lead, #view > .cr-franja > p.lead').textContent"
    h1="document.querySelector('#view > h1, #view > .cr-franja > h1').textContent"  # v7.23: el saludo es el título de Hoy

    # 1) spec 6l A (F2, D2): Empezar lleva a la pregunta 1 (no al nombre), Enter avanza, el tema conserva lo escrito, Atrás vuelve a la bienvenida,
    #    la revelación usa el texto de siempre; el nombre (con caracteres raros) se pone en Ajustes y Hoy saluda sin inyectar HTML
    ctx,pg,errs=await nueva()
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(350)
    R['name_screen']=await pg.evaluate("document.querySelector('.onb-q').textContent")=='¿Cómo te gustaría que te llame?'
    R['name_no_step_count']='Paso' not in await pg.evaluate("document.querySelector('.onb').textContent")
    raro='<b>Ana</b> & $1'
    await pg.fill('#onbName',raro)
    await pg.click('header [data-action=theme]'); await pg.wait_for_timeout(200)
    R['theme_keeps_name']=await pg.evaluate("document.getElementById('onbName').value")==raro
    await pg.click('#onbName'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(350)
    R['enter_goes_q1']=await pg.evaluate("(document.querySelector('.onb .eyebrow')||{}).textContent")=='Paso 1 de 4'   # v7.51 aceptaba Intro en el campo del nombre (enterkeyhint=next en iPhone)
    if not R['enter_goes_q1']: await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(350)   # para seguir con lo demás aunque Intro no haya avanzado
    await pg.click('[data-action=onb-back]'); await pg.wait_for_timeout(350)
    R['back_keeps_name']=await pg.evaluate("document.getElementById('onbName').value")==raro
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(350)
    await preguntas(pg)
    rev=await pg.evaluate("document.querySelector('.onb-reveal').textContent")
    R['reveal_uses_name']=(raro+', tu saldo es información') in rev
    R['no_html_injected']=await pg.evaluate("!document.querySelector('.onb-reveal b')")
    await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip');  # v7.24: el recorrido sale solo al entrar await pg.wait_for_timeout(500)
    R['saved_name']=await pg.evaluate("S.name")==raro and await pg.evaluate("S.nameAsked===true")
    R['no_name_card_after_welcome']=await pg.evaluate("!document.getElementById('nameCard')")
    R['today_greets']=(await pg.evaluate(h1))=='Hola, '+raro and (await pg.evaluate(lead)).startswith('Hoy es ')
    R['today_no_html']=await pg.evaluate("!document.querySelector('#view > h1 b, #view > .cr-franja > h1 b')")
    # 2) Ajustes cambia y borra el nombre
    await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(350); await pg.evaluate("(()=>{if(document.documentElement.dataset.reac!=='numeros-a-la-vista')throw new Error('Ajustes sin «Tus números a la vista» (fila 45, 6v8.40)')})()"); await pg.click('#view .door[data-k=name]'); await pg.wait_for_timeout(450)   # 16a (6l Q): Ajustes es una fila por dato; «Cómo te llamo» abre su hoja chica. spec 6l T4d: Ajustes es una pantalla (#view)
    R['settings_row']=await pg.evaluate("document.querySelector('#sheet h3').textContent")=='Cómo te llamo'
    R['settings_field']=await pg.evaluate("document.getElementById('sName').value")==raro
    R['settings_label']=await pg.evaluate("document.querySelector('label[for=sName]').textContent")=='Cómo te llamo'
    await pg.fill('#sName','  Wilmer  '); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(400)
    R['settings_back_to_settings']=await pg.evaluate("document.querySelector('#view h1').textContent")=='Ajustes' and not await pg.evaluate("sheetOpen()") and await pg.evaluate("document.querySelector('#view .door[data-k=name] .val').textContent")=='Wilmer'
    await pg.click('[data-action=set-close]'); await pg.wait_for_timeout(450)   # spec 6l T4d: «‹ Atrás» de Ajustes
    R['settings_saves_trimmed']=await pg.evaluate("S.name")=='Wilmer' and (await pg.evaluate(h1))=='Hola, Wilmer'
    await pg.evaluate("S.lang='en';render()"); await pg.wait_for_timeout(200)
    R['english_greets']=(await pg.evaluate(h1))=='Hi, Wilmer' and (await pg.evaluate(lead)).startswith('Today is ')
    await pg.evaluate("S.lang='es';render()"); await pg.wait_for_timeout(200)
    await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(350); await pg.evaluate("(()=>{if(document.documentElement.dataset.reac!=='numeros-a-la-vista')throw new Error('Ajustes sin «Tus números a la vista» (fila 45, 6v8.40)')})()"); await pg.click('#view .door[data-k=name]'); await pg.wait_for_timeout(450)
    await pg.fill('#sName',''); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(400); await pg.click('[data-action=set-close]'); await pg.wait_for_timeout(450)
    R['empty_plain_greet']=(await pg.evaluate(h1))=='Hola' and (await pg.evaluate(lead)).startswith('Hoy es ')
    # 3) recargar conserva; borrar todo lo borra
    await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(350); await pg.evaluate("(()=>{if(document.documentElement.dataset.reac!=='numeros-a-la-vista')throw new Error('Ajustes sin «Tus números a la vista» (fila 45, 6v8.40)')})()"); await pg.click('#view .door[data-k=name]'); await pg.wait_for_timeout(450); await pg.fill('#sName','Wilmer'); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(300); await pg.click('[data-action=set-close]'); await pg.wait_for_timeout(450)
    await pg.reload(); await pg.wait_for_timeout(500)
    R['reload_keeps']=(await pg.evaluate(h1))=='Hola, Wilmer'
    await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(300); await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=datos] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla datos (fila 45, 6v8.40)');b.click()})()"); await pg.wait_for_timeout(500); await pg.click('#sheet.open [data-action=reset]'); await pg.wait_for_timeout(300)   # fila 45 (6v8.40): «Tus datos» abre su pantalla y «Borrar todo» está ahí
    await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(350)
    R['reset_clears']=await pg.evaluate("document.getElementById('onbName').value")=='' and not await pg.evaluate("S.name")
    R['errors_1']=errs; await ctx.close()

    # 4) sin nombre: textos de siempre (spec 6l A, F2: ya no hay pantalla del nombre ni «Saltar»)
    ctx,pg,errs=await nueva(color_scheme='dark')
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(350)
    await pg.fill('#onbName','Borrar'); await pg.click('[data-action=onb-skip]'); await pg.wait_for_timeout(350)
    R['skip_goes_q1']=await pg.evaluate("document.querySelector('.onb .eyebrow').textContent")=='Paso 1 de 4'
    await preguntas(pg)
    R['skip_reveal_default']=await pg.evaluate("document.querySelector('.onb-reveal').textContent.includes('Tu saldo es información')")
    await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip');  # v7.24: el recorrido sale solo al entrar await pg.wait_for_timeout(500)
    R['skip_no_name']=not await pg.evaluate("S.name") and (await pg.evaluate(h1))=='Hola'
    R['skip_no_card']=await pg.evaluate("!document.getElementById('nameCard')&&S.nameAsked===true")   # con «Saltar» no hay tarjeta en Hoy
    await pg.evaluate("S.name='';S.nameAsked=false;save();render()"); await pg.wait_for_timeout(200)   # datos que nunca vieron la bienvenida
    # v7.65 · spec 6n.15 (NOMBRE, Wilmer 14 oct): la tarjeta del nombre salió de Hoy (antes, v7.52, 6l A F2 · D2, salía una vez sin nombre);
    # quien no lo puso en la bienvenida lo pone en Ajustes › «Cómo te llamo», y el saludo sigue sin inyectar HTML
    R['hoy_sin_tarjeta_del_nombre']=await pg.evaluate("!document.getElementById('nameCard')&&!document.getElementById('hName')&&!document.querySelector('[data-action=name-save],[data-action=name-later]')") and (await pg.evaluate(h1))=='Hola'
    await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(350); await pg.evaluate("(()=>{if(document.documentElement.dataset.reac!=='numeros-a-la-vista')throw new Error('Ajustes sin «Tus números a la vista» (fila 45, 6v8.40)')})()"); await pg.click('#view .door[data-k=name]'); await pg.wait_for_timeout(450)
    await pg.fill('#sName','<i>Ana</i>'); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(400); await pg.click('[data-action=set-close]'); await pg.wait_for_timeout(450)
    R['ajustes_name_saves']=await pg.evaluate("S.name")=='<i>Ana</i>' and (await pg.evaluate(h1))=='Hola, <i>Ana</i>' and await pg.evaluate("!document.querySelector('#view > h1 i, #view > .cr-franja > h1 i')&&S.nameAsked===true")
    await pg.evaluate("S.name='';S.nameAsked=false;save();render()"); await pg.wait_for_timeout(200)
    await pg.reload(); await pg.wait_for_timeout(500)
    R['hoy_sin_tarjeta_al_recargar']=await pg.evaluate("!document.getElementById('nameCard')&&tab==='today'")
    R['demo_no_name']=await pg.evaluate("!sample().name")
    R['errors_2']=errs; await ctx.close()

    # 5) v7.21 · nombres de deudas y gastos anuales con caracteres HTML: se ven como texto, no se inyectan
    ctx,pg,errs=await nueva()
    raro='<u>BAC</u> & "Q"'
    await pg.evaluate("(r)=>{S=sample();S.onboarded=true;S.debts[0].name=r;S.yearly=[{id:'y1',name:r,amount:120000,month:12}];save();render();}",raro)
    vistos={}
    for tb in ('today','debts','savings','progress'):
      await pg.evaluate(f"tab='{tb}';render()"); await pg.wait_for_timeout(250)
      vistos[tb]=await pg.evaluate("(r)=>({inj:!!document.querySelector('#view u'),txt:document.getElementById('view').textContent.includes(r)})",raro)
    R['escape_no_injection']=all(not v['inj'] for v in vistos.values())
    # v7.82 · spec 6w.7: los gastos del año ya no están en la tarjeta de Tu plata sino en la lista de «Ver los {n} gastos del año ›»;
    # y «Tu lista» de Progreso (6w.2) muestra los nombres de las deudas
    await pg.evaluate("tab='savings';render()"); await pg.wait_for_timeout(250)
    # v8 · spec 6v8.1 fila 35: el bloque con «Ver los {n} gastos del año ›» (#yrSee) sale de Tu plata; la lista se abre tocando la fila «Gastos del año» de «Tu mes»
    fila_yr='#view [data-scroll=yearlyCard]:visible' if not await pg.locator('#yrSee:visible').count() else '#yrSee'
    await pg.locator(fila_yr).first.scroll_into_view_if_needed(); await pg.locator(fila_yr).first.click(); await pg.wait_for_timeout(600)
    vistos['yrlist']=await pg.evaluate("(r)=>({inj:!!document.querySelector('#sheetBody u'),txt:document.getElementById('sheetBody').textContent.includes(r)})",raro)
    await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
    R['escape_no_injection']=all(not v['inj'] for v in vistos.values())
    R['escape_text_shown']=vistos['debts']['txt'] and vistos['yrlist']['txt'] and vistos['progress']['txt']
    await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(200)
    await pg.click('#view [data-action=dhist] >> nth=0'); await pg.wait_for_timeout(350)
    R['escape_debt_view']=await pg.evaluate("(r)=>!document.querySelector('#sheetBody u')&&document.querySelector('#sheetBody h3').textContent===r",raro)
    await pg.click('#sheetBody .dv .rc-edit'); await pg.wait_for_timeout(350)
    R['escape_edit_value']=await pg.evaluate("document.getElementById('dName')&&document.getElementById('dName').value")==raro
    await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(200)
    await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(200)
    await pg.evaluate("document.querySelector('[data-action=extra]').click()"); await pg.wait_for_timeout(350)
    R['escape_sheet_no_injection']=await pg.evaluate("!document.querySelector('#sheet u')")
    R['errors_escape']=errs; await ctx.close()

    # 6) la pantalla del nombre no se desborda a 390, 360 y 320
    lay=[]
    for W in (390,360,320):
      ctx,pg,errs=await nueva(W)
      await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(350)
      assert await pg.evaluate("!!document.getElementById('onbName')")
      m=await pg.evaluate("(W)=>{const out=[];document.querySelectorAll('.onb *, header *').forEach(e=>{const q=e.getBoundingClientRect();if(q.width&&(q.right>W+0.5||q.left<-0.5))out.push(e.tagName+'#'+e.id);});return {out,docW:document.documentElement.scrollWidth}}",W)
      if m['out'] or m['docW']>W: lay.append((W,m))
      if W==390: await pg.screenshot(path='n-nombre.png')
      if errs: lay.append((W,errs))
      await ctx.close()
    R['layout']=lay
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=0))
  malos=[k for k,v in R.items() if v is False or (k.startswith('errors') and v) or (k=='layout' and v)]
  assert not malos, malos
asyncio.run(main())
