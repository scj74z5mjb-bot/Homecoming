import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.25 · spec 6e5: la matemática cuadra en todas las pantallas y los pedidos del 27 de setiembre (usa assert).
# Reloj fijo en hora de Costa Rica para que «este mes» no dependa del día en que se corre.
import asyncio,json,sys
from playwright.async_api import async_playwright
sys.path.insert(0,_os.path.dirname(_os.path.abspath(__file__)))
import fechaquieta_ref as FQ
def n_ref(S,hoy):
  # v7.61 (spec cierre de v7.60, punto 9): los meses de «Terminás todo en unos N meses» de Tu plan, del modelo independiente fechaquieta_ref (escrito aparte, solo desde el spec)
  rh=[FQ.deuda(d['id'],d['balance'],d['apr'],d['min'],ins=d.get('ins',0),cuota=d['type']=='cuotas') for d in S['debts'] if d['balance']>0.005]
  rp=[FQ.pago_normal(q['debt'],q['date'],q['total'],q.get('interest',0),q.get('ins',0),bool(q.get('extra'))) for q in S['payments']]
  return FQ.n_calendario(FQ.terminas(rh,rp,hoy,S['budget'],S['method']))   # v7.113 · spec 6bl.3: meses de calendario (antes ['N'], los meses del plan)

HOY='2026-09-27T20:30:00-06:00'   # 8:30 p. m. en Costa Rica = 02:30 del 28 en UTC
MONEY="s=>+String(s).replace(/[^\\d]/g,'')"
# v7.64 · spec 6m.4 g: «Tu plan» (#planCard) y «Cuánto va a cada deuda este mes» (#splitCard) son dos tarjetas; las frases de la suma y del reparto viven en la segunda, las del plan en la primera. El texto se lee de las dos juntas
LIMPIO="""()=>{const x=document.body.innerText;return !/Infinity|NaN|undefined|\\{[a-z_]+\\}/.test(x)}"""

