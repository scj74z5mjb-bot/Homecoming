import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.23 · spec 6e3: logo a Hoy, «Hola, {name}» como título, orden de Hoy, carrete alineado, chanchito de noche.
import asyncio,json,base64,io
from PIL import Image
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes

# v7.64 · spec 6m.1 g (P18): la tarjeta de horas y su «.runway» se fueron; las horas están en la cajita #hoursCard (6m.1 f 1), con el carrete.
# La fila a alinear ahora es el número (el span del carrete) contra su « h»: los dos en la misma línea del texto, y ningún carrete suelto en la pantalla.
ALINEA="""()=>{const num=document.querySelector('#hoursCard .num'),n=num&&num.querySelector('[data-roll]');if(!n)return {reels:-1,fila:null};
 const r=e=>{const g=document.createRange();g.selectNodeContents(e);const rs=[...g.getClientRects()];return rs[rs.length-1].bottom};
 const h=[...num.childNodes].find(x=>x.nodeType===3&&/h/.test(x.textContent)),g=document.createRange();g.selectNodeContents(h);const hb=[...g.getClientRects()].pop().bottom;
 return {reels:document.querySelectorAll('#view .reel').length,fila:+(r(n)-hb).toFixed(1)};}"""

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,reloj=None,**kw):
      ctx=await b.new_context(viewport={'width':W,'height':844},device_scale_factor=2,locale='es-CR',**kw); pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      if reloj: await pg.clock.install(time=reloj)   # reloj fijo solo donde se pide (los pasos del aguinaldo, spec 6bn.8)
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
    # logo durante el recorrido: spec 6l A (F2) · la capa lo bloquea (antes lo cerraba e iba a Hoy); el recorrido sigue en el mismo paso y la tarjeta se mueve
    await pg.evaluate("startTour()"); await pg.wait_for_timeout(300); await pg.evaluate("tourStep(1)"); await pg.wait_for_timeout(1100)   # spec 6l T5: el viaje entre pasos dura 0,5 s y se enciende con 0,2 s (antes 0,3 s)
    await pg.evaluate("typeof pgTo==='function'?pgTo(0):window.scrollTo(0,0)"); await pg.wait_for_timeout(150)   # spec 6l T5 (SW_QUIETA): con el recorrido abierto la página está fija (candado de T4c); se sube con pgTo
    lg=await pg.evaluate("(()=>{const r=document.querySelector('header [data-action=home]').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
    await pg.mouse.click(lg[0],lg[1]); await pg.wait_for_timeout(350)
    R['logo_blocked_during_tour']=await pg.evaluate("tab==='today'&&tourI===1&&!document.getElementById('tour').hidden&&document.getElementById('tour').classList.contains('nudge')")  # antes logo_ends_tour; spec 6l A (F2): el logo no hace nada durante el recorrido (ronda 1, M1: el nombre decía lo contrario)
    await pg.click('#tourSkip'); await pg.wait_for_timeout(300)
    # título y orden de Hoy
    R['h1_hola_name']=await pg.evaluate("document.querySelector('#view > h1, #view > .cr-franja > h1').textContent")=='Hola, Wilmer'
    R['lead_today_is']=(await pg.evaluate("document.querySelector('#view > p.lead, #view > .cr-franja > p.lead').textContent")).startswith('Hoy es ')
    orden=await pg.evaluate("(function hijos(p){return [...p.children].flatMap(e=>/^cr-(franja|hoja|accesos)$/.test(e.className.split(' ')[0])?hijos(e):[e])})(document.getElementById('view')).map(e=>e.id||e.className.split(' ')[0]||e.tagName)")   # v8: los hijos de la vista sin las cajas que agrega la v8 (franja, hoja, accesos); en la v7 es lo mismo que children
    R['orden']=orden
    def pos(x): return next((i for i,v in enumerate(orden) if x in v),-1)
    # v7.52 · Hoy A (spec 6l A, F4): el pago grande, la puerta de «plata extra», las dos tarjetas chicas; la lista del mes vive en su hoja y «Tus próximos pasos» solo sale cuando falta algo
    # v7.64 · spec 6m.1 a y f: pago, fila de plata extra, las cuatro cajitas juntas en #hoyCajitas (horas, hasta tu día de pago, ahorro, camino, en ese orden); las tarjetas de horas y de «Hasta tu día de pago» ya no son hijas de la vista (6m.1 g)
    cajs=await pg.evaluate("[...document.querySelectorAll('#hoyCajitas > .cajita')].map(e=>e.id)")
    R['cajitas_order']=cajs
    pasos=await pg.evaluate("stepsList().map(x=>x.k)")   # el paso del aguinaldo sale solo del 1 nov al 20 dic (v7.64, P21): en esas fechas es el único que vale
    R['pasos_hoy']=pasos
    pila_ok=await pg.evaluate("!!document.querySelector('#view > .pila > .focus-card, #view > .cr-franja > .pila > .focus-card')")   # v7.91 · spec 6ai: la tarjeta del pago va dentro de .pila
    agui_ok=await pg.evaluate("(()=>{const d=today(),m=d.getMonth();return m===10||(m===11&&d.getDate()<=20)})()")   # solo en las fechas en que el paso del aguinaldo vale
    R['cards_order']=pila_ok and 0<=pos('pila')<pos('extraCard')<pos('hoyCajitas') and pos('payList')==-1 and (pos('stepsCard')==-1 or (pasos==['agui'] and agui_ok and pos('stepsCard')>pos('hoyCajitas'))) and pos('hoursCard')==-1 and pos('untilCard')==-1 and cajs==['hoursCard','untilCard']   # v7.114 · spec 6bq.5b 2 (M2): Hoy con 2 cajitas; «Ahorro de emergencia» y «Se va primero» ya no salen aquí (antes, v7.82 · 6w.7: cuatro, con fundMini y firstMini)
    R['month_list_in_sheet']=await pg.evaluate("(()=>{const n=monthPayments().length;const b=document.querySelector('#view [data-action=month]');if(!b||!b.textContent.includes('Ver los '+n+' pagos del mes'))return false;shMonth();const ok=sheetOpen()&&document.querySelectorAll('#payList .mp-row').length===n&&document.querySelectorAll('#payList .mp-row .mp-open').length===n&&!!document.querySelector('#sheetBody #mpPay')&&!!document.querySelector('#sheetBody [data-action=reminders]');closeSheet(true);return ok})()")
    # ronda 1 del adversario (F4): después de «Ya pagué» con dos pendientes, Hoy sigue mostrando el pago que sigue, su «Ya pagué» y la puerta a la lista
    await pg.evaluate("loadDemo('cards');S.name='Wilmer';S.nameAsked=true;save();tab='today';render()"); await pg.wait_for_timeout(300)
    pend0=await pg.evaluate("monthPayments().filter(x=>!x.paid).map(x=>[x.d.name,Math.round(x.amount)])")
    await pg.click('.focus-card [data-action=pay]'); await pg.wait_for_timeout(400); await pg.click('#sheetBody [data-action=pay-confirm]'); await pg.wait_for_timeout(900)
    tras=await pg.evaluate("({pend:monthPayments().filter(x=>!x.paid).map(x=>[x.d.name,Math.round(x.amount)]),focus:!!document.querySelector('.focus-card'),pay:(document.querySelector('.focus-card [data-action=pay]')||{}).dataset,month:!!document.querySelector('#view [data-action=month]'),name:(document.querySelector('.focus-card .linea')||{}).textContent||''})")
    R['pay_two_pending_before']=len(pend0)>=2   # hoytest no fija el reloj: con «Tarjeta cara» quedan al menos dos pendientes cualquier día del mes (los pagos del ejemplo tienen fecha fija y los vencidos siguen pendientes; verificado al 30/9 y al 29/10)
    R['after_pay_focus_shows_next']=tras['focus'] and bool(tras['pay']) and len(tras['pend'])==len(pend0)-1 and int(tras['pay'].get('amount',-1))==tras['pend'][0][1] and tras['name'].startswith(tras['pend'][0][0]) and tras['month']
    await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(200); await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(200)
    R['after_pay_tab_back_still_next']=await pg.evaluate("!!document.querySelector('.focus-card [data-action=pay]')&&!!document.querySelector('#view [data-action=month]')")
    await pg.evaluate("S=sample();S.onboarded=true;S.name='Wilmer';save();tab='today';render()"); await pg.wait_for_timeout(200)
    await pg.evaluate("S.name='';render()"); await pg.wait_for_timeout(200)
    R['h1_hola_sin_nombre']=await pg.evaluate("document.querySelector('#view > h1, #view > .cr-franja > h1').textContent")=='Hola'
    await pg.evaluate("S.lang='en';S.name='Wilmer';render()"); await pg.wait_for_timeout(200)
    R['h1_english']=await pg.evaluate("document.querySelector('#view > h1, #view > .cr-franja > h1').textContent")=='Hi, Wilmer'
    # logo en Armá tu plan: spec 6l N (Wilmer, 3 oct) · vuelve a Hoy y lo que llevabas queda para seguir al reabrir
    await pg.evaluate("S.lang='es';wizOpen()"); await pg.wait_for_timeout(300)
    await pg.click('header [data-action=home]'); await pg.wait_for_timeout(300)
    R['logo_wizard_to_today']=await pg.evaluate("!wiz&&tab==='today'&&!!localStorage.getItem(KEY+'.wizPausa')")
    R['errors_1']=errs; await ctx.close()
    # carrete alineado con la «h», claro y oscuro
    for t in ('light','dark'):
      ctx,pg,errs=await nueva(color_scheme=t)
      await pg.evaluate("S=sample();S.onboarded=true;save();tab='today';render()"); await pg.wait_for_timeout(250)
      R[f'reel_rolling_{t}']=await pg.evaluate("document.querySelectorAll('#hoursCard .reel').length")>0   # v7.64 · la prueba ve el carrete mientras rueda (si no, «sin carretes» al final no probaría nada)
      await pg.wait_for_timeout(2550)
      d=await pg.evaluate(ALINEA); R[f'reel_{t}']=d
      R[f'reel_aligned_{t}']=d['reels']==0 and d['fila'] is not None and abs(d['fila'])<=0.5  # v7.24: el carrete vuelve a texto y la fila se alinea por la línea del texto
      R[f'errors_{t}']=errs; await ctx.close()
    # v7.24 · gastos básicos: hoja propia, no Ajustes completo
    ctx,pg,errs=await nueva()
    await pg.evaluate("S=sample();S.onboarded=true;S.toured=true;S.essentials=0;save();tab='today';render()"); await pg.wait_for_timeout(400)
    await pg.click('#untilCard[data-action=ess]'); await pg.wait_for_timeout(400)   # v7.64 · la cajita es el botón (6m.2 a)
    R['ess_sheet_short']=await pg.evaluate("!!document.getElementById('eEss')&&!document.getElementById('sSal')&&document.querySelector('#sheet h3').textContent==='Lo básico'")
    await pg.fill('#eEss','350000'); await pg.press('#eEss','Enter'); await pg.wait_for_timeout(400)
    R['ess_saved']=await pg.evaluate("S.essentials")==350000 and not await pg.evaluate("document.getElementById('sheet').classList.contains('open')")
    await pg.evaluate("S.essentials=0;save();render()"); await pg.wait_for_timeout(200)
    # v7.114 · spec 6bn.8 b (Wilmer «q», 11 nov 14:30:34Z; reemplaza a 6bn.8): del 1 nov al 20 dic, sin el aguinaldo de este año, el paso del aguinaldo va después de los
    # urgentes («no cubre», «Armá tu plan») y antes de los demás. Aquí no hay paso urgente (plan armado, pago que cubre), así que se ve como 6bn.8: el del aguinaldo
    # primero y solo; el de lo básico sigue en la lista, con su hoja, pero no se ve. Con el reloj real (esta parte no lo fija) se mide eso en esas fechas y, con el aguinaldo ya guardado, el paso de lo básico como siempre.
    ESS_PASO="!!document.querySelector('#stepsCard [data-action=ess]')&&!document.querySelector('#stepsCard [data-action=settings]')"
    AGUI_1RO="(()=>{const L=stepsList(),v=[...document.querySelectorAll('#stepsCard .step-row')].map(e=>e.dataset.step);return L.length>=2&&L[0].k==='agui'&&L[1].k==='ess'&&L[1].a==='data-action=\"ess\"'&&v.length===1&&v[0]==='agui'&&!!document.querySelector('#stepsCard [data-action=agui-step]')&&!document.querySelector('#stepsCard [data-action=settings]')})()"
    FECHAS_AGUI="(()=>{const d=today(),m=d.getMonth();return m===10||(m===11&&d.getDate()<=20)})()"
    GUARDA_AGUI="S.aguinaldo=500000;S.aguiYear=today().getFullYear();save();render()"
    if await pg.evaluate(FECHAS_AGUI):
      R['agui_step_first_real_clock']=await pg.evaluate(AGUI_1RO)
      await pg.evaluate(GUARDA_AGUI); await pg.wait_for_timeout(200)
    R['ess_step_uses_sheet']=await pg.evaluate(ESS_PASO)
    R['steps_after_cards_one_step']=await pg.evaluate("(()=>{const ids=(function hijos(p){return [...p.children].flatMap(e=>/^cr-(franja|hoja|accesos)$/.test(e.className.split(' ')[0])?hijos(e):[e])})(document.getElementById('view')).map(e=>e.id);return ids.indexOf('hoyCajitas')<ids.indexOf('stepsCard')&&document.querySelectorAll('#stepsCard .step').length===1})()")  # v7.52 · Hoy A: un paso, después de las tarjetas chicas
    # sin lo básico, «Hasta que te paguen» dice lo mismo que Tu plata («Anotá lo básico para ver cuánto te queda.») y su puerta abre la hoja de lo básico
    hoy_ess=await pg.evaluate("document.querySelector('#untilCard .sub').textContent")
    await pg.evaluate("tab='savings';render()"); await pg.wait_for_timeout(200)
    plata_ess=await pg.evaluate("document.querySelector('#moneyCard .body').textContent")
    await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(200)
    await pg.click('#untilCard'); await pg.wait_for_timeout(400)
    R['until_no_ess_same_as_tu_plata']={'hoy':hoy_ess,'plata':plata_ess}
    R['until_no_ess_ok']=hoy_ess==plata_ess=='Anotá lo básico para ver cuánto te queda.' and await pg.evaluate("!!document.getElementById('eEss')")
    R['errors_ess']=errs; await ctx.close()
    # v7.114 · spec 6bn.8 b, con reloj fijo (no depende del día en que se corra): fuera de las fechas (15 oct y 21 dic) el paso que se ve es el de lo básico, con su hoja;
    # dentro (1 nov, 11 nov y 20 dic), sin paso urgente, va primero el del aguinaldo y el de lo básico sigue segundo en la lista; con el aguinaldo de este año guardado,
    # vuelve el de lo básico. Y con un paso urgente (un pago que no cubre los intereses: ₡10,000,000 al 20 % con ₡50,000 al mes): dentro de las fechas Hoy pinta dos pasos,
    # 01 el urgente y 02 el del aguinaldo, y el de lo básico queda tercero en la lista; fuera, el urgente solo (urgent_then_agui_*; con 6bn.8 se veía solo el del aguinaldo)
    URGENTE="S.debts=[{id:'u',name:'Todas mis deudas',type:'loan',balance:10000000,apr:20,min:50000,due:15,ins:0}];S.budget=50000;S.payments=[];save();render()"
    VISTO_Q="(()=>({lista:stepsList().map(x=>x.k).slice(0,3).join(),pinta:[...document.querySelectorAll('#stepsCard .step-row')].map(e=>e.dataset.step).join(),nums:[...document.querySelectorAll('#stepsCard .step-row .n')].map(e=>e.textContent.trim()).join(),ess:[...document.querySelectorAll('#stepsCard [data-action=ess]')].length}))()"
    for dia,dentro in (('2026-10-15',False),('2026-11-01',True),('2026-11-11',True),('2026-12-20',True),('2026-12-21',False)):
      ctx,pg,errs=await nueva(reloj=dia+'T10:00:00-06:00')
      await pg.evaluate("S=sample();S.onboarded=true;S.toured=true;S.essentials=0;save();tab='today';render()"); await pg.wait_for_timeout(300)
      R[f'clock_{dia}']=await pg.evaluate("(()=>{const d=today();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')})()")==dia
      if dentro:
        R[f'agui_step_first_{dia}']=await pg.evaluate(AGUI_1RO)
        await pg.evaluate(GUARDA_AGUI); await pg.wait_for_timeout(200)
        R[f'ess_step_uses_sheet_{dia}_agui_saved']=await pg.evaluate(ESS_PASO) and await pg.evaluate("stepsList().map(x=>x.k).join()")=='ess'
      else:
        R[f'ess_step_uses_sheet_{dia}']=await pg.evaluate(ESS_PASO) and await pg.evaluate("stepsList().map(x=>x.k).join()")=='ess'
      await pg.evaluate("S=sample();S.onboarded=true;S.toured=true;S.essentials=0;save();tab='today';render()"); await pg.wait_for_timeout(200)
      await pg.evaluate(URGENTE); await pg.wait_for_timeout(300)
      vq=await pg.evaluate(VISTO_Q); R[f'info_urgent_{dia}']=vq
      R[f'urgent_then_agui_{dia}']=vq=={'lista':'under,agui,ess','pinta':'under,agui','nums':'01,02','ess':0} if dentro else (vq['pinta']=='under' and vq['nums']=='01' and vq['lista'].startswith('under,ess') and 'agui' not in vq['lista'])
      R[f'errors_agui_{dia}']=errs; await ctx.close()
    # v7.24 · editar una deuda ya anotada en Armá tu plan
    ctx,pg,errs=await nueva()
    await pg.evaluate("S=sample();S.onboarded=true;S.toured=true;save();tab='today';render();wizOpen()"); await pg.wait_for_timeout(300)
    await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(350)
    R['wiz_edit_hint']=await pg.evaluate("document.querySelector('.wz-list').textContent.includes('Tocá una para editarla.')")
    n0=await pg.evaluate("wiz.debts.length")
    await pg.click('.wz-item:nth-child(3) [data-action=wiz-edit]'); await pg.wait_for_timeout(350)
    R['wiz_edit_title']=await pg.evaluate("document.querySelector('.onb-q').textContent")=='Editá esta deuda'
    R['wiz_edit_filled']=await pg.evaluate("$('wName').value===wiz.debts[1].name&&num('wBal')===wiz.debts[1].balance&&num('wMin')===wiz.debts[1].min")
    R['wiz_edit_type_ins']=await pg.evaluate("(wiz.debts[1].type==='loan')===(getComputedStyle($('wInsWrap')).display!=='none')")
    R['wiz_edit_buttons']=await pg.evaluate("!!document.querySelector('[data-action=wiz-cancel-edit]')&&!document.querySelector('.wiz [data-action=wiz-next]')")
    await pg.fill('#wBal','777000'); await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(350)
    R['wiz_edit_saved']=await pg.evaluate("wiz.debts[1].balance")==777000 and await pg.evaluate("wiz.debts.length")==n0 and await pg.evaluate("wiz.edit")is None
    await pg.click('.wz-item:nth-child(2) [data-action=wiz-edit]'); await pg.wait_for_timeout(300); await pg.fill('#wBal','1'); await pg.click('[data-action=wiz-cancel-edit]'); await pg.wait_for_timeout(300)
    R['wiz_cancel_keeps']=await pg.evaluate("wiz.debts[0].balance")!=1 and await pg.evaluate("wiz.edit") is None and await pg.evaluate("!!document.querySelector('.wiz [data-action=wiz-next]')")
    R['errors_wiz']=errs; await ctx.close()
    # v7.24 · recorrido: sale solo al entrar por primera vez, una sola vez; avisos arriba; tarjeta completa
    ctx,pg,errs=await nueva()
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300); await pg.click('[data-action=onb-skip]'); await pg.wait_for_timeout(300)  # spec 6l N: pantalla del nombre, Saltar
    for v in ('3500000','180000','950000'):
      await pg.fill('#onbIn',v); await pg.select_option('#onbDay', '15') if await pg.locator('#onbDay').count() else None; await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)
    await pg.click('[data-action=onb-h-skip]'); await pg.wait_for_timeout(300)   # v7.66 · spec 6o.3 (U6): la pregunta de horas; «No sé» = 40 h (173 al mes, como antes)
    if await pg.evaluate("onbStep===5"): await pg.click('[data-action=onb-h-skip]'); await pg.wait_for_timeout(300)   # U6 5d: con el aviso «por hora», «No sé» otra vez pasa
    await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(500)
    R['tour_auto_on_enter']=await pg.evaluate("!document.getElementById('tour').hidden&&tourI===0")
    await pg.evaluate("toast('prueba')"); await pg.wait_for_timeout(350)
    R['toast_waits_during_tour']=await pg.evaluate("!document.getElementById('toast').classList.contains('on')&&toastLater.some(x=>x[0]==='prueba')")  # v7.29: los avisos esperan; spec 6at.1: toastLater guarda pares [texto, esDeLogro]
    await pg.click('#tourNext'); await pg.wait_for_timeout(900)
    R['tour_card_visible']=await pg.evaluate("(()=>{const h=document.getElementById('tourHole'),e=tourEl(),c=document.getElementById('tour').getBoundingClientRect(),tb=document.querySelector('.tabs').getBoundingClientRect();if(h.hidden||!e)return false;const r=e.getBoundingClientRect();return r.top>=-2&&r.bottom<=innerHeight&&c.bottom<=tb.top+1&&(c.bottom<=r.top+2||c.top>=r.bottom-2)})()")  # v7.29: lo iluminado se ve, la tarjeta no lo tapa ni tapa las pestañas
    await pg.click('#tourSkip'); await pg.wait_for_timeout(300)
    R['tour_marked_seen']=await pg.evaluate("S.toured===true")
    await pg.reload(); await pg.wait_for_timeout(500)
    R['tour_not_again']=await pg.evaluate("document.getElementById('tour').hidden")
    R['errors_tour']=errs; await ctx.close()
    ctx,pg,errs=await nueva()
    await pg.click('[data-action=onb-demo]'); await pg.wait_for_timeout(500)
    R['tour_auto_on_demo']=await pg.evaluate("!document.getElementById('tour').hidden")
    await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(300)
    R['wizard_closes_tour']=await pg.evaluate("document.getElementById('tour').hidden")
    R['errors_demo']=errs; await ctx.close()
    # spec 6l A (F3): «Día de pago» se queda donde habla de la persona: el recorrido en «Hasta que te paguen» (con y sin lo básico) dice «tu día de pago»; el campo de Ajustes, «Día de pago»
    ctx,pg,errs=await nueva()
    await pg.click('[data-action=onb-demo]'); await pg.wait_for_timeout(500)
    R['tour_until_says_payday']=await pg.evaluate("""(()=>{const f=()=>{for(let i=0;i<8&&tourI>=0;i++){if(tourL[tourI].t==='ct_today3_t')return $('tourB').textContent;tourStep(1);}return ''};
      const a=f();endTour();S.essentials=0;save();startTour('today');const b=f();endTour();
      return a.includes('cálculo')&&a.includes('lo que te llega, menos lo que sale')&&b.includes('Anotá lo básico')&&b.includes('hasta tu día de pago')&&I18N.en.ct_today3_b.includes('what comes in, minus what goes out')&&I18N.en.ct_today3n_b.includes('until your payday')})()""")
    # K344: ct_today3_b con el texto de 6v8.73 (Wil 24 nov 17:12:30Z, «Cambiar cuatro»); ct_today3n_b no cambia (6v8.73 punto 2)
    await pg.evaluate("tab='today';render()"); await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(350)
    R['settings_says_your_payday']=await pg.evaluate("document.querySelector('#view .door[data-k=pay] .dl').textContent")=='Día de pago' and await pg.evaluate("I18N.en.f_payday")=='Payday'  # ronda 2 (N4): la etiqueta va sin «Tu», como sus vecinas y como la escribe el spec 6l B4b («Día de pago › 15»)
    # cierre (M1 del adversario de Hoy A): con una sola deuda, «Recordármelo en el calendario ›» toma el lugar de la puerta a la lista (pendiente, o con su pago del mes
    # anotado y saldo); si esa única deuda ya quedó en ₡0, la tarjeta dice «Todo lo de este mes está pagado» sin la puerta (el .ics saldría vacío)
    await pg.evaluate("closeSheet(true);S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};S.name='Wilmer';S.nameAsked=true;S.debts=[S.debts[2]];S.debts[0].apr=0;S.budget=S.debts[0].min;S.payments=[];save();tab='today';render()"); await pg.wait_for_timeout(250)
    UNA="(b=>{const d=S.debts[0];d.balance=b;S.payments=b===150000?[]:[{id:'pu',debt:d.id,date:localISO(),total:d.min,interest:0,ins:0}]; /* v7.59 (P6 a): el pago completa el del mes (antes bastaba cualquier pago); con ₡150,000 de ₡215,000 la fila queda pendiente por lo que falta */save();render();return [(document.querySelector('.focus-card .focus-title')||{}).textContent||'',[...document.querySelectorAll('.focus-card .door')].map(x=>x.dataset.action)];})"
    una={k:await pg.evaluate(UNA+f"({b})") for k,b in (('pendiente',150000),('pagada_con_saldo',132000),('en_cero',0))}
    R['one_debt_reminder_door']=una
    R['one_debt_zero_no_reminder']=una['pendiente'][1]==['reminders'] and una['pagada_con_saldo']==['Todo lo de este mes está pagado',['reminders']] and una['en_cero']==['Todo lo de este mes está pagado',[]]
    R['errors_payday']=errs; await ctx.close()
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
