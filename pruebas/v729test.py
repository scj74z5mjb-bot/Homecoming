import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.29 · spec 6e8: volver a donde estabas, «Cambiar» al campo exacto, una sola hoja por deuda y arreglos (usa assert). Reloj fijo en hora de Costa Rica.
import asyncio,json
from playwright.async_api import async_playwright

HOY='2026-09-28T10:00:00-06:00'
ST="(()=>({tab,sheet:sheetOpen(),stack:SH.length,cur:SHCUR&&SHCUR.k,h:NAV.h,body:document.getElementById('sheetBody').innerText.slice(0,80)}))()"

# v7.111 · spec 6cb, 2: #jarHero ya no tiene el dibujo del tarrito; el mismo jarArt sale en el aviso de logro (6cb.1). Si #jarHero no lo tiene, se dibuja
# en una caja aparte dentro de #view (mismos estilos y tema) y se mide igual (como en v725test y v727test)
JARM="""(async(f)=>{let h=document.getElementById('jarHero');if(!h||!h.querySelector('.jar-r')){h=document.createElement('div');h.innerHTML='<div class="jar-r"></div>';(document.getElementById('view')||document.body).appendChild(h);}h.querySelector('.jar-r').outerHTML=jarArt(f);const b=h.querySelector('.jar-r .jar-body');await b.decode();const c=document.createElement('canvas');c.width=b.naturalWidth;c.height=b.naturalHeight;const x=c.getContext('2d');x.drawImage(b,0,0);const d=x.getImageData(0,0,c.width,c.height).data;let dark=0,cream=0,apr=0;for(let i=0;i<d.length;i+=4){if(d[i+3]<200)continue;const r=d[i],g=d[i+1],bb=d[i+2];if(r+g+bb<200)dark++;else if(r>235&&g>228&&bb>215)cream++;else if(r>225&&g>150&&g<200&&bb<150)apr++;}return {p:b.complete&&b.naturalWidth>0,dark,cream,apr,lid:!!h.querySelector('.jar-r .jar-lid'),lv:+h.querySelector('.jar-r').dataset.lv}})"""  # v7.41: cuenta píxeles del nivel del tarrito
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,tema='light',H=844):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR',timezone_id='America/Costa_Rica',color_scheme=tema)
      pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.clock.set_fixed_time(HOY); await pg.goto(APP); await pg.wait_for_timeout(300)
      await pg.evaluate("loadDemo('base');S.toured=true;S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='today';render()"); await pg.wait_for_timeout(300)
      return ctx,pg,errs
    async def st(pg): return await pg.evaluate(ST)
    async def w(pg,ms=350): await pg.wait_for_timeout(ms)

    # 1) spec 6l T6 opción A: el recibo («Hasta que te paguen» con «Cambiar» en cada fila, shUntil) se quitó; sus casos (income_focuses_salary,
    #    settings/ess/budget_save_returns_to_receipt, fund_focuses_fund, close_child_returns_parent, back_closes_receipt, receipt_texts) salen.
    #    «Ver de dónde sale ›» lleva a «Tu mes», y desde ahí «Te llega al mes» abre su campo
    ctx,pg,errs=await nueva()
    await pg.click('#untilCard'); await w(pg,900)   # v7.64 · 6m.2 a: la cajita «Hasta tu día de pago» es el botón y lleva a «Tu mes» (6m.1 f 2)
    R['door_goes_to_tu_mes']=await pg.evaluate("tab==='savings'&&!sheetOpen()&&!!document.getElementById('payOrder')")
    await pg.click('#payOrder [data-f=sSal]'); await w(pg,500)
    # v7.66 · spec 6o.2 a, b: «Te llega al mes» abre la hoja con las tres cajitas; «Cambiar» abre los campos con el foco en el monto;
    #   «Guardar» vuelve a las cajitas (no cierra) y «Atrás» de las cajitas cierra. Antes: el campo directo y «Guardar» cerraba
    R['income_opens_cajitas']=await pg.evaluate("!!document.querySelector('#sheet #ingRows')&&!document.querySelector('#sheet #sSal')")   # v7.101 · spec 6ba.9 1 d: la hoja abre con filas (#ingRows), ya no con cajitas (#ingCajitas)
    await pg.click('#sheet [data-action=ing-edit]'); await w(pg,500)
    R['income_focuses_salary']=await pg.evaluate("document.activeElement&&document.activeElement.id")=='sSal'
    await pg.click('[data-action=ing-save]'); await w(pg)
    R['settings_save_back_to_cajitas']=await pg.evaluate("sheetOpen()&&!!document.querySelector('#sheet #ingRows')")   # v7.101 · spec 6ba.9 1 d: «Guardar» vuelve a las filas
    await pg.click('#sheet [data-action=sheet-back]'); await w(pg)
    R['settings_save_closes']=not (await st(pg))['sheet']
    R['errors_receipt']=errs; await ctx.close()

    # 2) una sola hoja por deuda, desde todas partes, con «Cambiar» que vuelve
    ctx,pg,errs=await nueva()
    await pg.evaluate("tab='debts';render()"); await w(pg)
    # v7.114 · spec 6bq.5b 1 (M1): en la lista cada fila va dentro de .sw-row, que lleva data-id para deslizar y no se toca (sin data-action): solo cuentan los que tienen acción
    acts=await pg.evaluate("[...document.querySelectorAll('#view [data-id][data-action]')].filter(e=>S.debts.some(d=>d.id===e.dataset.id)).map(e=>e.dataset.action)")
    R['debt_taps_all_dhist']=len(acts)>0 and all(a in ('dhist','pay') for a in acts)
    await pg.click('#view #dList .row-btn[data-action=dhist] >> nth=0'); await w(pg)   # v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» solo en lista, la fila abre la hoja de la deuda (antes, v7.64 · 6m.4 c: la tarjeta del carrusel, .dcar-card)
    body=(await pg.inner_text('#sheetBody')).lower()
    R['debt_view_has_data']=all(x.lower() in body for x in ('Sus datos','Saldo','Tasa al año','Pago mínimo','Día que toca pagar','Historial de pagos'))  # spec 6l A (F3 · G0): para la deuda, «Día que toca pagar»   # v7.65 · spec 6n.9 d: sin el rótulo «Tu deuda» (dv_eb se quitó)
    await pg.evaluate("closeSheet(true);dList=true;render(true)"); await w(pg)
    await pg.click('#view .row-btn[data-action=dhist] >> nth=0'); await w(pg)
    R['list_row_opens_same_debt_view']=await pg.evaluate("SHCUR&&SHCUR.k.startsWith('hist:')&&!!document.querySelector('#sheetBody .dv')&&SH.length===0")
    await pg.evaluate("closeSheet(true);render(true)"); await w(pg)   # v7.114 · spec 6bq.5b 1: ya no se vuelve al carrusel (antes: dList=false)
    R['debts_list_only_6bq5b']=await pg.evaluate("!!document.querySelector('#view #dList')&&!document.querySelector('#view .dcar-card')")   # v7.114 · spec 6bq.5b 1: solo la lista
    await pg.click('#view #dList .row-btn[data-action=dhist] >> nth=0'); await w(pg)   # v7.114 · spec 6bq.5b 1 (antes .dcar-card)
    await pg.click('#sheetBody .dv .rc-edit'); await w(pg)
    R['change_opens_form']=await pg.evaluate("!!document.querySelector('#sheetBody #dBal')")
    await pg.fill('#dBal','600000'); await pg.click('[data-action=debt-save]'); await w(pg)
    s=await st(pg); R['form_save_returns_to_debt']=s['cur'] and s['cur'].startswith('hist:') and '600,000' in await pg.inner_text('#sheetBody')
    await pg.evaluate("closeSheet(true)"); await w(pg)
    await pg.click('#totalCard .door'); await w(pg)
    await pg.click('#sheetBody .row-btn >> nth=0'); await w(pg)
    s=await st(pg); R['total_row_opens_debt_view']=s['cur'].startswith('hist:') and s['stack']==1
    await pg.go_back(); await w(pg)
    R['back_returns_to_total']=(await st(pg))['cur']=='total'
    await pg.evaluate("closeSheet(true)"); await w(pg)
    await pg.click('#splitCard .wz-tap:visible, #view .rc-ruta [data-action=dhist]:visible >> nth=0'); await w(pg)   # v7.64 · 6m.4 g: las filas del reparto están en su propia tarjeta; v8 (spec 6v8.1 fila 31): van en las paradas del camino, que abren la misma hoja
    R['plan_row_opens_debt_view']=(await st(pg))['cur'].startswith('hist:')
    await pg.evaluate("document.querySelector('.tabs [data-tab=today]').click()"); await w(pg)
    R['tab_closes_all']=not (await st(pg))['sheet'] and (await st(pg))['stack']==0
    R['errors_debt']=errs; await ctx.close()

    # 3) arreglos visuales y textos
    ctx,pg,errs=await nueva(1000,'dark',850)
    await pg.evaluate("startTour()"); await w(pg,700)
    R['tour_no_giant_art']=await pg.evaluate("!document.querySelector('#tourArt img,#tourArt svg')&&[...document.querySelectorAll('img')].every(i=>{const r=i.getBoundingClientRect();return r.width<=innerWidth})")
    await pg.evaluate("endTour();tab='debts';render();shTotal()"); await w(pg)
    R['ring_say_left']=await pg.evaluate("getComputedStyle(document.querySelector('.ring-say')).textAlign")in('start','left')
    await pg.evaluate("closeSheet(true);tab='progress';render()"); await w(pg,600)
    fills=[(await pg.evaluate(JARM+f"({f})"))['apr'] for f in (0,.25,.5,.75,1)]  # v7.36: se llena moneda por moneda, sin retroceder
    R['jar_fills_up']=all(a<b for a,b in zip(fills,fills[1:]))
    lvs=await pg.evaluate("[...Array(21).keys()].map(i=>jarLevel(i/20))")  # v7.41: niveles que suben, lleno solo al 100 %
    R['jar_levels_monotonic']=all(a<=b for a,b in zip(lvs,lvs[1:])) and lvs[-1]==await pg.evaluate("JAR_LV.length-1") and lvs[-2]<lvs[-1] and lvs[0]==0
    R['jar_levels_all_used']=len(set(lvs))==await pg.evaluate("JAR_LV.length")
    es=await pg.evaluate("[I18N.es.wz4_sug_h,I18N.es.wz4_why_snow,I18N.es.wz4_why_aval,I18N.es.wz5_first].join(' | ')")  # Camino C (spec 6l): la app sugiere, no ordena ni recomienda
    R['rec_says_pagar']='Te sugiero empezar por' in es and 'la más pequeña' in es.lower() and 'la más cara' in es.lower() and 'recomend' not in es.lower()  # v7.35 and '{next}' in es
    R['errors_visual']=errs; await ctx.close()

    # 4) paso 5 de Armá tu plan nombra la deuda que sigue
    ctx,pg,errs=await nueva()
    await pg.evaluate("loadDemo('cards');save();tab='debts';render();wizOpen();wiz.method=S.method;wiz.step=5;render()"); await w(pg,500)
    t5=await pg.inner_text('.wiz')
    nxt=await pg.evaluate("(()=>{const R=simulate(wiz.debts,wiz.budget,wiz.method),f=firstToFall(wiz.debts,R,wiz.method);return rank(wiz.debts,wiz.method).map(i=>wiz.debts[i]).find(o=>o!==f&&!(R.payoff[o.id]<=R.payoff[f.id])).name})()")
    R['step5_names_next']=f'pasan a {nxt}' in t5
    R['errors_step5']=errs; await ctx.close()
    # 5) tanda 2 (spec 6e8 B): gastos del año, stickers que faltan, ¿Y si…?, ahorro por escalones, monedas, ejemplo nuevo, frases, cohesión
    ctx,pg,errs=await nueva()
    await pg.evaluate("S.yearly=[{id:'y1',name:'Útiles',amount:120000,month:2},{id:'y2',name:'Marchamo',amount:210000,month:12}];save();tab='savings';render()"); await w(pg)
    ym0=await pg.evaluate("yearlyMonthly()"); fc0=await pg.evaluate("freeCash()")
    # K345 (2 dic): en la v8 el bloque de «Gastos del año» con «Ver los {n} gastos del año ›» (#yrSee) sale de Tu plata (6v8.1 fila 35, votos del 14 nov);
    # se llega a la misma lista (shYrList) por la fila «Gastos del año» de «Tu mes» (v8/js/52-tu-plata.js). Antes de la v8, por #yrSee
    await pg.locator('#yrSee:visible, #view [data-scroll=yearlyCard]:visible').first.click(); await w(pg); await pg.click('#sheet .row-btn[data-id=y1]'); await w(pg)   # v7.82 · spec 6w.7: las filas de los gastos del año, en su pantalla («Ver los {n} gastos del año ›»)
    body=await pg.inner_text('#sheetBody')
    R['yearly_view']=all(x.lower() in body.lower() for x in ('Gasto del año','Sus datos','Monto','¿Cada cuánto?','Apartá al mes','Ya lo pagué')) and 'faltan 5 meses' in body
    await pg.click('#sheetBody .yv-h .rc-edit'); await w(pg)   # v7.64 · 6m.2 d: en la hoja del gasto del año «Sus datos» son cajitas 2 × 2 (#yvCajitas) y «Cambiar» queda en su encabezado (.yv-h)
    await pg.click('#yRep button[data-v="1"]'); await pg.click('[data-action=yearly-save]'); await w(pg)
    R['yearly_form_returns']=(await st(pg))['cur']=='yv:y1'
    await pg.click('[data-action=yearly-paid]'); await w(pg)
    ym1=await pg.evaluate("yearlyMonthly()"); fc1=await pg.evaluate("freeCash()")
    R['yearly_once_paid_stops_counting']=ym1==ym0-10000 and fc1==fc0+10000 and 'Pagado ✓' in await pg.inner_text('#sheetBody')
    await pg.click('[data-action=yearly-unpaid]'); await w(pg)
    R['yearly_undo']=await pg.evaluate("yearlyMonthly()")==ym0
    # K345 (2 dic): los logros salen de la beta (6v8.85, Wil 25 nov 14:50:17Z «Quitarlos de la beta»); su capa dice que las pruebas que miden el
    # álbum prenden window.__v8Logros = true, y así este caso sigue midiendo el álbum como antes
    await pg.evaluate("closeSheet(true);window.__v8Logros=true;tab='progress';render()"); await w(pg,500)
    await pg.click('#view #stkCard [data-action=album]'); await w(pg); await pg.click('#sheetBody .ach-slot:not(.on) >> nth=0'); await w(pg)   # v7.82 · spec 6w.8 (P054): la tira salió; las cajitas vacías están en el álbum («Tus logros ›»)
    R['empty_sticker_opens']=await pg.evaluate("sheetOpen()&&!!document.querySelector('#sheetBody .slot-big')")
    await pg.evaluate("closeSheet(true);window.__v8Logros=false;tab='debts';render();shWhatIf('extra')"); await w(pg)   # K345: los logros otra vez fuera, como en la beta
    inp=await pg.evaluate("document.querySelector('#sheetBody input').id")
    await pg.fill('#'+inp,'1000000'); await pg.dispatch_event('#'+inp,'input'); await w(pg,250)
    wi=await pg.inner_text('#sheetBody')
    need=await pg.evaluate("(()=>{const d=S.debts[0],x=monthPayments().find(y=>y.d.id===d.id);return money(x&&x.paid?Math.ceil(d.balance):Math.ceil(d.balance+Math.round(d.balance*d.apr/1200)+(d.ins||0)-(x?x.amount:0)))})()")  # v7.29 E: ya pagada este mes → su saldo
    import re as _re   # v7.96 · para la búsqueda de abajo (aquí todavía no se había importado)
    R['whatif_spill']='Tarjeta queda en cero' in wi and 'van a Préstamo del banco' in wi and bool(_re.search('una vez por deuda: '+_re.escape(need)+r' a Tarjeta(?=[.,;]|\s+y\s|\s*$)',wi))   # v7.96 · spec 6as: la d1 del ejemplo es «Tarjeta»; termina ahí (no «Tarjeta BAC» ni «Tarjeta Uno»)   # v7.65 · 6n.11 (T5): wi_c_paid1_next sin «Con ₡X»; el monto va en la instrucción
    await pg.fill('#'+inp,'100000'); await pg.dispatch_event('#'+inp,'input'); await w(pg,250)
    R['whatif_small_says_interest']='Menos intereses' in await pg.inner_text('#sheetBody')   # v7.65 · 6n.11: la cajita «Menos intereses»  # spec 6l A (F3): «Pagás {interest} menos de intereses», en plata y sin horas
    await pg.evaluate("closeSheet(true);S.fund.balance=0;S.essentials=520000;save();tab='progress';render()"); await w(pg)   # v7.82 · spec 6w.7: «Siguiente paso» del ahorro pasó a Progreso
    # v7.64 · L32 4b-a: el escalón sigue va en la cajita «Siguiente paso» (con el monto redondeado hacia arriba: 520,000 × 12 ÷ 52 = ₡120,000); el nombre del escalón está en el título de su hoja
    cj=await pg.inner_text('#savNext'); await pg.click('#savNext'); await w(pg)
    R['fund_first_step_week']='Siguiente paso' in cj and '₡120,000' in cj and 'Primer paso: una semana' in await pg.inner_text('#sheetBody h3')
    await pg.evaluate("closeSheet(true)"); await w(pg)
    await pg.evaluate("S.fund.balance=130000;save();render()"); await w(pg)
    cj=await pg.inner_text('#savNext'); await pg.click('#savNext'); await w(pg)
    # v7.111 · spec 6cb.2 (Y2): la fila fina dice «Siguiente paso · faltan ₡X ›», lo que falta (520,000 − 130,000 = ₡390,000), no la meta; la meta
    # sigue en la hoja. Antes la cajita decía ₡520,000
    R['info_fund_next_step_month']=cj
    R['fund_next_step_month']='Siguiente paso' in cj and '₡390,000' in cj and '₡520,000' not in cj and 'Siguiente paso: un mes' in await pg.inner_text('#sheetBody h3')
    await pg.evaluate("closeSheet(true)"); await w(pg)
    coin=await pg.evaluate("burstCoin(0)")
    R['burst_coins_are_jar_coins']=await pg.evaluate("WEBP.coin.day") in coin and '¢' in coin and '₡' not in coin  # v7.38: la moneda sola de otro agente con ¢ encima (v7.31: ¢ solo en estas monedas)
    sp=await pg.evaluate("(()=>{loadDemo('split');const A=simulate(S.debts,S.budget,'avalanche'),Sn=simulate(S.debts,S.budget,'snowball');return [firstToFall(S.debts,Sn,'snowball').name,firstToFall(S.debts,A,'avalanche').name]})()")
    R['split_first_differs']=sp[0]!=sp[1]
    await pg.evaluate("save();tab='debts';render()"); await w(pg)
    # v7.61 (spec cierre de v7.60, punto 9): «La primera en quedar en cero: si pagás primero la más pequeña…» (cmp_first) se fue de Tu plan. Con dos órdenes que sí dan un plan distinto (este ejemplo: ₡66,703 menos de intereses con la más cara)
    # Tu plan sigue mostrando «Cuál va primero», sus dos botones, el ahorro y «¿Por qué este orden?», y ya no dice cuál queda en cero primero con cada camino
    vt=await pg.inner_text('#view'); ah=await pg.evaluate("(()=>{const A=simulate(S.debts,S.budget,'avalanche'),Sn=simulate(S.debts,S.budget,'snowball');return '₡'+Math.round(Sn.interest-A.interest).toLocaleString('en-US')})()")
    R['plan_says_first_each_path']='La primera en quedar en cero' not in vt and ('Lo de más va a' in vt or await pg.evaluate("!!document.querySelector('#view .rc-ruta .rc-va')")) and await pg.evaluate("document.querySelectorAll('#planCard [data-action=method]').length")==2 and await pg.evaluate("document.querySelectorAll('#planCard [data-action=method-info]').length")==1 and ('Si pagás primero la más cara, pagás '+ah+' menos de intereses en total.') in vt
    tips=await pg.evaluate("[TIP_T.length,Object.keys(I18N.es).filter(k=>/^tip\\d\\d$/.test(k)).length,Object.keys(I18N.en).filter(k=>/^tip\\d\\d$/.test(k)).length,tipOfDay().k]")
    R['tips_56']=tips[0]==56 and tips[1]==56 and tips[2]==56 and tips[3] in 'csv'
    es=await pg.evaluate("Object.keys(I18N.es).filter(k=>/^tip\\d\\d$/.test(k)).map(k=>I18N.es[k]).join(' ')")
    R['tips_no_extra']=' extra' not in es and 'chiquit' not in es.lower()
    R['rate_step_focuses_rate']=await pg.evaluate("(()=>{S.debts[0].aprUnknown=true;save();tab='today';render();const b=document.querySelector('#view [data-action=edit][data-f=dApr]');return !!b})()")
    R['no_view_payments_loop']=await pg.evaluate("!('dh_open' in I18N.es)")
    R['errors_tanda2']=errs; await ctx.close()

    # 6) recorrido nuevo (spec 6e8 C): 4 en Hoy, consejos una vez por pestaña, enlace para volver a verlo, atrás lo cierra
    ctx,pg,errs=await nueva()
    await pg.evaluate("S.toured=false;delete S.tips;save();tab='today';render();startTour()"); await w(pg,700)
    n=await pg.evaluate("tourL.length"); ok=[]
    for i in range(n):
      ok.append(await pg.evaluate("(()=>{const e=tourEl(),c=document.getElementById('tour').getBoundingClientRect(),tb=document.querySelector('.tabs').getBoundingClientRect(),h=document.getElementById('tourHole');return !!e&&!h.hidden&&c.bottom<=tb.top+1})()"))
      await pg.click('#tourNext'); await w(pg,600)
    R['today_tour_4']=n==5 and all(ok)   # K345 (2 dic): en la v8 Hoy tiene 5 pasos, con «Anotar» de 4.º (6v8.29, Wil 16 nov 23:06:29Z a 23:08:07Z); antes 4
    R['tips_pending_after_today']=await pg.evaluate("S.toured===true&&!!S.tips&&!S.tips.debts")
    await pg.evaluate("document.querySelector('.tabs [data-tab=savings]').click()"); await w(pg,1400)
    R['savings_tips_auto']=await pg.evaluate("tourI===0&&tourTab==='savings'&&tourL.length===3")   # K345: Tu plata, 3 pasos en la v8 (6v8.29: la franja, «Tu mes» y «Anotar»); antes 2
    await pg.go_back(); await w(pg,500)
    R['back_ends_tips']=await pg.evaluate("tourI<0&&!S.tips.money&&!!S.tourStep&&S.tourStep.t==='money'&&S.tourStep.i===0")  # v7.34 · Tu plata guarda sus consejos con la clave money. spec 6l A (F2): atrás los cierra sin darlos por vistos; vuelven al abrir la app otra vez, en el mismo paso
    await pg.evaluate("tab='savings';render()"); await w(pg,1200)
    R['tips_once']=await pg.evaluate("tourI<0")
    await pg.click('#view .how, .brand-bar .how'); await w(pg,600)  # v8 (6v8.2, fila 6): la misma fila pasa a un «?» en la barra de arriba
    R['how_link_reopens']=await pg.evaluate("tourI===0&&tourTab==='savings'")
    await pg.click('#tourSkip'); await w(pg)
    R['errors_tour']=errs; await ctx.close()

    # 8) arreglos de la revisión de v7.29 (spec 6e8 E)
    ctx,pg,errs=await nueva()
    # ¿Y si…?: seguir la instrucción deja en cero la deuda (ya pagada este mes y pendiente); y «todas» cuando alcanza
    async def wi_need(demo,v):
      await pg.evaluate(f"closeSheet(true);loadDemo('{demo}');S.toured=true;save();tab='debts';render();shWhatIf('extra')"); await w(pg,300)
      inp=await pg.evaluate("document.querySelector('#sheetBody input').id"); await pg.fill('#'+inp,str(v)); await pg.dispatch_event('#'+inp,'input'); await w(pg,250)
      return await pg.inner_text('#sheetBody')
    txt=await wi_need('base',1000000)
    import re as _re
    m=_re.search(r'una vez por deuda: ₡([\d,]+) a (.+?)(?:,| y |\.)',txt)   # v7.65 · 6n.11: lo que necesita la primera, de la instrucción (la línea ya no dice «Con ₡X»)
    ok=False
    if m:
      need=int(m.group(1).replace(',','')); name=m.group(2)
      ok=await pg.evaluate("(a)=>{const [need,name]=a;const d=S.debts.find(x=>x.name===name);d.balance=Math.max(0,d.balance-Math.min(need,d.balance));const x=monthPayments().find(y=>y.d.id===d.id);const rest=x&&!x.paid?Math.max(0,x.amount-Math.round(d.balance*0)):0;return d.balance<1||(x&&!x.paid&&x.clears)}",[need,name])
    R['whatif_need_clears_paid_debt']=ok
    txt=await wi_need('small',50000000)
    R['whatif_all_when_all_paid']='Quedan pagadas todas tus deudas' in txt   # v7.65 · 6n.11: wi_c_all_fund empieza con mayúscula
    tot=await pg.evaluate("Math.round(S.debts.reduce((a,d)=>a+d.balance,0))")
    m2=[int(x.replace(',','')) for x in _re.findall(r'₡([\d,]+) a ',txt.split('una vez por deuda:')[-1])] if 'una vez por deuda:' in txt else []   # v7.65 · 6n.11: lo que necesitan todas = la suma de la instrucción
    R['whatif_all_need_le_total']=bool(m2) and sum(m2)<=tot+1
    # v7.30 (6e8 F): monto exacto para una, para dos y para todas; seguir la lista deja en cero lo nombrado
    async def follow(txt):
      pr=_re.findall(r'₡([\d,]+) (?:a|y) ([^,.]+?)(?=,| y |\.$|\.\s)',txt.split('una vez por deuda:')[-1]) if 'una vez por deuda:' in txt else []
      return pr
    tx1=await wi_need('base',620000)
    R['whatif_exact_one']='Tarjeta queda en cero' in tx1 and 'Los otros' not in tx1 and 'una vez por deuda' in tx1
    n2=await pg.evaluate("(()=>{const mp=monthPayments();return S.debts.slice(0,2).reduce((a,d)=>{const x=mp.find(y=>y.d.id===d.id);return a+(x&&x.paid?Math.ceil(d.balance):Math.ceil(d.balance+Math.round(d.balance*d.apr/1200)+(d.ins||0)-(x?x.amount:0)))},0)})()")
    tx2=await wi_need('base',n2)
    R['whatif_exact_two']='Quedan en cero Tarjeta y Préstamo del banco' in tx2 and bool(_re.search(r'₡620,000 a Tarjeta(?=[.,;]|\s+y\s|\s*$)',tx2)) and 'a Préstamo del banco' in tx2
    # seguir la instrucción: una vez por deuda, con los montos que dice
    ok=await pg.evaluate("(txt)=>{const m=txt.split('una vez por deuda:')[1]||'';const re=/₡([\\d,]+) a ([^,]+?)(?=,| y |\\.$)/g;let r,okk=true,n=0;while((r=re.exec(m.trim()))){n++;const amt=+r[1].replace(/,/g,''),d=S.debts.find(x=>x.name===r[2].trim());if(!d){okk=false;break;}if(amt>d.balance+.5)okk=false;d.balance=Math.max(0,d.balance-amt);}return okk&&n===2&&S.debts[0].balance<1&&S.debts[1].balance<1}",tx2)
    R['whatif_follow_two_clears_both']=ok
    alln=await pg.evaluate("(()=>{loadDemo('base');const mp=monthPayments();return S.debts.reduce((a,d)=>{const x=mp.find(y=>y.d.id===d.id);return a+(x&&x.paid?Math.ceil(d.balance):Math.ceil(d.balance+Math.round(d.balance*d.apr/1200)+(d.ins||0)-(x?x.amount:0)))},0)})()")
    tx3=await wi_need('base',alln)
    R['whatif_exact_all_no_zero']='Quedan pagadas todas tus deudas' in tx3 and '₡0' not in tx3
    await pg.evaluate("closeSheet(true);loadDemo('base');save();shExtra()"); await w(pg)
    await pg.fill('#xAmt','99999999'); await pg.dispatch_event('#xAmt','input'); await w(pg,150)   # v7.84 · spec 6aa: menos que todas las deudas juntas ahora se reparte; se bloquea lo que pasa del total (extra_over_all, «Anotá hasta esa cantidad»)
    b0=await pg.evaluate("S.debts.map(d=>d.balance).join()")
    await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «¿De dónde salió esta plata?» → «De otro lado», el pago extra de siempre (K175, 29 nov)
    await pg.click('[data-action=extra-confirm]'); await w(pg)
    R['extra_over_blocked']=await pg.evaluate("S.debts.map(d=>d.balance).join()")==b0 and 'Anotá' in await pg.inner_text('#xPrev')
    # borrar todo desde una hoja encima de otra
    await pg.evaluate("closeSheet(true);loadDemo('base');save();tab='savings';render()"); await w(pg)   # spec 6l T6: sin recibo, la hoja de abajo sale de «Tu mes»
    await pg.click('#payOrder [data-f=sSal]'); await w(pg)
    await pg.evaluate("shMore()"); await w(pg)   # 16a (6l Q): «Lo que te llega» abre su hoja chica; «Más» se abre encima: dos hojas apiladas
    await pg.click('[data-action=reset]'); await w(pg); await pg.click('#confirmYes'); await w(pg,500)
    R['reset_closes_all']=await pg.evaluate("onb()&&!sheetOpen()&&SH.length===0")
    # abrir una hoja termina el recorrido
    await pg.evaluate("loadDemo('base');S.onboarded=true;S.toured=true;save();tab='today';render();startTour('today');tourStep(1)"); await w(pg,500)
    await pg.evaluate("document.querySelector('#view [data-action=pay]').click()"); await w(pg,400)
    R['sheet_ends_tour']=await pg.evaluate("tourI<0&&sheetOpen()&&document.getElementById('tourHole').hidden")
    # hoja anterior que ya no existe
    await pg.evaluate("closeSheet(true);S.debts=[S.debts[0]];S.payments=[];save();tab='debts';render();shTotal()"); await w(pg)
    await pg.evaluate("openSheet('<p>x</p>',{k:'test',f:()=>{}})")
    await pg.evaluate("SH=[{k:'gone',f:()=>{}}];closeSheet()"); await w(pg)
    R['dead_parent_closes_all']=await pg.evaluate("!sheetOpen()&&SH.length===0")
    R['no_scroll_restoration']=await pg.evaluate("history.scrollRestoration==='manual'")
    R['errors_fixes729']=errs; await ctx.close()
    # el recorrido no tapa lo iluminado a 320, 360 y 390
    bad=[]
    for W_,H_ in ((320,568),(360,640),(390,664)):
      ctx=await b.new_context(viewport={'width':W_,'height':H_},locale='es-CR',timezone_id='America/Costa_Rica',reduced_motion='reduce'); pg=await ctx.new_page()
      await pg.clock.set_fixed_time(HOY); await pg.goto(APP); await pg.wait_for_timeout(300)
      await pg.evaluate("loadDemo('base');S.toured=true;S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save()")
      for tb in ('today','debts','savings','progress'):
        await pg.evaluate(f"startTour('{tb}')"); await pg.wait_for_timeout(450)
        for k in range(await pg.evaluate("tourL.length")):
          r=await pg.evaluate("(()=>{const c=document.getElementById('tour').getBoundingClientRect(),h=document.getElementById('tourHole'),hr=h.getBoundingClientRect(),tb=document.querySelector('.tabs').getBoundingClientRect();return {ov:!h.hidden&&!(c.bottom<=hr.top+.5||c.top>=hr.bottom-.5),tall:document.getElementById('tour').dataset.side==='tall',alto:(t=>{const e=tourEl(),er=e&&e.getBoundingClientRect();return t.dataset.side==='tall'&&t.classList.contains('fx')&&hr.top>=0&&hr.bottom<=c.top+.5&&hr.height>=120&&c.bottom<=tb.top+1&&!!er&&er.height+18+10+c.height>tb.top-10-8+.5;})(document.getElementById('tour')),hid:h.hidden,hh:hr.height,tabs:c.bottom>tb.top+1}})()")
          # spec 6l G · la tarjeta no tapa nunca el marco. Lo iluminado muy alto: la tarjeta fija abajo y el marco cierra justo encima (ronda 2 del adversario),
          # solo si es muy alto de verdad (lo iluminado y la tarjeta no caben juntos entre el tope y las pestañas), y 120 px de marco a la vista (v7.87 · spec 6ad.3: se quitó el tope de 230 px a la tarjeta; el spec, líneas 350 y 825, no lo pone, y con pp_ct_mn1_b la compacta mide 247)
          if r["ov"] or (r["tall"] and not r["alto"]) or r["hid"] or r["hh"]<20 or r["tabs"]: bad.append((W_,tb,k,r))
          await pg.click('#tourNext'); await pg.wait_for_timeout(400)
      await ctx.close()
    R['tour_never_covers']=not bad
    if bad: R['tour_never_covers_detalle']=bad

    # 7) puerta blanca de noche en «¿Y si…?» (el arte viejo da menos de 10 %)
    import base64,io
    from PIL import Image
    linea=[l for l in open(APP[7:],encoding='utf-8').read().split('\n') if l.startswith('const WEBP=')][0]
    im=Image.open(io.BytesIO(base64.b64decode(json.loads(linea[len('const WEBP='):-1])['umbrella']['night'].split(',',1)[1]))).convert('RGBA'); W_,H_=im.size
    caja=im.crop((int(.66*W_),int(.40*H_),int(.74*W_),int(.50*H_)))
    px=[q for q in (caja.getpixel((x,y)) for x in range(caja.width) for y in range(caja.height)) if q[3]>200]
    R['door_white_at_night']=sum(1 for q in px if min(q[:3])>170)/max(1,len(px))>.8

    # v7.33 (6e9 A): el paso 2 pregunta lo de más; la cuenta sale una vez en el paso 5
    ctx,pg,errs=await nueva()
    await pg.evaluate("S.lang='es';save();wizOpen();wiz.step=2;render()"); await w(pg)
    R['p2_prefill_more']=await pg.evaluate("num('wBudget')===Math.round(S.budget-wizMins())")
    txt=await pg.inner_text('.wiz'); R['p2_asks_more']='Cuánto más podés pagar' in txt and 'xtra' not in txt and 'en total' not in txt
    await pg.click('[data-action=wiz-more-zero]'); await w(pg,150)
    R['p2_zero_button']=await pg.evaluate("$('wBudget').value==='0'&&$('wBudgetR').textContent.includes('terminás en')")
    await pg.evaluate("$('wBudget').value=String(wizMins());wizBudgetPreview()"); R['p2_total_hint']='Escribiste el total' in await pg.inner_text('#wBudgetR')
    await pg.evaluate("$('wBudget').value='84500';wizBudgetPreview()"); await pg.click('.wiz [data-action=wiz-next]'); await w(pg)
    R['p2_budget_is_mins_plus_more']=await pg.evaluate("wiz.budget===wizMins()+84500&&wiz.more===84500")
    R['p3_one_line']=await pg.evaluate("!document.querySelector('#wFundR .brk')")
    await pg.evaluate("wiz.step=5;render()"); await w(pg)
    R['p5_sum_rows']=await pg.evaluate("(()=>{const r=document.getElementById('wSum'),al=document.querySelector('.wz-top .wz-stat .wz-v');return !!r&&r.textContent.includes('Tus pagos')&&!!al&&al.textContent.trim()===money(wiz.budget)&&!r.textContent.includes('Al mes, en total')})()")   # v7.60.2 · el total «Al mes» subió a la cajita de arriba (antes era la fila «Al mes, en total» del recibo)  # spec 6l A (F3 · D1): con varias deudas la primera fila es «Tus pagos»
    await pg.click('[data-action=wiz-more5]'); await w(pg); R['p5_change_opens_field']=await pg.evaluate("wiz.step===5&&!!document.getElementById('wMore5')"); await pg.evaluate("wiz.step=2;render()"); await w(pg)
    await pg.evaluate("wiz.debts=[{id:'x',name:'Tarjeta',balance:1200000,apr:36,min:35000,due:15,ins:0,type:'card'}];wiz.more=null;render();$('wBudget').value='1000';wizBudgetPreview()")
    nv=await pg.inner_text('#wBudgetR'); R['p2_never_warns']='ya empieza a bajar' in nv and '₡2,000' in nv and 'Usar ₡2,000' in nv  # 12.1 (6l Q): la frase y el botón «Usar» reemplazan a «Ojo: con eso la deuda no termina de bajar»
    await pg.evaluate("wiz=null;tab='debts';render();shBudget()"); await w(pg)
    await pg.evaluate("$('bAmt').value='100000'"); await pg.click('[data-action=budget-save]'); await w(pg,200)
    R['budget_sheet_saves_mins_plus_more']=await pg.evaluate("S.budget===mins()+100000")
    R['errors_paso2']=errs; await ctx.close()

    # v7.32 (6e8 G): arte nuevo en sus hojas, día y noche
    for tema in ('light','dark'):
      ctx,pg,errs=await nueva(tema=tema)
      src=lambda k,v: pg.evaluate(f"WEBP['{k}']['{v}']")
      v='night' if tema=='dark' else 'day'
      await pg.evaluate("shTotal()"); await w(pg)
      R[f'total_sheet_tendedero_{tema}']=await pg.evaluate("document.querySelector('#sheetBody .card-art img').src")==await src('tendedero',v)
      # D3-A (spec 6l): una sola hoja «¿Cuál me conviene?» con la calculadora, desde Deudas y desde el paso 4 de Armá tu plan (el dominó ya no abre desde ningún lado)
      await pg.evaluate("closeSheet(true);shWhy()"); await w(pg)
      R[f'aval_sheet_calc_{tema}']=await pg.evaluate("document.querySelector('#sheetBody .card-art img').src")==await src('calc',v)
      await pg.evaluate("closeSheet(true);wizOpen();wiz.step=4;render();shWhy()"); await w(pg)
      R[f'snow_sheet_domino_{tema}']=await pg.evaluate("document.querySelector('#sheetBody .card-art img').src")==await src('calc',v) and await pg.evaluate("!/Bola de nieve|Avalancha|camino/.test(document.getElementById('sheetBody').textContent)")
      await pg.evaluate("closeSheet(true);wiz=null")
      await pg.evaluate("closeSheet(true);tab='debts';render()"); await w(pg)
      # v7.66.4 · spec 6r.10 (Wilmer, 27 oct 01:15:21Z, «3 Matas»): «Debés en total» lleva las matas (clave deudas), ya no el reloj de arena
      # v7.114 · spec 6bq.5b 6 (M5-1, Wilmer 11 nov 06:31:55Z): «Debés en total» ya no lleva dibujo (antes, 6r.10: las matas). Ninguna imagen visible en la tarjeta, y la tarjeta se ve con su cifra
      R[f'total_card_sin_dibujo_6bq5b_{tema}']=await pg.evaluate("(()=>{const c=document.getElementById('totalCard');if(!c)return false;const r=c.getBoundingClientRect();const v=e=>{const q=e.getBoundingClientRect(),g=getComputedStyle(e);return q.width>0&&q.height>0&&g.visibility!=='hidden'&&g.display!=='none'};return r.width>100&&r.height>40&&!!c.querySelector('.big,.money')&&![...c.querySelectorAll('img,svg:not(.chev),.fr-art,.card-art')].some(v)})()")
      R[f'errors_art732_{tema}']=errs; await ctx.close()
    mapa=json.loads(linea[len('const WEBP='):-1])
    for k in ('tendedero','calc','domino','piggy'):
      for v in ('day','night'):
        im=Image.open(io.BytesIO(base64.b64decode(mapa[k][v].split(',',1)[1])))
        R[f'art_{k}_{v}_1200x900']=im.size==(1200,900) and im.mode=='RGBA'
    # noche: la tinta pasa a crema (casi no queda tinta oscura fuera del chanchito y del cuadro)
    for k in ('tendedero','calc','domino'):
      im=Image.open(io.BytesIO(base64.b64decode(mapa[k]['night'].split(',',1)[1]))).convert('RGBA')
      px=[q for q in im.resize((300,225)).getdata() if q[3]>200]
      R[f'night_{k}_no_dark_ink']=sum(1 for q in px if max(q[:3])<70)/max(1,len(px))<.01

    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=0))
  malos=[k for k,v in R.items() if v is False or (k.startswith('errors') and v)]
  assert not malos, malos
asyncio.run(main())
