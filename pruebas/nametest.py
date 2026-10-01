import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.20 · tu nombre (spec 6e2): saludo en Hoy, cambio en Ajustes.
# spec 6l A (F2, D2) · el nombre sale de la bienvenida: ya no hay pantalla del nombre ni «Saltar», la revelación usa el texto de siempre,
# y el nombre se pone en Ajustes (y en la tarjeta de Hoy, que agrega el otro carril). Las verificaciones de la pantalla vieja esperan ahora lo nuevo.
import asyncio,json
from playwright.async_api import async_playwright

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
        await pg.fill('#onbIn',v); await pg.click('[data-action=onb-next]'); await pg.wait_for_timeout(350)
    lead="document.querySelector('#view > p.lead').textContent"
    h1="document.querySelector('#view > h1').textContent"  # v7.23: el saludo es el título de Hoy

    # 1) spec 6l A (F2, D2): Empezar lleva a la pregunta 1 (no al nombre), Enter avanza, el tema conserva lo escrito, Atrás vuelve a la bienvenida,
    #    la revelación usa el texto de siempre; el nombre (con caracteres raros) se pone en Ajustes y Hoy saluda sin inyectar HTML
    ctx,pg,errs=await nueva()
    await pg.click('[data-action=onb-next]'); await pg.wait_for_timeout(350)
    R['no_name_screen']=await pg.evaluate("!document.getElementById('onbName')&&document.querySelector('.onb-q').textContent==='¿Cuánto debés en total?'")  # antes name_screen: «¿Cómo te gustaría que te llame?»
    R['q1_step_count']=await pg.evaluate("document.querySelector('.onb .eyebrow').textContent")=='Paso 1 de 3'  # antes name_no_step_count: las preguntas de plata siguen contándose 1, 2 y 3
    raro='<b>Ana</b> & $1'
    await pg.fill('#onbIn','3500000')
    await pg.click('header [data-action=theme]'); await pg.wait_for_timeout(200)
    R['theme_keeps_q1']=await pg.evaluate("document.getElementById('onbIn').value")=='3500000'  # antes theme_keeps_name
    await pg.click('#onbIn'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(350)
    R['enter_goes_q2']=await pg.evaluate("document.querySelector('.onb .eyebrow').textContent")=='Paso 2 de 3'  # antes enter_goes_q1
    await pg.click('[data-action=onb-back]'); await pg.wait_for_timeout(350); await pg.click('[data-action=onb-back]'); await pg.wait_for_timeout(350)
    R['back_to_welcome']=await pg.evaluate("onbStep===0&&!!document.querySelector('.onb-art')&&!document.getElementById('onbName')")  # antes back_keeps_name: Atrás desde la pregunta 1 vuelve a la bienvenida
    await pg.click('[data-action=onb-next]'); await pg.wait_for_timeout(350)
    await preguntas(pg)
    rev=await pg.evaluate("document.querySelector('.onb-reveal').textContent")
    R['reveal_without_name']=('Tu saldo es información' in rev) and (', tu saldo' not in rev)  # antes reveal_uses_name: todavía no hay nombre
    R['no_html_injected']=await pg.evaluate("!document.querySelector('.onb-reveal b')")
    await pg.click('[data-action=onb-finish]'); await pg.wait_for_timeout(150); await pg.click('#tourSkip');  # v7.24: el recorrido sale solo al entrar await pg.wait_for_timeout(500)
    R['no_name_saved_yet']=await pg.evaluate("S.name===''&&!S.nameAsked")  # antes saved_name; S.nameAsked queda para la tarjeta de Hoy
    R['hola_without_name']=(await pg.evaluate(h1))=='Hola'
    await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(350)
    await pg.fill('#sName',raro); await pg.click('[data-action=settings-save]'); await pg.wait_for_timeout(400)
    R['settings_sets_name']=await pg.evaluate("S.name")==raro
    R['today_greets']=(await pg.evaluate(h1))=='Hola, '+raro and (await pg.evaluate(lead)).startswith('Hoy es ')
    R['today_no_html']=await pg.evaluate("!document.querySelector('#view > h1 b')")
    # 2) Ajustes cambia y borra el nombre
    await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(350)
    R['settings_field']=await pg.evaluate("document.getElementById('sName').value")==raro
    R['settings_label']=await pg.evaluate("document.querySelector('label[for=sName]').textContent")=='Cómo te llamo'
    await pg.fill('#sName','  Wilmer  '); await pg.click('[data-action=settings-save]'); await pg.wait_for_timeout(400)
    R['settings_saves_trimmed']=await pg.evaluate("S.name")=='Wilmer' and (await pg.evaluate(h1))=='Hola, Wilmer'
    await pg.evaluate("S.lang='en';render()"); await pg.wait_for_timeout(200)
    R['english_greets']=(await pg.evaluate(h1))=='Hi, Wilmer' and (await pg.evaluate(lead)).startswith('Today is ')
    await pg.evaluate("S.lang='es';render()"); await pg.wait_for_timeout(200)
    await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(350)
    await pg.fill('#sName',''); await pg.click('[data-action=settings-save]'); await pg.wait_for_timeout(400)
    R['empty_plain_greet']=(await pg.evaluate(h1))=='Hola' and (await pg.evaluate(lead)).startswith('Hoy es ')
    # 3) recargar conserva; borrar todo lo borra
    await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(300); await pg.fill('#sName','Wilmer'); await pg.click('[data-action=settings-save]'); await pg.wait_for_timeout(300)
    await pg.reload(); await pg.wait_for_timeout(500)
    R['reload_keeps']=(await pg.evaluate(h1))=='Hola, Wilmer'
    await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(300); await pg.click('[data-action=more]'); await pg.wait_for_timeout(300); await pg.click('[data-action=reset]'); await pg.wait_for_timeout(300)
    await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
    await pg.click('[data-action=onb-next]'); await pg.wait_for_timeout(350)
    R['reset_clears']=await pg.evaluate("!document.getElementById('onbName')&&!S.name")
    R['errors_1']=errs; await ctx.close()

    # 4) sin nombre: textos de siempre (spec 6l A, F2: ya no hay pantalla del nombre ni «Saltar»)
    ctx,pg,errs=await nueva(color_scheme='dark')
    await pg.click('[data-action=onb-next]'); await pg.wait_for_timeout(350)
    R['no_skip_button']=await pg.evaluate("!document.querySelector('[data-action=onb-skip]')&&!document.getElementById('onbName')")
    await preguntas(pg)
    R['skip_reveal_default']=await pg.evaluate("document.querySelector('.onb-reveal').textContent.includes('Tu saldo es información')")
    await pg.click('[data-action=onb-finish]'); await pg.wait_for_timeout(150); await pg.click('#tourSkip');  # v7.24: el recorrido sale solo al entrar await pg.wait_for_timeout(500)
    R['skip_no_name']=not await pg.evaluate("S.name") and (await pg.evaluate(h1))=='Hola'
    # v7.52 · el nombre al llegar a Hoy (spec 6l A, F2 · D2): sin nombre, Hoy trae la tarjeta chica una sola vez; «Ahora no» la quita y no vuelve ni al recargar; escribir el nombre saluda sin inyectar HTML
    R['hoy_name_card']=await pg.evaluate("!!document.getElementById('nameCard')&&document.querySelector('#nameCard label[for=hName]').textContent==='¿Cómo te gustaría que te llame?'&&!!document.querySelector('#nameCard [data-action=name-later]')")
    # tarjeta chica: la pregunta es la etiqueta del campo y «Listo» / «Ahora no» van en la misma fila también a 320, sin salirse
    await pg.set_viewport_size({'width':320,'height':568}); await pg.wait_for_timeout(250)
    R['hoy_name_card_small_320']=await pg.evaluate("(()=>{const c=document.getElementById('nameCard').getBoundingClientRect(),a=document.querySelector('#nameCard [data-action=name-save]').getBoundingClientRect(),b=document.querySelector('#nameCard [data-action=name-later]').getBoundingClientRect();return {h:Math.round(c.height),fila:Math.abs(a.top-b.top)<1,dentro:b.right<=c.right&&a.left>=c.left,ancho:document.documentElement.scrollWidth}})()")
    R['hoy_name_card_small_320_ok']=R['hoy_name_card_small_320']['fila'] and R['hoy_name_card_small_320']['dentro'] and R['hoy_name_card_small_320']['h']<=240 and R['hoy_name_card_small_320']['ancho']==320
    await pg.set_viewport_size({'width':390,'height':844}); await pg.wait_for_timeout(250)
    await pg.fill('#hName','<i>Ana</i>'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(400)
    R['hoy_name_card_saves']=await pg.evaluate("S.name")=='<i>Ana</i>' and (await pg.evaluate(h1))=='Hola, <i>Ana</i>' and await pg.evaluate("!document.querySelector('#view > h1 i')&&!document.getElementById('nameCard')&&S.nameAsked===true")
    await pg.evaluate("S.name='';S.nameAsked=false;save();render()"); await pg.wait_for_timeout(200)
    await pg.click('#nameCard [data-action=name-later]'); await pg.wait_for_timeout(400)
    R['hoy_name_later_hides']=await pg.evaluate("!document.getElementById('nameCard')&&S.nameAsked===true&&!S.name") and (await pg.evaluate(h1))=='Hola'
    await pg.reload(); await pg.wait_for_timeout(500)
    R['hoy_name_later_sticks']=await pg.evaluate("!document.getElementById('nameCard')&&tab==='today'")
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
    R['escape_text_shown']=vistos['debts']['txt'] and vistos['savings']['txt']
    await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(200)
    await pg.click('#view [data-action=dhist] >> nth=0'); await pg.wait_for_timeout(350)
    R['escape_debt_view']=await pg.evaluate("(r)=>!document.querySelector('#sheetBody u')&&document.querySelector('#sheetBody h3').textContent===r",raro)
    await pg.click('#sheetBody .dv .rc-edit'); await pg.wait_for_timeout(350)
    R['escape_edit_value']=await pg.evaluate("document.getElementById('dName')&&document.getElementById('dName').value")==raro
    await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(200)
    await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(200)
    await pg.click('[data-action=extra]'); await pg.wait_for_timeout(350)
    R['escape_sheet_no_injection']=await pg.evaluate("!document.querySelector('#sheet u')")
    R['errors_escape']=errs; await ctx.close()

    # 6) la pantalla que reemplaza a la del nombre (pregunta 1, con la píldora del idioma arriba) no se desborda a 390, 360 y 320
    lay=[]
    for W in (390,360,320):
      ctx,pg,errs=await nueva(W)
      await pg.click('[data-action=onb-next]'); await pg.wait_for_timeout(350)
      m=await pg.evaluate("(W)=>{const out=[];document.querySelectorAll('.onb *, header *').forEach(e=>{const q=e.getBoundingClientRect();if(q.width&&(q.right>W+0.5||q.left<-0.5))out.push(e.tagName+'#'+e.id);});return {out,docW:document.documentElement.scrollWidth}}",W)
      if m['out'] or m['docW']>W: lay.append((W,m))
      if W==390: await pg.screenshot(path='n-pregunta1.png')
      if errs: lay.append((W,errs))
      await ctx.close()
    R['layout']=lay
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=0))
  malos=[k for k,v in R.items() if v is False or (k.startswith('errors') and v) or (k=='layout' and v)]
  assert not malos, malos
asyncio.run(main())
