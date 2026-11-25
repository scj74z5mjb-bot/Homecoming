import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
import asyncio,json,re
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes
URL=APP
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME); R={}; fails=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR',color_scheme='dark'); pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    await pg.goto(URL); await pg.wait_for_timeout(400)
    state=lambda: pg.evaluate("({onb:document.body.classList.contains('onb-mode'),onboarded:S.onboarded,step:onbStep,wiz:wiz?wiz.step:null,tab,debts:S.debts.length,dark:isDark(),view:(document.querySelector('#view h1')||{}).textContent})")
    async def toggle(label,times=2):
      before=await state()
      for _ in range(times):
        if await pg.locator('header [data-action=theme]').is_visible(): await pg.click('header [data-action=theme]'); await pg.wait_for_timeout(120)
        else:
          # spec 6bq.5b 3 (M3): con las pestañas no hay botón del tema arriba; el tema se cambia en Ajustes › Tema, con clics, y se vuelve a la pestaña
          d0=await pg.evaluate("isDark()")
          await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(300)
          await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=app] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla app (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open [data-action=set-f][data-k=theme]'); await pg.wait_for_timeout(300)
          await pg.click(f"#sheet [data-action=theme-set][data-t={'light' if d0 else 'dark'}]"); await pg.wait_for_timeout(200)
          await pg.click('#sheet [data-action=set-back]'); await pg.wait_for_timeout(300)
          await pg.click('#sheet.open .set-back [data-action=sheet-back]'); await pg.wait_for_timeout(300)   # fila 45 (6v8.40): la hoja del tema vuelve a «Preferencias»; su «Atrás», a Ajustes
          await pg.click('[data-action=set-close]'); await pg.wait_for_timeout(300)
          if (await pg.evaluate("isDark()"))==d0: fails.append((label,'Ajustes › Tema no cambió el tema'))
      after=await state()
      same=all(before[k]==after[k] for k in ['onb','onboarded','step','wiz','tab','debts','view'])
      if not same: fails.append((label,before,after))
      return same
    # --- the exact sequence from the recording: welcome, theme, double tap, language, theme
    R['welcome_theme_x1']=await toggle('welcome',1); R['welcome_theme_x2_fast']=await toggle('welcome-double',2)
    await pg.click('[data-action=onb-lang][data-l=en]'); await pg.wait_for_timeout(150); R['welcome_en_theme']=await toggle('welcome-en',1); await pg.click('[data-action=onb-lang][data-l=es]'); await pg.wait_for_timeout(100); await toggle('welcome-es',1)
    R['welcome_back_to_es']=await pg.evaluate("S.lang==='es'&&document.getElementById('langPill').dataset.l==='en'")  # spec 6l A (F2): una sola píldora con el otro idioma
    await pg.reload(); await pg.wait_for_timeout(400); R['reload_after_theme_still_welcome']=(await state())['onb']
    # --- onboarding steps: typed values survive the theme toggle
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)
    R['name_screen_first']=await pg.evaluate("!!document.getElementById('onbName')&&!document.getElementById('onbIn')")  # spec 6l N: vuelve la pantalla del nombre
    await pg.click('[data-action=onb-skip]'); await pg.wait_for_timeout(300)
    R['skip_goes_to_q1']=await pg.evaluate("!!document.getElementById('onbIn')")
    await pg.fill('#onbIn','535656'); await toggle('onb-step1',1)
    R['typed_value_kept']=await pg.evaluate("document.getElementById('onbIn').value")=='535,656'
    await pg.click('#onbIn'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(300); await pg.fill('#onbIn','64646'); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)
    await pg.fill('#onbIn','4646'); await pg.select_option('#onbDay','15'); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)
    R['pay_gt_salary_warned']=await pg.evaluate("document.getElementById('onbErr').textContent")
    await toggle('onb-step3',1)
    await pg.fill('#onbIn','950000'); await pg.select_option('#onbDay','15'); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(400)
    # v7.66 · spec 6o.3 b (U6): después de lo que te llega, la pregunta de horas (Paso 4 de 4); lo marcado se queda al cambiar el tema
    R['hours_step']=await pg.evaluate("onbStep===5&&document.querySelectorAll('[data-action=onb-hw]').length===4")
    await pg.click('[data-action=onb-hw][data-h="40"]'); await pg.wait_for_timeout(200); await toggle('onb-hours',1)
    R['hours_kept_after_theme']=await pg.evaluate("onbData.hw===40&&document.querySelector('[data-action=onb-hw][data-h=\"40\"]').getAttribute('aria-pressed')==='true'")
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(400)
    R['reveal']=await pg.evaluate("document.querySelector('.onb .big').textContent"); await toggle('onb-reveal',2)
    await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip'); await pg.wait_for_timeout(500)  # v7.24: el recorrido sale solo al entrar
    # v7.34 · los consejos de cada pestaña salen a los 700 ms y, con la máquina lenta, tapaban el botón de tema; aquí no se prueban (los prueba v729test)
    await pg.evaluate("S.tips={debts:true,savings:true,money:true,progress:true};save()")
    # --- every tab, both themes
    for tb in ['today','debts','savings','progress']:
      await pg.evaluate(f"tab='{tb}';render()"); await pg.wait_for_timeout(150); await toggle('tab-'+tb,2)
    # --- wizard, each step, with theme toggles in the middle
    await pg.evaluate("tab='debts';render()"); await pg.click('#wizBanner [data-action=wiz-open]'); await pg.wait_for_timeout(250); await toggle('wiz0',1)
    await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(250)
    await pg.click('#wType [data-v=loan]'); await pg.fill('#wName','Préstamo'); await pg.fill('#wBal','400000'); await pg.check('#wUnk'); await pg.click('#sheet.open [data-action=close]'); await pg.wait_for_timeout(800); await pg.fill('#wMin','30000'); await pg.select_option('#wDue','30'); await pg.fill('#wIns','2000')
    await toggle('wiz1-filled',1)
    R['wiz_form_kept']=await pg.evaluate("[document.getElementById('wName').value,document.getElementById('wBal').value,document.getElementById('wUnk').checked,document.getElementById('wApr').disabled,(document.querySelector('#wType .on')||{}).dataset.v,document.getElementById('wIns').value]")
    await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(250)
    await pg.fill('#wName','Tarjeta'); await pg.fill('#wBal','150000'); await pg.fill('#wApr','40'); await pg.fill('#wMin','15000'); await pg.select_option('#wDue','5')
    await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(250); await pg.fill('#wBudget','90000'); await toggle('wiz2',1)
    R['wiz_budget_kept']=await pg.evaluate("document.getElementById('wBudget').value")
    await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(250); await pg.fill('#wFund','10000'); await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(300)
    await toggle('wiz4',2); await pg.click('.wiz [data-action=wiz-choose]'); await pg.wait_for_timeout(250); await toggle('wiz5',1)
    await pg.click('[data-action=wiz-finish]'); await pg.wait_for_timeout(500)
    # --- reminders file
    R['reminder_button']=await pg.evaluate("tab='today';render();!!document.querySelector('#view .focus-card [data-action=reminders]')||(shMonth(),!!document.querySelector('#sheetBody [data-action=reminders]'))")  # v7.52 · Hoy A: con una deuda el recordatorio es la puerta de la tarjeta del pago; con varias, está en la hoja de la lista
    await pg.evaluate("closeSheet(true)")
    ics=await pg.evaluate("remindersICS()")
    lines=ics.split('\r\n')
    R['ics_events']=ics.count('BEGIN:VEVENT'); R['ics_alarms']=ics.count('BEGIN:VALARM')
    R['ics_balanced']=all(ics.count('BEGIN:'+k)==ics.count('END:'+k) for k in ['VCALENDAR','VEVENT','VALARM'])
    R['ics_max_line_octets']=max(len(l.encode()) for l in lines)
    R['ics_rules']=re.findall(r'RRULE:[^\r]+',ics); R['ics_starts']=re.findall(r'DTSTART:\d+',ics); R['ics_summaries']=re.findall(r'SUMMARY:[^\r]+',ics)
    pass
    R['download_name']='(skipped: opens in Calendar on iPhone)'
    # --- settings: no debug line, honest reset, reset returns to welcome
    await pg.evaluate("shSettings()"); await pg.wait_for_timeout(250)
    R['settings_debug_gone']=await pg.evaluate("!document.getElementById('view').textContent.includes('Textos revisados')")   # spec 6l T4d: Ajustes es una pantalla (#view), no una hoja
    await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=datos] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla datos (fila 45, 6v8.40)');b.click()})()"); await pg.wait_for_timeout(250)  # v7.52 · Ajustes B: «Borrar todo» vive en «Más ›» (sigue siendo hoja)
    R['reset_label']=await pg.evaluate("document.querySelector('#sheet.open [data-action=reset]').textContent")
    await pg.click('#sheet.open [data-action=reset]'); await pg.wait_for_timeout(200); R['reset_confirm']=await pg.evaluate("document.getElementById('confirm').textContent.trim().slice(0,90)")
    await pg.click('#confirmYes'); await pg.wait_for_timeout(400); R['after_reset_welcome']=(await state())['onb']
    await toggle('welcome-after-reset',2)
    await pg.click('[data-action=onb-demo]'); await pg.wait_for_timeout(300); R['demo_ok']=await pg.evaluate("S.onboarded===true&&S.debts.length===3&&!document.body.classList.contains('onb-mode')")
    await pg.reload(); await pg.wait_for_timeout(400); R['demo_survives_reload']=await pg.evaluate("!document.body.classList.contains('onb-mode')&&S.debts.length===3")
    R['toggle_failures']=fails; R['errors']=errs; await b.close(); print(json.dumps(R,ensure_ascii=False,indent=0))
asyncio.run(main())