# v7.111 · spec 6cb, 2: #jarHero ya no tiene el dibujo del tarrito; el mismo jarArt sale en el aviso de logro (6cb.1). Si #jarHero no lo tiene, se dibuja
# en una caja aparte dentro de #view (mismos estilos y tema) y se mide igual
JARM="""(async(f)=>{let h=document.getElementById('jarHero');if(!h||!h.querySelector('.jar-r')){h=document.createElement('div');h.innerHTML='<div class="jar-r"></div>';(document.getElementById('view')||document.body).appendChild(h);}h.querySelector('.jar-r').outerHTML=jarArt(f);const b=h.querySelector('.jar-r .jar-body');await b.decode();const c=document.createElement('canvas');c.width=b.naturalWidth;c.height=b.naturalHeight;const x=c.getContext('2d');x.drawImage(b,0,0);const d=x.getImageData(0,0,c.width,c.height).data;let dark=0,cream=0,apr=0;for(let i=0;i<d.length;i+=4){if(d[i+3]<200)continue;const r=d[i],g=d[i+1],bb=d[i+2];if(r+g+bb<200)dark++;else if(r>235&&g>228&&bb>215)cream++;else if(r>225&&g>150&&g<200&&bb<150)apr++;}return {p:b.complete&&b.naturalWidth>0,dark,cream,apr,lid:!!h.querySelector('.jar-r .jar-lid'),lv:+h.querySelector('.jar-r').dataset.lv}})"""  # v7.41: cuenta píxeles del nivel del tarrito
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,tema='light',cuando=HOY,logros=False):
      ctx=await b.new_context(viewport={'width':W,'height':844},device_scale_factor=2,locale='es-CR',timezone_id='America/Costa_Rica',color_scheme=tema)
      pg=await ctx.new_page(); errs=[]
      if logros: await pg.add_init_script('window.__v8Logros=true')  # spec 6v8.85 punto 6: lo que mide el álbum corre con los logros prendidos (K175, 29 nov)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.clock.set_fixed_time(cuando); await pg.goto(APP); await pg.wait_for_timeout(300)
      return ctx,pg,errs
    async def estado(pg,js='',tb='today',abrir=False):
      # abrir=True (K265, 2 dic): se guarda sin dibujar y se recarga, así el estado pasa por load() como cuando la app abre
      await pg.evaluate(f"S=sample();S.onboarded=true;S.toured=true;{js};S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save()" + ("" if abrir else f";tab='{tb}';render()"))
      if abrir: await pg.reload(); await pg.wait_for_timeout(500); await pg.evaluate(f"tab='{tb}';render()")
      await pg.wait_for_timeout(250)

    # 1) fechas locales y montos con punto de miles
    ctx,pg,errs=await nueva()
    await estado(pg)
    R['date_local']=await pg.evaluate("localISO()")=='2026-09-27'
    await pg.click('#view [data-action=month]'); await pg.wait_for_timeout(350)  # v7.52 · Hoy A: la lista del mes vive en su hoja
    await pg.click('#mpPay'); await pg.wait_for_timeout(350)  # v7.64 · P23: un solo «Ya pagué» que anota la fila elegida (la primera pendiente)
    R['pay_date_local']=await pg.evaluate("$('pDate').value")=='2026-09-27'
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    casos={'60.000':60000,'1.450.000':1450000,'36.48':36.48,'36,48':36.48,'₡ 60,000':60000,'1,450,000':1450000,'12.5':12.5,'':0,'abc':0,'60.000,50':60000.5,'1.450.000,00':1450000,'140000,50':140000.5,'1,450,000.50':1450000.5}
    got=await pg.evaluate("(C)=>{document.body.insertAdjacentHTML('beforeend','<input id=tNum hidden>');const o={};for(const k of Object.keys(C)){$('tNum').value=k;o[k]=num('tNum');}$('tNum').remove();return o}",casos)
    R['num_parse']=[k for k,v in casos.items() if abs(got[k]-v)>1e-9]==[]
    R['errors_1']=errs; await ctx.close()

    # 2) invariante 1: los pagos del mes suman el pago mensual y son la misma lista en Hoy y en Tu plan
    escenarios={
      'base':'',
      'inicio_de_mes':'S.payments=S.payments.filter(p=>!p.date.startsWith("2026-09"))',
      'deuda_en_cero':'S.debts[0].balance=0;S.payments=S.payments.filter(p=>p.id!=="p6")',
      'casi_cero':'S.debts[0].balance=.004;S.payments=S.payments.filter(p=>p.id!=="p6")',
      'prestamo_poliza_en_cero':'S.debts[2].balance=0;S.payments=S.payments.filter(p=>!p.date.startsWith("2026-09"))',
      'bac_termina':'S.debts[0].balance=90000;S.payments=S.payments.filter(p=>!p.date.startsWith("2026-09"))',
      'avalancha':'S.method="avalanche";S.payments=S.payments.filter(p=>!p.date.startsWith("2026-09"))',
    }
    inv={}
    ctx,pg,errs=await nueva()
    for k,js in escenarios.items():
      await estado(pg,js,abrir=k=='casi_cero')   # K265 (2 dic): casi_cero se abre como lo abre la app (load() y ceroFix), no escrito en S directo
      await pg.evaluate("shMonth()"); await pg.wait_for_timeout(200)  # v7.52 · Hoy A: la lista del mes vive en su hoja
      hoy=await pg.evaluate(f"(()=>{{const m={MONEY};return [...document.querySelectorAll('#payList .mp-row')].map(r=>[r.querySelector('.mp-n span').textContent,m(r.querySelector('.amt').textContent)])}})()")
      mp=await pg.evaluate("monthPayments().map(x=>[x.d.name,Math.round(x.paid?x.paidTotal:x.amount),x.d.balance>.005])")
      await pg.evaluate("closeSheet(true)")
      budget=await pg.evaluate("S.budget")
      await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(150)
      plan=await pg.evaluate(f"(()=>{{const m={MONEY};return [...document.querySelectorAll('#splitCard .wz-row')].map(r=>[r.querySelector('span').firstChild.textContent,m(r.querySelector('strong').textContent)])}})()")
      vivas=await pg.evaluate("S.debts.filter(d=>d.balance>.005).length")
      limpio=await pg.evaluate(LIMPIO)
      parts=await pg.evaluate("monthPayments().reduce((a,x)=>a+(x.part||0),0)") # v7.59 (P6 a): una fila a medias muestra lo que falta; lo ya pagado (part) completa el pago del mes
      suma=sum(a for _,a in hoy)
      ok_sum=suma+parts==budget
      ok_same=[list(x) for x in hoy]==[[n,a] for n,a,_ in mp] and (plan==hoy or vivas<2)
      ok_cero=all(v or a>0 for _,a,v in mp) and not any(n=='Tarjeta' for n,_ in hoy) if k in('deuda_en_cero','casi_cero') else True
      ok_poliza=not any(n=='Carro' for n,_ in hoy) if k=='prestamo_poliza_en_cero' else True
      inv[k]={'sum':suma,'budget':budget,'ok':ok_sum and ok_same and ok_cero and ok_poliza and limpio}
    R['inv1']=inv; R['inv1_ok']=all(v['ok'] for v in inv.values())
    # el texto de la suma dice la verdad: «terminás de pagar todo» solo si todo queda en cero este mes
    await estado(pg,'S.debts[2].balance=0',tb='debts')
    txt0=await pg.evaluate("[...document.querySelectorAll('#planCard,#splitCard')].map(e=>e.textContent).join(' ')")
    # v7.59 (P6 a y 6l S 8): lo que sobra solo queda libre si lo de más no tiene adónde ir (solo compras a cuotas); una tarjeta pagada a medias con la deuda del carro en cero quedaría pendiente
    await estado(pg,'S.debts[2].balance=0;S.debts[0].type="cuotas";S.debts[0].apr=0;S.debts[0].ins=0;S.debts[1].type="cuotas";S.debts[1].apr=0;S.debts[1].ins=0;S.payments.find(p=>p.id==="p6").total=55500',tb='debts')
    txt=await pg.evaluate("[...document.querySelectorAll('#planCard,#splitCard')].map(e=>e.textContent).join(' ')")
    R['split_last_only_if_true']=('terminás de pagar todo' not in txt) and 'Tus deudas ya tienen su pago de este mes; los otros ₡299,500' in txt
    # dice dónde anotar lo que sobra (Hoy A, spec 6l B.2 a): la frase nombra la puerta de Hoy y esa puerta está en Hoy con estos datos
    R['split_left_says_where']='podés anotarlos en Hoy, con «Anotar un pago extra»' in txt and await pg.evaluate("(tab='today',render(),(document.querySelector('#extraCard .door')||{}).textContent||'').includes('Anotar un pago extra')")  # v7.58 · D10 and await pg.evaluate("(tab='debts',render(),true)")
    R['libera_plan_amount']='Lo de más va a Tarjeta. Terminás todo en unos 15 meses.' in txt0 and 'libera' not in txt0   # v7.113 (spec 6bl.3): meses de calendario, uno menos que los meses del plan (16 → 15) · v7.61 (spec cierre de v7.60, punto 9): antes «libera ₡355,000 al mes» (520,000 − 165,000 del Popular: lo del plan, no los 140,000 que se pagaron); esa frase se fue; ahora la tarjeta nombra a quien recibe lo de más según la base del mes y los 16 meses salen del modelo independiente
    await estado(pg,'S.payments.find(p=>p.id==="p6").total=400000',tb='debts')
    txt=await pg.evaluate("[...document.querySelectorAll('#planCard,#splitCard')].map(e=>e.textContent).join(' ')")
    R['split_over_says_why']='Suman ₡780,000: más que tu pago del mes (₡520,000)' in txt
    await estado(pg,'',tb='debts')
    txt=await pg.evaluate("[...document.querySelectorAll('#planCard,#splitCard')].map(e=>e.textContent).join(' ')")
    R['split_sum_base']='Suman ₡520,000, tu pago del mes' in txt and 'Lo de más va a Tarjeta. Terminás todo en unos 41 meses.' in txt and 'libera' not in txt   # v7.113 (spec 6bl.3): 42 → 41, meses de calendario · v7.61 (spec cierre de v7.60, punto 9): antes «libera ₡140,000 al mes»; Tarjeta ya pagó este mes y sigue siendo a quien va lo de más (no cambia al pagar); 42 meses = modelo independiente
    # la lista del mes vive detrás de una puerta en Hoy (Hoy A): la frase nombra esa puerta con su número, y la puerta de Hoy dice lo mismo
    R['split_sum_names_door']='Es la misma lista que abrís en Hoy con «Ver los 3 pagos del mes».' in txt and await pg.evaluate("(tab='today',render(),(document.querySelector('#view [data-action=month]')||{}).textContent||'').includes('Ver los 3 pagos del mes')") and await pg.evaluate("(tab='debts',render(),true)")
    await estado(pg,'S.debts=[{...S.debts[0],balance:200000},{...S.debts[1],balance:150000}];S.payments=S.payments.filter(p=>!p.date.startsWith("2026-09"))',tb='debts')
    txt=await pg.evaluate("[...document.querySelectorAll('#planCard,#splitCard')].map(e=>e.textContent).join(' ')")
    R['split_last_when_true']='terminás de pagar todo' in txt
    R['errors_2']=errs; await ctx.close()

    # 3) pago menor que los mínimos: no hay plan; Hoy lista los mínimos; «¿Y si…?» lo dice
    ctx,pg,errs=await nueva()
    await estado(pg,'S.budget=400000;S.payments=S.payments.filter(p=>!p.date.startsWith("2026-09"))',tb='debts')
    R['short_no_plan']=await pg.evaluate("plan().short===true&&!document.querySelector('#planCard .wz-rows, #splitCard .wz-rows')&&[...document.querySelectorAll('#planCard,#splitCard')].map(e=>e.textContent).join(' ').includes('Faltan ₡35,500')")
    await pg.evaluate("tab='today';render();shMonth()"); await pg.wait_for_timeout(150)  # v7.52 · Hoy A: la lista del mes vive en su hoja
    R['short_today_mins']=await pg.evaluate(f"(()=>{{const m={MONEY};const a=[...document.querySelectorAll('#payList .amt')].map(e=>m(e.textContent));return a.join()===S.debts.map(d=>d.min).join()}})()")
    await pg.evaluate("closeSheet(true)")
    await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(150)
    wi={}
    for k in ('extra','raise','surprise'):
      await pg.evaluate(f"shWhatIf('{k}')"); await pg.wait_for_timeout(300)
      wi[k]=await pg.evaluate("$('wRes').textContent")
    R['short_whatif']=all('Primero hay que cubrir tus pagos' in v for v in wi.values())
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    # pago que no cubre intereses ni pólizas: no hay plan posible
    await estado(pg,'S.debts=[{id:"x",name:"Grande",type:"loan",balance:10000000,apr:20,min:150000,due:10,ins:20000}];S.payments=[];S.budget=170000',tb='debts')
    R['under_warns']=await pg.evaluate("[...document.querySelectorAll('#planCard,#splitCard')].map(e=>e.textContent).join(' ').includes('así la deuda crece')")
    salida={}
    for k,v in (('extra','300000'),('raise','10'),('surprise','5000000'),('job','')):
      await pg.evaluate(f"shWhatIf('{k}')"); await pg.wait_for_timeout(300)
      if v: await pg.fill('#wAmt',v); await pg.wait_for_timeout(100)
      salida[k]=await pg.evaluate("$('wRes').textContent")
    R['whatif_no_plan']=all('Con tu pago de ahora la deuda no empieza a bajar. Primero hay que subir el pago.' in salida[k] for k in ('extra','raise','surprise'))
    R['whatif_clean']=await pg.evaluate(LIMPIO) and all(not any(z in v for z in ('Infinity','NaN','undefined')) for v in salida.values())
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    # sin gastos básicos: se piden, no «NaN»
    await estado(pg,'S.essentials=0',tb='debts')
    s0={}
    for k,v in (('surprise','100000'),('job','')):
      await pg.evaluate(f"shWhatIf('{k}')"); await pg.wait_for_timeout(300)
      if v: await pg.fill('#wAmt',v); await pg.wait_for_timeout(100)
      s0[k]=await pg.evaluate("$('wRes').textContent")
    R['whatif_needs_ess']=all('lo básico' in v for v in s0.values())
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    R['errors_3']=errs; await ctx.close()

    # 4) pago mayor que el saldo y deshacer; horas que cuadran en Hoy, Progreso, historial y tarrito
    ctx,pg,errs=await nueva()
    await estado(pg)
    await pg.evaluate("shPay('d1',700000)"); await pg.wait_for_timeout(350)
    await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(900)
    last=await pg.evaluate("(()=>{const p=S.payments[S.payments.length-1];return {bal:S.debts[0].balance,pr:principalOf(p),int:p.interest}})()")
    R['overpay_capped']=last=={'bal':0,'pr':620000,'int':80000}
    h=await pg.evaluate("hoursFloor()")
    rows=await pg.evaluate("Object.values(payHours()).reduce((a,x)=>a+x,0)")
    await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(2300)
    # v7.64 · spec 6m.1 g: «Horas a casa» se fue de Hoy (sigue en Progreso, el tarrito y el historial). Hoy tiene la cajita de las horas de la deuda: saldo ÷ valor de la hora, sin las cuotas si hay deudas con intereses
    hoy_h=await pg.evaluate(f"({MONEY})(document.querySelector('#hoursCard .num [data-roll]').textContent)"); hoy_deuda=await pg.evaluate("(()=>{const vivas=S.debts.filter(d=>d.balance>.005),hot=vivas.some(d=>d.apr>0);return Math.round(S.debts.reduce((s,d)=>s+(hot&&d.type==='cuotas'?0:d.balance),0)/hourly())})()")  # cuenta escrita en la prueba (spec 6l D2: con intereses, las cuotas no entran en las horas de Hoy), no debtHours() de la app
    await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(2300)
    # v7.52 · Progreso B (spec 6l A, F4): en la pantalla quedan los tres últimos pagos; las filas de todos se leen en su hoja («Ver los N pagos»)
    prog=await pg.evaluate(f"(()=>{{const m={MONEY},jar=m(document.querySelector('#jarHero .big').textContent);shPays();return {{jar,rows:[...document.querySelectorAll('#paysList [data-action=dhist][data-p] .amt small')].reduce((a,e)=>a+m(e.textContent),0)}}}})()")
    await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
    R['hours']={'floor':h,'payHours':rows,'hoy_deuda':hoy_h,'suma_horas_por_deuda':hoy_deuda,**prog}
    R['hours_match']=h==rows==prog['jar']==prog['rows'] and hoy_h==hoy_deuda>0
    # v7.111 · spec 6cb: «Deshacer el último pago» pasa al final de la hoja «Historial de pagos» (shPays); si sigue en Progreso (antes), se usa ahí
    await pg.evaluate("(()=>{if(!document.querySelector('#view [data-action=undo-pay]')){const h=document.querySelector('#view [data-action=pays]');if(h)h.click();}})()"); await pg.wait_for_timeout(400)
    await pg.click('[data-action=undo-pay]'); await pg.wait_for_timeout(300); await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
    R['undo_exact']=await pg.evaluate("S.debts[0].balance===620000&&S.payments.length===5")
    # con céntimos: 6,874,207.80 − 1,753,398.23 y deshacer vuelve exacto (sumar sin redondear daba 6874207.800000001)
    await estado(pg,'S.debts[0].balance=6874207.8')
    await pg.evaluate("shPay('d1',0)"); await pg.wait_for_timeout(350); await pg.fill('#pTotal','1753398.23'); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)
    await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(200)
    # v7.111 · spec 6cb: «Deshacer el último pago» pasa al final de la hoja «Historial de pagos» (shPays); si sigue en Progreso (antes), se usa ahí
    await pg.evaluate("(()=>{if(!document.querySelector('#view [data-action=undo-pay]')){const h=document.querySelector('#view [data-action=pays]');if(h)h.click();}})()"); await pg.wait_for_timeout(400)
    await pg.click('[data-action=undo-pay]'); await pg.wait_for_timeout(300); await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
    R['undo_exact_cents']=await pg.evaluate("S.debts[0].balance")==6874207.8
    R['errors_4']=errs; await ctx.close()

    # 5) historial de una deuda: totales = suma de filas; el pago tocado queda marcado
    ctx,pg,errs=await nueva()
    await estado(pg,tb='progress')
    await pg.evaluate("shPays()"); await pg.wait_for_timeout(400)  # v7.52 · Progreso B: p3 puede no estar entre los tres de la pantalla; la lista entera vive en su hoja
    await pg.click('#paysList [data-action=dhist][data-p=p3]'); await pg.wait_for_timeout(700)
    # v7.101 · spec 6ba.8 1 y 6ba.9 2: el historial de una deuda ya no tiene las cuatro cajitas (#dhCajitas) ni la línea .dh-runs: «Pagaste en total» es el titular (#dhHero .big), «Bajó la deuda» e «Intereses» son las dos líneas de la leyenda (.mx-key strong) y «Horas a casa» y «Pagos anotados» dos filas (.runway); mismo orden y mismos números
    dh=await pg.evaluate(f"""(()=>{{const m={MONEY},sh=document.getElementById('sheet');const tot=[...sh.querySelectorAll('#dhHero .big, .mx-key strong, .mx-key ~ .mx-runs .runway strong')].map(e=>m(e.textContent));
      const rows=[...sh.querySelectorAll('#dhList .row-btn')];return {{name:sh.querySelector('h3').textContent,tot,n:rows.length,amt:rows.reduce((a,r)=>a+m(r.querySelector('.amt').firstChild.textContent),0),
      hrs:rows.reduce((a,r)=>a+m(r.querySelector('.amt small').textContent),0),on:sh.querySelectorAll('.dh-on').length,onIsP3:!!rows.find(r=>r.classList.contains('dh-on')&&r.textContent.includes('agosto'))}}}})()""")
    R['hist']=dh
    R['hist_ok']=dh['name']=='Tarjeta' and dh['n']==2 and dh['tot'][0]==dh['amt']==280000 and dh['tot'][1]+dh['tot'][2]==dh['tot'][0] and dh['tot'][3]==dh['hrs'] and dh['tot'][4]==2 and dh['on']==1 and dh['onIsP3']
    await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)  # v7.52 · cerrar el historial vuelve a la lista de pagos (6e8); aquí se cierra todo
    await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(200)
    await pg.click('#view [data-action=month]'); await pg.wait_for_timeout(350)  # v7.52 · Hoy A: desde la hoja de la lista del mes
    await pg.click('#payList .mp-open >> nth=0'); await pg.wait_for_timeout(500)  # v7.64 · L32 5c-b: la flechita (botón aparte) abre la hoja de la deuda
    R['hist_from_today']=await pg.evaluate("document.getElementById('sheet').classList.contains('open')&&!!document.getElementById('dhList')")
    R['errors_5']=errs; await ctx.close()

    # 6) ahorro: marcas, entradas y salidas, no usar más de lo que hay, deshacer
    ctx,pg,errs=await nueva()
    await estado(pg,tb='progress')   # v7.82 · spec 6w.7: la barra de 1, 2 y 3 meses, «Siguiente paso» y «Entradas y salidas» están en la tarjeta del ahorro de Progreso
    R['fund_marks']=await pg.evaluate("[...document.querySelectorAll('.fundmarks span')].map(e=>e.textContent+(e.classList.contains('on')?'✓':''))")==['1 mes✓','2 meses✓','3 meses']
    R['months_down']=await pg.evaluate("monthsText(2.25)")=='2.2 meses'
    await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(300)   # v7.83 · spec 6z.1: «Agregué» y «Usé» están en la tarjeta del ahorro de Progreso
    await pg.click('[data-action=fund][data-k=use]'); await pg.wait_for_timeout(350)
    await pg.fill('#fAmt','2.000.000'); await pg.click('[data-action=fund-save]'); await pg.wait_for_timeout(750)  # 6v8.19 regla 2: el mismo botón de guardar no se acepta otra vez antes de 700 ms (K175, 29 nov)
    R['fund_use_over_blocked']=await pg.evaluate("S.fund.balance===1800000&&$('fErr').textContent.includes('No podés usar más')")
    await pg.fill('#fAmt','50.000'); await pg.click('[data-action=fund-save]'); await pg.wait_for_timeout(400)
    R['fund_logged']=await pg.evaluate("(()=>{const x=S.fund.log[S.fund.log.length-1];return S.fund.balance===1750000&&x.amount===-50000&&x.date==='2026-09-27'})()")
    await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(300)
    await pg.click('[data-action=fund-log]'); await pg.wait_for_timeout(450)
    fl=await pg.evaluate(f"""(()=>{{const m={MONEY},sh=document.getElementById('sheet'),rows=[...sh.querySelectorAll('.row-btn')],cj=[...sh.querySelectorAll('#flCajitas .cajita .num')].map(e=>m(e.textContent));
      const signed=rows.map(r=>{{const t=r.querySelector('.amt').textContent;return (t.includes('−')?-1:1)*m(t)}});return {{n:rows.length,cajitas:cj.length,start:cj[0],sum:signed.reduce((a,x)=>a+x,0),now:cj[cj.length-1]}}}})()""")
    R['fund_log_sheet']=fl
    R['fund_log_adds_up']=fl['n']==5 and fl['cajitas']==2 and fl['start']+fl['sum']==fl['now']==1750000   # v7.64 · 6m.2 c: «Lo que ya tenías» y «Tenés hoy» son cajitas arriba de las filas (antes la primera era una fila más: n era 6)
    await pg.click('[data-action=fund-undo]'); await pg.wait_for_timeout(300); await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
    R['fund_undo']=await pg.evaluate("S.fund.balance===1800000&&S.fund.log.length===4")
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    await estado(pg,'S.essentials=0',tb='savings')
    R['fund_ess0']=await pg.evaluate("!document.querySelector('.fundbar')&&!!document.querySelector('#view [data-action=ess]')")
    R['yearly_sum']=await pg.evaluate("yearlyMonthly()===S.yearly.reduce((a,y)=>a+Math.round(y.amount/12),0)")
    R['errors_6']=errs; await ctx.close()
    # la fecha de la meta no se salta un mes a fin de mes (31 de agosto + 1 mes = setiembre, no octubre)
    ctx,pg,errs=await nueva(cuando='2026-08-31T10:00:00-06:00')
    await estado(pg,'S.fund.balance=2340000;S.fund.monthly=60000',tb='progress')   # v7.82 · 6w.7
    await pg.click('#view [data-action=sav-next]'); await pg.wait_for_timeout(400)   # v7.64 · L32 4b-a: la frase larga con la fecha vive en la hoja de «Siguiente paso»
    R['eta_month']=await pg.evaluate("(()=>{const t=document.getElementById('sheetBody').textContent.toLowerCase();return t.includes('set. 2026')&&!t.includes('oct')})()")   # v7.66.2 · 6r.4: la fecha va en la cajita «Llegás» con el mes corto («Set. 2026»); octubre sería el mes saltado
    R['errors_eta']=errs; await ctx.close()

    # 7) cambiar el orden no sube la página
    ctx,pg,errs=await nueva()
    # v7.61 (spec cierre de v7.60, punto 9): «Cuál va primero» solo sale si los dos órdenes dan un plan distinto; con el ejemplo (la más pequeña es también la más cara) no hay botones. Se pone la tarjeta al 14 % y el préstamo al 28 %: avalancha ahorra intereses
    await estado(pg,"S.debts[0].apr=14;S.debts[1].apr=28",tb='debts')
    R['chips_cuando_difieren']=await pg.evaluate("document.querySelectorAll('#planCard .chips [data-m]').length")==2
    await pg.evaluate("document.querySelector('#planCard .chips').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(200)
    y0=await pg.evaluate("scrollY")
    await pg.click('#planCard [data-m=avalanche]'); await pg.wait_for_timeout(400)
    y1=await pg.evaluate("scrollY")
    R['scroll_kept']={'antes':y0,'despues':y1}; R['scroll_kept_ok']=y0>100 and abs(y1-y0)<=2 and await pg.evaluate("S.method")=='avalanche'
    R['errors_7']=errs; await ctx.close()

    # 8) álbum: cajitas «homecoming No. NN»; sticker de cerca; el de 960 se pide solo al tocar
    ctx,pg,errs=await nueva(logros=True)
    reqs=[]; pg.on('request',lambda r:reqs.append(r.url.rsplit('/',2)[-2:]) if '/stk/' in r.url else None)
    await estado(pg,tb='progress')
    await pg.click('#stkCard [data-action=album]'); await pg.wait_for_timeout(500)  # v7.52 · Progreso B: el álbum completo vive en su hoja, detrás de «Tu álbum ›»
    sl=await pg.evaluate("achievements().map(a=>{const r=[...document.querySelectorAll('.ach-row')][a.i];const s=r.querySelector('.ach-slot');return [a.ok,s.textContent,s.tagName]})")
    R['album_empty_numbered']=all(t==f'homecomingNo. {i+1:02d}' and tag=='BUTTON' for i,(ok,t,tag) in enumerate(sl) if not ok)  # v7.29: la cajita vacía también se abre
    R['album_earned_buttons']=all(tag=='BUTTON' for ok,_,tag in sl if ok)
    R['album_secret_numbered']=await pg.evaluate("[...document.querySelectorAll('.ach-row')].slice(-3).map(r=>r.querySelector('.ach-slot').textContent)")==['homecomingNo. 24','homecomingNo. 25','homecomingNo. 26']
    R['no_big_before_tap']=reqs==[]
    await pg.click('#sheet button.ach-slot.on >> nth=0'); await pg.wait_for_timeout(800)
    z=await pg.evaluate("(()=>{const sh=document.getElementById('sheet'),i=$('stkBig');return {meta:sh.querySelector('.stk-meta').textContent,name:sh.querySelector('h3').textContent,w:i?i.naturalWidth:0}})()")
    R['zoom']=z; R['zoom_ok']=z=={'meta':'Para arrancar · No. 01','name':'Tu plan armado','w':960} and reqs==[['stk','stk-01.webp']]
    await pg.click('#sheet [data-action=close]'); await pg.wait_for_timeout(350)  # vuelve al álbum (6e8)
    await pg.evaluate("delete WEBP['stk_fund0']")  # v7.61 (spec 6i, «09 a 26»): los 26 tienen imagen; se quita la del primer logro ganado que antes no tenía imagen (fund0, del ejemplo) para seguir probando el sticker de código, que queda de respaldo
    i=await pg.evaluate("[...document.querySelectorAll('#sheet button.ach-slot.on')].findIndex(b=>!WEBP['stk_'+b.dataset.id])")
    await pg.evaluate(f"document.querySelectorAll('#sheet button.ach-slot.on')[{i}].scrollIntoView({{block:'center'}})")
    await pg.click(f'#sheet button.ach-slot.on >> nth={i}'); await pg.wait_for_timeout(500)
    R['zoom_code_ids_unique']=await pg.evaluate("(()=>{const ids=[...document.querySelectorAll('[id]')].map(e=>e.id);return !!document.querySelector('.stk-zoom.code svg')&&ids.length===new Set(ids).size})()")
    await pg.evaluate("closeSheet(true);S.lang='en';render();shAlbum()"); await pg.wait_for_timeout(350)
    await pg.click('#sheet button.ach-slot.on >> nth=0'); await pg.wait_for_timeout(400)
    R['zoom_en']=await pg.evaluate("document.querySelector('#sheet .stk-meta').textContent==='Getting started · No. 01'&&document.querySelector('#sheet [data-action=close]').textContent==='Close'")
    R['errors_8']=errs; await ctx.close()

    # 9) tarrito: los lentes quedan en tinta de noche (con borde crema) y de día no cambian
    for tema,want in (('dark',['rgb(37, 43, 58)','rgb(246, 241, 231)']),('light',['rgb(37, 43, 58)','none'])):
      ctx,pg,errs=await nueva(tema=tema)
      await estado(pg,tb='progress')
      await pg.wait_for_timeout(5500)  # v7.36: tarrito de otro agente; los lentes vacíos quedan oscuros, de noche con borde crema
      J=await pg.evaluate(JARM+"(0)")
      R[f'jar_lens_{tema}']=J['p'] and J['lid'] and J['dark']>15000 and (J['cream']>14000 if tema=='dark' else True)
      R[f'errors_jar_{tema}']=errs; await ctx.close()

    # 10) lo ganado se queda; salario en 0 no se acepta; plan sin deudas; números grandes a 320 px
    ctx,pg,errs=await nueva(W=320)
    await estado(pg)
    await pg.evaluate("S.salary=5000000;save();tab='progress';render()"); await pg.wait_for_timeout(200)
    R['earned_kept']=await pg.evaluate("!ACH.find(a=>a.id==='h40').done()&&achievements().find(a=>a.id==='h40').ok")
    await pg.evaluate("S.salary=1450000;save();render()")
    await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(350); await pg.click('#view .door[data-k=sal]'); await pg.wait_for_timeout(450)   # 16a (6l Q)
    await pg.click('#sheet [data-action=ing-edit]'); await pg.wait_for_timeout(350)   # v7.66 · spec 6o.2 b: la hoja abre con las cajitas; «Cambiar» abre los campos
    await pg.fill('#sSal','0'); await pg.click('[data-action=ing-save]'); await pg.wait_for_timeout(350)
    R['salary0_kept']=await pg.evaluate("S.salary")==1450000
    await pg.click('#sheet [data-action=sheet-back]'); await pg.wait_for_timeout(350)   # v7.66 · 6o.2 b: «Guardar» vuelve a las cajitas; su «Atrás» vuelve a Ajustes
    await pg.click('[data-action=set-close]'); await pg.wait_for_timeout(350)   # spec 6l T4d: Ajustes es una pantalla; «‹ Atrás» vuelve a la pestaña (antes «Guardar» volvía a la hoja de Ajustes, encima de la pestaña)
    for tb in ('today','debts','savings','progress'):
      await pg.evaluate(f"S.debts[2].balance=16220000;tab='{tb}';render()"); await pg.wait_for_timeout(2200)
      R[f'big_one_line_{tb}']=await pg.evaluate("[...document.querySelectorAll('#view .big')].every(e=>{const g=document.createRange();g.selectNodeContents(e);const tops=new Set([...g.getClientRects()].map(r=>Math.round(r.top)));return tops.size<=1})&&document.documentElement.scrollWidth<=320")
    await estado(pg,'S.debts=[];S.payments=[]')
    R['no_debts_plan_step']=await pg.evaluate("needsPlan()&&!!document.querySelector('#stepsCard [data-action=wiz-open]')")
    R['errors_10']=errs; await ctx.close()

    # 11) revisión adversarial de v7.25: cada hallazgo arreglado queda probado
    ctx,pg,errs=await nueva()
    M="monthPayments().map(x=>[x.d.name,x.amount,!!x.paid])"
    SIN_SEP="S.payments=S.payments.filter(p=>!p.date.startsWith('2026-09'))"
    # una deuda que debe menos que su mínimo cuenta por lo que se cobra: pagar justo lo que pide Hoy no descuadra
    await estado(pg,SIN_SEP+";S.debts[0].balance=30000;S.debts[1].balance=6470000")
    await pg.evaluate("shPay('d2',274100)"); await pg.wait_for_timeout(300); await pg.evaluate("document.querySelectorAll('#sheet details').forEach(x=>x.open=true)"); await pg.fill('#pInt','97050'); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)
    rows=await pg.evaluate(M)
    R['rev_due_min']=[r[1] for r in rows]==[30900,274100,215000] and await pg.evaluate("(tab='debts',render(),[...document.querySelectorAll('#planCard,#splitCard')].map(e=>e.textContent).join(' ').includes('Suman ₡520,000, tu pago del mes'))")
    # v7.61 (spec cierre de v7.60, punto 9): antes «libera ₡305,000»; ahora la que queda en cero este mes (Tarjeta, ₡30,900) no es a quien va lo de más: va a la que sigue en ese plan (Préstamo del banco); los meses, del modelo independiente
    ord_=await pg.evaluate("tab='debts';render();document.getElementById('planOrder').textContent"); S_=await pg.evaluate("JSON.parse(JSON.stringify(S))")
    R['rev_libera_skips_cleared']=ord_==f'Lo de más va a Préstamo del banco. Terminás todo en unos {n_ref(S_,"2026-09-27")} meses.' and 'Tarjeta' not in ord_
    # pagos de este mes de una deuda quitada siguen contando
    await estado(pg,"S.payments.forEach(p=>{if(p.debt==='d1')p.name='Tarjeta'});S.debts=S.debts.filter(d=>d.id!=='d1')")
    rows=await pg.evaluate(M)
    R['rev_removed_debt_counts']=sum(r[1] for r in rows)==520000 and ['Tarjeta',140000,True] in rows
    # céntimos: la suma no se pasa por ₡1
    await estado(pg,SIN_SEP+";S.payments.push({id:'pc',debt:'d1',date:'2026-09-05',total:55500.5,interest:17000,ins:0})")
    R['rev_cents_sum']=await pg.evaluate("monthPayments().reduce((a,x)=>a+x.amount+(x.part||0),0)")==520000   # v7.59 (P6 a): la tarjeta queda pendiente por lo que falta (amount) y lo ya pagado (part, redondeado) completa el pago del mes
    # la meta que ya quedó en cero pasa a la siguiente; la sugerencia de «Me cayó plata extra» es una de las opciones
    await estado(pg,SIN_SEP+";S.payments.push({id:'px',debt:'d1',date:'2026-09-20',total:620000,interest:0,ins:0,extra:true});S.debts[0].balance=0")
    await pg.evaluate("shExtra()"); await pg.wait_for_timeout(300)
    R['rev_target_live']=await pg.evaluate("(()=>{const tg=targetDebt(),o=[...$('xDebt').options].map(x=>x.value);return tg.balance>0&&o.includes(tg.id)&&$('xDebt').value===tg.id&&document.getElementById('sheet').textContent.includes('Te sugiero '+tg.name)})()")
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    await estado(pg,"S.debts.forEach(d=>d.balance=0)",tb='debts')
    R['rev_all_zero_no_primero']=await pg.evaluate("targetDebt()===null&&![...document.querySelectorAll('#planCard,#splitCard')].map(e=>e.textContent).join(' ').includes('Primero')")
    # una sola deuda con saldo: sin «para la siguiente»
    await estado(pg,"S.debts=[{id:'o',name:'Todas mis deudas',type:'loan',balance:3000000,apr:24,min:150000,due:10,ins:0}];S.payments=[];S.budget=150000",tb='debts')
    txt=await pg.evaluate("[...document.querySelectorAll('#planCard,#splitCard')].map(e=>e.textContent).join(' ')")
    R['rev_one_debt']='Terminás todo en unos 25 meses.' in txt and 'queda en cero en unos' not in txt and 'Lo de más va a' not in txt and 'para la siguiente' not in txt  # v7.113 (spec 6bl.3): 26 → 25, meses de calendario · v7.61 (spec cierre de v7.60, punto 9): una sola deuda dice solo cuándo terminás (3,000,000 al 24 % con ₡150,000 al mes: 25,8 meses, 26), sin «queda en cero en unos» ni «Lo de más va a»
    # pago en 0: la frase del faltante; con pólizas: «los intereses y las pólizas»
    await estado(pg,"S.budget=0",tb='debts')
    R['rev_budget0_gap']=await pg.evaluate("[...document.querySelectorAll('#planCard,#splitCard')].map(e=>e.textContent).join(' ').includes('Faltan ₡435,500')")
    await estado(pg,"S.debts=[{id:'x',name:'Grande',type:'loan',balance:10000000,apr:20,min:150000,due:10,ins:20000}];S.payments=[];S.budget=170000",tb='debts')
    R['rev_polizas_text']=await pg.evaluate("[...document.querySelectorAll('#planCard,#splitCard')].map(e=>e.textContent).join(' ').toLowerCase().includes('los intereses y las pólizas (unos ₡186,667 al mes)')")  # 6v8.76 (Wil 24 nov 19:00:47Z): la frase empieza con «Los intereses y las pólizas» y dice «(unos {interest} al mes)»; se compara sin mayúsculas
    # deshacer no se lleva el sticker del ahorro ni el guardado al subir el salario
    await estado(pg,"S.fund.balance=800000;S.salary=5000000",tb='progress')
    R['rev_earned_before']=await pg.evaluate("['fund2','h40'].every(id=>S.earned.includes(id))") is False  # con estos datos no se ganan al entrar
    await estado(pg,"",tb='progress')
    await pg.evaluate("S.fund.balance=800000;S.salary=5000000;save();render()"); await pg.wait_for_timeout(200)
    # v7.111 · spec 6cb: «Deshacer el último pago» pasa al final de la hoja «Historial de pagos» (shPays); si sigue en Progreso (antes), se usa ahí
    await pg.evaluate("(()=>{if(!document.querySelector('#view [data-action=undo-pay]')){const h=document.querySelector('#view [data-action=pays]');if(h)h.click();}})()"); await pg.wait_for_timeout(400)
    await pg.click('[data-action=undo-pay]'); await pg.wait_for_timeout(300); await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
    R['rev_undo_keeps_stickers']=await pg.evaluate("['fund2','h40'].every(id=>S.earned.includes(id))")
    # fecha vacía o futura: hoy; aviso de horas = vista previa = lo que suben las horas en casa (también con fecha vieja); no sube la página
    await estado(pg,"",tb='today')
    await pg.evaluate("window._t=[];const o=toast;toast=m=>{_t.push(m);o(m)}")
    # v8: Hoy es más corto (baja 81 px); se arranca desde el final de la página, sin el deslizado suave
    await pg.evaluate("scrollTo({top:document.documentElement.scrollHeight,behavior:'instant'})"); await pg.wait_for_timeout(200); y0=await pg.evaluate("scrollY")
    await pg.evaluate("shMonth()"); await pg.wait_for_timeout(300)  # v7.52 · Hoy A: la lista del mes vive en su hoja; la página de abajo no se mueve
    await pg.click('#mpPay'); await pg.wait_for_timeout(350)
    await pg.fill('#pTotal','219150'); await pg.evaluate("document.querySelectorAll('#sheet details').forEach(x=>x.open=true)"); await pg.fill('#pInt','88000'); await pg.fill('#pIns','18000'); await pg.evaluate("$('pDate').value='2026-09-10'"); await pg.wait_for_timeout(100)
    prev=await pg.evaluate("$('ypH').textContent"); h0=await pg.evaluate("hoursFloor()")  # v7.65 · 6n.10 c: la cajita «Horas a casa»
    await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(900)
    h1=await pg.evaluate("hoursFloor()"); tt=await pg.evaluate("_t.find(m=>String(m).startsWith('Pago anotado'))||''")
    R['rev_toast_matches']={'prev':prev,'toast':tt,'jump':h1-h0}
    R['rev_toast_matches_ok']=prev.endswith(f'{h1-h0} h') and f'{h1-h0} horas' in tt  # v7.65 (6n.10 c): las horas de la cajita «Horas a casa»
    # no sube: queda donde estaba (o al final, si la página quedó más corta porque «Lo que sigue» se esconde después de pagar)
    # v8: a 390 × 844 Hoy solo baja 81 px (scrollHeight 925), así que y0>100 no se cumplía nunca; 50 px alcanzan para ver si la página sube
    R['rev_pay_keeps_scroll']=y0>=50 and await pg.evaluate("scrollY===Math.min(%d,document.documentElement.scrollHeight-innerHeight)"%y0)
    await pg.evaluate("shExtra()"); await pg.wait_for_timeout(300); await pg.fill('#xAmt','10000'); await pg.evaluate("$('xDate').value=''")
    await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «¿De dónde salió esta plata?» → «De otro lado», el pago extra de siempre (K175, 29 nov)
    await pg.click('[data-action=extra-confirm]'); await pg.wait_for_timeout(700)
    await pg.evaluate("shPay('d3',215000)"); await pg.wait_for_timeout(300); await pg.evaluate("$('pDate').value='2026-10-05'")
    await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)
    R['rev_dates_today']=await pg.evaluate("S.payments.slice(-2).map(p=>p.date)")==['2026-09-27','2026-09-27']
    # inglés sin comillas españolas
    R['rev_en_quotes']=await pg.evaluate("Object.values(I18N.en).every(v=>!String(v).includes('«'))")
    R['errors_rev1']=errs; await ctx.close()

    # Armá tu plan
    ctx,pg,errs=await nueva()
    async def wiz(js,budget=None,method='snowball'):
      await pg.evaluate(f"S=sample();S.onboarded=true;S.toured=true;{js};save();tab='debts';render();wizOpen()"); await pg.wait_for_timeout(200)
      await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(200)
      await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(200)
      if budget is not None: m=await pg.evaluate("wizMins()"); await pg.fill('#wBudget',str(max(0,budget-m)))  # v7.33 · el paso 2 pide lo de más
      b2=await pg.evaluate("document.getElementById('view').innerText")
      await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(200)
      await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(250)
      s4=await pg.evaluate("[wiz.step,document.getElementById('view').innerText]")
      if s4[0]==4 and await pg.evaluate("!!document.querySelector('.wz-sug')"):  # Camino C (spec 6l): si el orden pedido es el de la fila-puerta, se toca; el botón confirma
        # v7.58 · D5: un botón por camino; si el orden pedido es el otro, se toca su botón (elige y pasa al 5)
        if await pg.evaluate(f"!!document.querySelector('.wiz [data-action=wiz-choose][data-m={method}]')"): await pg.click(f'.wiz [data-action=wiz-choose][data-m={method}]')
        else: await pg.click('.wiz [data-action=wiz-choose]')
        await pg.wait_for_timeout(250)
      s5=await pg.evaluate("[wiz.step,document.getElementById('view').innerText,!!document.querySelector('[data-action=wiz-finish]')]")
      return b2,s4[1],s5
    b2,s4,s5=await wiz("S.debts[0].balance=0",400000)
    R['rev_wiz_mins_live']='₡380,000' in b2 and ('tus pagos' in b2.lower() or 'tu cuota' in b2.lower() or 'tu mínimo' in b2.lower()) and s5[2]  # v8 (6v8.4): el rótulo va en mayúsculas y innerText las trae; se compara sin mayúsculas  # v7.33 · texto del paso 2 nuevo; v7.52 · «pagos», «cuota» o «mínimo» según el tipo (spec 6l A); v7.65 · 6n.9 f (65-P4 A): la cajita «Tus pagos» / «Tu cuota» / «Tu mínimo» del paso 2 (la frase wz2_fact salió)
    R['rev_wiz_first_has_balance']='Primera en caer: Tarjeta' not in s4 and 'Tarjeta queda en cero' not in s5[1]
    b2,s4,s5=await wiz("S.debts.forEach(d=>d.balance=0)")
    R['rev_wiz_all_zero']='no hay plan que armar' in s5[1]
    b2,s4,s5=await wiz("S.payments.find(p=>p.id==='p6').total=55500")
    await pg.click('[data-action=wiz-finish]'); await pg.wait_for_timeout(500)
    R['rev_wiz_rows_match_today']='pagado el 15' in s5[1] and '₡84,500' in s5[1] and '₡215,000' in s5[1] and await pg.evaluate("monthPayments().map(x=>x.amount).join()")=='84500,165000,215000'   # v7.59 (P6 a): la tarjeta pagó ₡55,500 de su parte de ₡140,000 y queda pendiente por ₡84,500; el carro ya no absorbe lo que sobra
    b2,s4,s5=await wiz(SIN_SEP+";S.debts[0].balance=90000")
    R['rev_wiz_su_pago_plan']='₡140,000 pasan a' in s5[1] and 'con esto queda en cero' in s5[1]   # v7.60.2 · «Ahí los ₡140,000 que le pagabas pasan a…» es ahora la cajita «₡140,000 pasan a…»
    await pg.evaluate("S=sample();S.onboarded=true;S.toured=true;S.payments=[];save();tab='debts';render();wizOpen();wiz.debts=[{id:'b',name:'Tarjeta BCR',type:'card',balance:40000,apr:36,min:50000,due:5,ins:0}];wiz.budget=60000;wiz.method='snowball';wiz.step=5;render()"); await pg.wait_for_timeout(250)
    R['rev_wiz_clears_month1']=await pg.evaluate("!!document.querySelector('[data-action=wiz-finish]')&&document.getElementById('view').textContent.includes('Este mes pagás ₡41,200')")
    R['errors_rev2']=errs; await ctx.close()

    # nombre largo de una palabra a 320 px
    ctx,pg,errs=await nueva(W=320)
    await estado(pg,"S.debts[0].name='PréstamoHipotecarioBancoNacional2026';S.payments=S.payments.filter(p=>!p.date.startsWith('2026-09'))",tb='debts')
    R['rev_long_name_320']=await pg.evaluate("(()=>{const r=document.querySelector('#splitCard .wz-row'),a=r.querySelector('span').getBoundingClientRect(),b=r.querySelector('strong').getBoundingClientRect();return a.right<=b.left+1})()")
    anchos={}
    for tb in ('today','debts','savings','progress'):
      await pg.evaluate(f"tab='{tb}';render()"); await pg.wait_for_timeout(2100); anchos[tb]=await pg.evaluate("document.documentElement.scrollWidth")
    await pg.evaluate("shHist('d1')"); await pg.wait_for_timeout(400); anchos['hist']=await pg.evaluate("document.documentElement.scrollWidth")
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    R['rev_long_name_widths']=anchos; R['rev_long_name_fits_320']=all(v<=320 for v in anchos.values())
    await estado(pg,"S.debts[2].balance=107200000",tb='debts')
    R['rev_big_below_art_320']=await pg.evaluate("[...document.querySelectorAll('#view .card .big')].every(e=>{const a=e.closest('.card').querySelector(':scope > .card-art');if(!a)return true;const g=document.createRange();g.selectNodeContents(e);const r=g.getBoundingClientRect(),q=a.getBoundingClientRect();return r.right<=q.left+1||r.top>=q.bottom-1})")
    R['errors_rev3']=errs; await ctx.close()

    # 12) segunda revisión (de los arreglos)
    ctx,pg,errs=await nueva()
    SIN_SEP="S.payments=S.payments.filter(p=>!p.date.startsWith('2026-09'))"
    # el mínimo que cuenta es entero hacia arriba: el número que se muestra es el que se acepta
    await estado(pg,SIN_SEP+";S.debts[0].balance=45678;S.budget=427049",tb='debts')
    R['rev2_min_whole']=await pg.evaluate("mins()")==427049 and await pg.evaluate("[...document.querySelectorAll('#planCard,#splitCard')].map(e=>e.textContent).join(' ').includes('justo lo necesario')&&document.querySelectorAll('#splitCard .wz-row').length===3")
    await estado(pg,SIN_SEP+";S.debts[0].balance=45678;S.budget=427048",tb='debts')
    R['rev2_min_gap_1']=await pg.evaluate("[...document.querySelectorAll('#planCard,#splitCard')].map(e=>e.textContent).join(' ').includes('Faltan ₡1 para')")
    await estado(pg,SIN_SEP+";S.debts[0].balance=45678",tb='debts')
    await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(200); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(200); await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(200)
    m=await pg.evaluate("wizMins()"); await pg.fill('#wBudget',str(427049-m)); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(250)  # v7.33 · lo de más
    R['rev2_wiz_accepts_shown_min']=await pg.evaluate("wiz.step===3&&Number.isInteger(wiz.budget)")
    await pg.evaluate("wiz=null;render()"); await pg.wait_for_timeout(200)
    # «suman más» dice la razón general también cuando se bajó el pago a mitad de mes
    await estado(pg,"S.payments=S.payments.filter(p=>p.id!=='p6');S.debts[0].balance=84000",tb='today')
    await pg.evaluate("shPay('d1',55500)"); await pg.wait_for_timeout(300); await pg.evaluate("document.querySelectorAll('#sheet details').forEach(x=>x.open=true)"); await pg.fill('#pInt','1500'); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)
    R['info_rev2_over_pregunta_6t4']=await pg.locator('[data-action=pay-all][data-v="0"]').count()  # v7.70.2 · spec 6t.4 B: un pago a medias pregunta «¿Pagaste todo?»; «No, me falta pagar» es lo de antes
    if R['info_rev2_over_pregunta_6t4']: await pg.click('[data-action=pay-all][data-v="0"]'); await pg.wait_for_timeout(700)
    await pg.evaluate("S.budget=mins();save();tab='debts';render()"); await pg.wait_for_timeout(200)
    txt=await pg.evaluate("[...document.querySelectorAll('#planCard,#splitCard')].map(e=>e.textContent).join(' ')")
    R['rev2_over_generic']='Es lo que ya pagaste este mes más los pagos que faltan' in txt and 'porque ya pagaste de más' not in txt
    # deshacer no se lleva un sticker guardado al subir el salario aunque el pago lo vuelva a cumplir
    await estado(pg,"",tb='today')
    await pg.evaluate("S.salary=2500000;save();render()"); await pg.wait_for_timeout(200)
    await pg.evaluate("shPay('d3',215000)"); await pg.wait_for_timeout(300); await pg.evaluate("document.querySelectorAll('#sheet details').forEach(x=>x.open=true)"); await pg.fill('#pInt','88000'); await pg.fill('#pIns','18000'); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)
    await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(200)
    # v7.111 · spec 6cb: «Deshacer el último pago» pasa al final de la hoja «Historial de pagos» (shPays); si sigue en Progreso (antes), se usa ahí
    await pg.evaluate("(()=>{if(!document.querySelector('#view [data-action=undo-pay]')){const h=document.querySelector('#view [data-action=pays]');if(h)h.click();}})()"); await pg.wait_for_timeout(400)
    await pg.click('[data-action=undo-pay]'); await pg.wait_for_timeout(300); await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
    R['rev2_undo_gave']=await pg.evaluate("S.earned.includes('h40')&&achievements().find(a=>a.id==='h40').ok")
    # el pago nuevo anota qué stickers trajo y deshacerlo los quita
    await pg.evaluate("S=sample();S.onboarded=true;S.toured=true;S.payments=[];S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='today';render()"); await pg.wait_for_timeout(250)
    await pg.evaluate("shPay('d2',165000)"); await pg.wait_for_timeout(300); await pg.evaluate("document.querySelectorAll('#sheet details').forEach(x=>x.open=true)"); await pg.fill('#pInt','96000'); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(800)
    gave=await pg.evaluate("S.payments[S.payments.length-1].gave")
    await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(200)
    # v7.111 · spec 6cb: «Deshacer el último pago» pasa al final de la hoja «Historial de pagos» (shPays); si sigue en Progreso (antes), se usa ahí
    await pg.evaluate("(()=>{if(!document.querySelector('#view [data-action=undo-pay]')){const h=document.querySelector('#view [data-action=pays]');if(h)h.click();}})()"); await pg.wait_for_timeout(400)
    await pg.click('[data-action=undo-pay]'); await pg.wait_for_timeout(300); await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
    R['rev2_gave']=gave
    R['rev2_gave_undone']='pay1' in gave and await pg.evaluate("!S.earned.includes('pay1')")
    # «Me cayó plata extra» no aparece con todo en cero
    await estado(pg,"S.debts.forEach(d=>d.balance=0)",tb='today')
    R['rev2_no_extra_all_zero']=await pg.evaluate("!document.querySelector('#view [data-action=extra]')")
    # «queda en cero en 1 mes», sin «unos 1 mes»
    await estado(pg,"S.debts=[{id:'t',name:'Tarjeta',type:'card',balance:100000,apr:24,min:50000,due:10,ins:0}];S.payments=[];S.budget=150000",tb='debts')
    txt=await pg.evaluate("[...document.querySelectorAll('#planCard,#splitCard')].map(e=>e.textContent).join(' ')")
    R['rev2_plural']='Terminás todo este mes.' in txt and 'unos 1 mes' not in txt and 'queda en cero' not in txt   # v7.113 (spec 6bl.3): el plan de 1 mes termina este mes: N = 0, «Terminás todo este mes.» (opción A) · v7.61 (spec cierre de v7.60, punto 9): antes «Tarjeta queda en cero en 1 mes»; ahora «Terminás todo en 1 mes.», sin «unos 1 mes»
    # Armá tu plan: la primera en caer que no es la meta suma lo que se le cobra
    await pg.evaluate("S=sample();S.onboarded=true;S.toured=true;S.payments=[];S.debts[1].balance=100000;save();tab='debts';render();wizOpen();wiz.budget=520000;wiz.method='avalanche';wiz.step=5;render()"); await pg.wait_for_timeout(250)
    R['rev2_wiz_su_pago_nontarget']=await pg.evaluate("document.getElementById('view').textContent.includes('₡101,500 pasan a')")   # v7.60.2 · antes «los ₡101,500 que le pagabas pasan a…»
    R['errors_rev4']=errs; await ctx.close()
    # spec 6l A (F3 · D1): con una sola deuda, Tu plan y el paso 5 dicen su palabra («Tu mínimo» o «Tu cuota»); «Tus pagos» solo con varias; las tres filas siguen sumando
    ctx,pg,errs=await nueva()
    for tipo,pal,cuenta in (('card','Tu mínimo','más que tu mínimo'),('loan','Tu cuota','más que tu cuota'),('varias','Tus pagos','más que tus pagos')):
      await estado(pg,"if('%s'!=='varias'){const d=S.debts.find(x=>debtType(x)==='%s');S.debts=[d];}S.budget=Math.round(mins()+30000)"%(tipo,tipo),'debts')
      filas=await pg.evaluate("[...document.querySelectorAll('#planSum .brk-row')].map(r=>[r.querySelector('span').textContent,+r.querySelector('strong').textContent.replace(/[^\\d]/g,'')])")
      cuerpo=await pg.evaluate("document.querySelector('#planCard p.body').textContent")
      R[f'one_word_plan_{tipo}']=len(filas)==3 and filas[0][0]==pal and cuerpo.find(cuenta)>0 and filas[0][1]+filas[1][1]==filas[2][1]==await pg.evaluate("Math.round(S.budget)")
      await pg.evaluate("S.budget=Math.round(mins()-10000);save();render()"); await pg.wait_for_timeout(150)
      R[f'one_word_short_{tipo}']=(pal.split()[-1] in await pg.evaluate("document.querySelector('#planCard p.body').textContent"))
      await pg.evaluate("S.budget=Math.round(mins()+30000);save();render();wizOpen();wiz.step=5;render()"); await pg.wait_for_timeout(250)
      R[f'one_word_paso5_{tipo}']=await pg.evaluate("(()=>{const r=document.querySelector('#wSum .brk-row span');return !!r&&r.textContent})()")==pal
      await pg.evaluate("wiz=null;document.body.classList.remove('onb-mode')")
    R['errors_one_word']=errs; await ctx.close()
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=0))
  malos=[k for k,v in R.items() if v is False or (k.startswith('errors') and v)]
  assert not malos, malos
asyncio.run(main())
