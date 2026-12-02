import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# spec 6l · «Compra a cuotas» (opción A): tres cajas en el paso 1 y en la hoja de la deuda, saldo = cuota × cuotas, tasa 0;
# D1 = no (lo de más no va a una compra a cuotas mientras haya una deuda con interés); D2 (cuentan en Deudas y el tarrito, no en las horas de Hoy);
# grupo «Tus cuotas» en Deudas; aviso en Hoy cuando una termina este mes; okShared/okFile; CSV y .ics; pagar una cuota baja exactamente una cuota;
# «Ya pagué» sin intereses; ejemplo «Compras a cuotas». Usa assert y reloj fijo (2026-10-01; algunos casos, el 10, el 21 y el 29 de octubre o en noviembre).
import asyncio,json
from playwright.async_api import async_playwright

# v7.60.2 · el paso 5 de Armá tu plan en cajitas: lo que decían «{name} queda en cero en N meses ({mes de año}).» y «Terminás todo en N meses ({mes de año}).» ahora sale de dos lugares:
# la cajita final .wz-zero («{name} queda en cero en {mes de año}», solo si hay más de una deuda con saldo) y la cajita «Terminás» de arriba («Terminás {mes de año} en N meses»; N es el mismo de antes).
CERO5="[...document.querySelectorAll('#view .wz-zero .wz-k')].map(e=>e.textContent.trim())"
FIN5="[...document.querySelectorAll('#view .wz-top .wz-stat')].filter(e=>e.querySelector('.wz-k').textContent.trim()==='Terminás').map(e=>[...e.querySelectorAll('p')].map(x=>x.textContent.trim()).join(' '))"
P5="[].concat("+CERO5+","+FIN5+")"

async def main():
  R={}
  OKF="okFile(JSON.parse(JSON.stringify(S)))&&okShared(shared())"   # el respaldo de este estado se puede restaurar y otro teléfono lo acepta
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,lang='es',clock='2026-10-01T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR'); await ctx.add_init_script("Object.defineProperty(window,'__v8DobleClic',{get:()=>false,set:()=>{},configurable:true});"); pg=await ctx.new_page(); errs=[]  # v8 (6v8.19): seguro del doble clic apagado; esta prueba guarda más rápido que una persona y el seguro lo prueban v8/dobleclic.cjs y v8/pagomedias.cjs
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400)
      await pg.evaluate(f"S.lang='{lang}';loadDemo('cuotas');S.lang='{lang}';S.toured=true;save();tab='today';render()"); await pg.wait_for_timeout(300)
      return ctx,pg,errs

    # 1 · el ejemplo: cuatro compras a cuotas con tasa 0, Zapatos en su última cuota
    ctx,pg,errs=await nueva()
    ds=await pg.evaluate("S.debts.map(d=>({name:d.name,type:d.type,apr:d.apr,min:d.min,balance:d.balance,left:cuoLeft(d)}))")
    R['demo_debts']=ds
    cu=[d for d in ds if d['type']=='cuotas']
    assert len(cu)==4 and all(d['apr']==0 for d in cu), ds
    assert [d for d in cu if d['name']=='Zapatos'][0]['left']==1, ds
    R['demo_in_list']=await pg.evaluate("DEMOS.includes('cuotas')&&!!I18N.es.demo_cuotas&&!!I18N.en.demo_cuotas"); assert R['demo_in_list']

    # 2 · D1: lo de más va a la tarjeta (36 %) y no a una cuota, en los dos órdenes
    R['target']=await pg.evaluate("['snowball','avalanche'].map(m=>{const sp=monthSplit(S.debts,S.budget,m);return S.debts[sp.target].name;})")
    assert R['target']==['Tarjeta de crédito','Tarjeta de crédito'], R['target']
    R['only_cuotas_target']=await pg.evaluate("(()=>{const ds=S.debts.filter(d=>d.type==='cuotas').map(d=>({...d}));return ['snowball','avalanche'].map(m=>ds[rank(ds,m)[0]].name);})()")
    assert R['only_cuotas_target']==['Zapatos','Zapatos'], R['only_cuotas_target']   # solo cuotas: la más chica

    # 3 · Hoy: aviso de la que termina este mes (una clave, frase de Wilmer) y horas sin las cuotas; Deudas con todas
    R['hoy_aviso']=await pg.evaluate("($('cuoCard')||{}).textContent||''")
    assert 'Zapatos: última cuota este mes. Desde noviembre te quedan ₡15,000 más al mes.' in R['hoy_aviso'], R['hoy_aviso']
    R['hoy_hours']=await pg.evaluate("+$('hoursCard').querySelector('[data-roll]').dataset.roll")
    # v7.64 · spec 6m.1 g (8f 3): la línea «Más {monto} en compras a cuotas…: no entran en estas horas» (hours_cuo) se fue de Hoy; las cuentas no cambian: la cajita sigue sin contar las cuotas
    R['hoy_cuo_line']=await pg.evaluate("$('view').textContent.includes('en compras a cuotas')")
    exp=await pg.evaluate("Math.round(S.debts.filter(d=>d.type!=='cuotas').reduce((s,d)=>s+d.balance,0)/hourly())")
    assert R['hoy_hours']==exp and not R['hoy_cuo_line'], (R['hoy_hours'],exp,R['hoy_cuo_line'])
    await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(200)
    R['deudas_hours']=await pg.evaluate("$('totalCard').textContent")
    tot=await pg.evaluate("Math.round(totalDebt()/hourly())")
    # unión con el carril 1 (spec 6l A, F3 · D2-A): Deudas ya no muestra horas; el total en plata sigue contando las compras a cuotas
    assert '₡1,810,920' in R['deudas_hours'] and str(tot) not in R['deudas_hours'] and not __import__('re').search(r'\d\s*h\b',R['deudas_hours']), (R['deudas_hours'],tot)
    # grupo «Tus cuotas · {al mes}» con una fila por compra
    R['grupo']=await pg.evaluate("($('cuoGroup')||{}).textContent||''")
    # v7.59 (6l S, D7): con 2 o más compras, una sola fila-puerta «Tus cuotas · {al mes}» con «La próxima termina en {mes}»; las filas, ordenadas por cuál termina primero, viven en la hoja
    assert R['grupo'].startswith('Tus cuotas · ₡115,000 al mes') and 'La próxima termina en ' in R['grupo'], R['grupo']
    rows=await pg.evaluate("(shCuotas(),(r=>(closeSheet(true),r))([...document.querySelectorAll('#cuoList .row-btn')].map(r=>r.textContent.replace(/\\s+/g,' ').trim())))")
    R['filas']=rows
    assert len(rows)==4 and any(r.startswith('Zapatos₡15,000 al mes · falta 1 ·') for r in rows) and any('faltan 10' in r for r in rows), rows
    # la fila de la tarjeta queda arriba, fuera del grupo
    # con una sola deuda que no es compra a cuotas, no se dice «la más pequeña» de la más grande (M17); las compras a cuotas terminan antes que la tarjeta (M18)
    R['plan_order']=await pg.evaluate("$('planOrder').textContent")
    assert R['plan_order']=='Lo de más va a Tarjeta de crédito. Terminás todo en unos 10 meses. Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.' and 'Primero' not in R['plan_order'] and 'la más pequeña' not in R['plan_order'], R['plan_order']  # v7.61 (spec cierre de v7.60, punto 9): Tu plan dice solo lo que hace el motor (antes: «Primero Tarjeta de crédito, la única que cobra intereses. Queda en cero en unos 11 meses»)
    R['cmp']=await pg.evaluate("(pc=>(pc.querySelector('.chips.order + .hint')||{textContent:''}).textContent+'|'+pc.querySelectorAll('.chips.order').length+'|'+pc.querySelectorAll('[data-action=\"method-info\"]').length+'|'+(pc.textContent.includes('Cuál va primero')?1:0))($('planCard'))")  # v7.61 (spec cierre de v7.60, punto 9): sin hint, sin chips, sin puerta «¿Por qué este orden?» y sin «Cuál va primero»
    assert R['cmp']=='|0|0|0', R['cmp']  # v7.61 (spec cierre de v7.60, punto 9): con los dos órdenes iguales (lo de más va a la única con intereses) no sale nada del orden (antes: «Con tus deudas, los dos órdenes dan lo mismo: lo de más va a Tarjeta de crédito…»)
    # v7.64 · spec 6m.4 c: «Tus deudas» es un carrusel con una tarjeta por deuda que no es compra a cuotas: queda la tarjeta de crédito sola, y las 4 compras en el grupo «Tus cuotas»
    # v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» es solo la lista, sin carrusel: la misma comprobación con las filas de #dList (antes, '#view .dcar-card'); el carrusel ya no está
    R['tarjeta_fuera']=await pg.evaluate("(c=>c.length===1&&c[0].textContent.includes('Tarjeta de crédito')&&!document.querySelector('#view .dcar-card')&&!$('dList').contains($('cuoGroup')))([...document.querySelectorAll('#view #dList .row-btn')])"); assert R['tarjeta_fuera']
    # el pago del mes en Tu plan dice «cuota» para las compras y «mínimo» para la tarjeta
    R['plan_rows']=await pg.evaluate("[...document.querySelectorAll('#splitCard .wz-row')].map(r=>r.textContent.replace(/\\s+/g,' ').trim())")
    assert any(r.startswith('Tarjeta de créditomínimo ₡60,000 + ₡20,000') for r in R['plan_rows']) and any(r.startswith('Celularcuota ·') for r in R['plan_rows']), R['plan_rows']

    # 4 · la hoja de la compra: cuota, cuotas que faltan, sin tasa
    await pg.evaluate("shHist('k2')"); await pg.wait_for_timeout(300)
    R['hoja']=await pg.evaluate("[...document.querySelectorAll('#sheet .dv #dvRows .runway')].map(r=>r.textContent.replace(/\\s+/g,' ').trim())")   # v7.101 · spec 6ba.9 1 e: «Sus datos» otra vez en filas (rótulo y número en .runway), ya no en cajitas (v7.66.2, 6r.4 c)
    # v7.114 · spec 6bp.1 regla 6: la hoja de la deuda trae además la fila «Color ›» con el nombre del color de esa deuda (uno de los 12, 6bp); los datos de la compra, igual que antes
    R['hoja_color']=await pg.evaluate("(d=>({i:d.color,n:t('dcol_'+d.color)}))(S.debts.find(d=>d.id==='k2'))")
    assert isinstance(R['hoja_color']['i'],int) and 0<=R['hoja_color']['i']<=11 and R['hoja_color']['n'] and not R['hoja_color']['n'].startswith('dcol_'), R['hoja_color']
    assert R['hoja']==['Saldo₡400,000','Cuota al mes₡40,000','Cuotas que faltan10','Día que toca pagar5','Color'+R['hoja_color']['n']+'›'], R['hoja']  # unión con el carril 1 (spec 6l A, F3 · G0): para la deuda, «toca pagar»; «día de pago» es el de la persona
    await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)

    # 5 · «Ya pagué» en una compra a cuotas: sin campo de intereses ni pólizas; pagar baja exactamente una cuota
    await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(200)
    b0=await pg.evaluate("S.debts.find(d=>d.id==='k5').balance")
    await pg.evaluate("shPay('k5',25000)"); await pg.wait_for_timeout(300)
    R['pay_sheet']=await pg.evaluate("[!!$('pInt'),!!$('pIns'),[...document.querySelectorAll('#sheet .hint')].map(h=>h.textContent)]")
    assert R['pay_sheet'][0] is False and R['pay_sheet'][1] is False and not any('intereses' in h and 'no cobra' not in h and not h.startswith('Sin intereses') for h in R['pay_sheet'][2]), R['pay_sheet']   # v7.65 · spec 6n.9, anexo A n.º 28: pay_hint_cuo es «Sin intereses: todo lo que pagás baja la deuda.»
    await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)
    R['pay']=await pg.evaluate("[S.debts.find(d=>d.id==='k5').balance,S.payments[S.payments.length-1].interest,S.payments[S.payments.length-1].total,cuoLeft(S.debts.find(d=>d.id==='k5'))]")
    assert R['pay']==[b0-25000,0,25000,3], (b0,R['pay'])
    # la última cuota de Zapatos pagada: el aviso de Hoy sigue este mes y Zapatos queda en cero
    await pg.evaluate("shPay('k4',15000)"); await pg.wait_for_timeout(300); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)
    R['zapatos']=await pg.evaluate("[S.debts.find(d=>d.id==='k4').balance,($('cuoCard')||{}).textContent||'']")
    assert R['zapatos'][0]==0 and 'Zapatos' in R['zapatos'][1], R['zapatos']

    # 6 · CSV y .ics las incluyen; okShared/okFile aceptan el tipo y rechazan cuotas con interés o sin cuota; un plan viejo sin el tipo sigue válido
    R['csv']=await pg.evaluate("csv().split('\\n').some(l=>l.includes('Lentes')&&l.includes('25000'))"); assert R['csv']
    R['ics']=await pg.evaluate("(()=>{const i=remindersICS();return [i.includes('SUMMARY:Pagar Lentes'),i.includes('SUMMARY:Pagar Celular'),i.includes('25\\\\,000')];})()")
    assert R['ics']==[True,True,True], R['ics']
    # el recordatorio de una compra a cuotas se repite solo las cuotas que faltan (Lentes: 3 después del pago de arriba; Celular: 10); el de la tarjeta, sin fin.
    # B2 (verificación 7): la cuota de octubre de Lentes ya está anotada, así que su recordatorio empieza el 20 de noviembre y avisa noviembre, diciembre y enero (la última)
    R['ics_count']=await pg.evaluate("(()=>{const ev=remindersICS().replace(/\\r\\n /g,'').split('BEGIN:VEVENT').slice(1);const f=n=>(ev.find(e=>e.includes('SUMMARY:Pagar '+n))||'').split('\\r\\n').filter(l=>l.startsWith('RRULE:')||l.startsWith('DTSTART:')).join(' ');return [f('Lentes'),f('Celular'),f('Tarjeta de crédito')];})()")
    assert R['ics_count']==['DTSTART:20261120T090000 RRULE:FREQ=MONTHLY;BYMONTHDAY=20;COUNT=3','DTSTART:20261005T090000 RRULE:FREQ=MONTHLY;BYMONTHDAY=5;COUNT=10','DTSTART:20261015T090000 RRULE:FREQ=MONTHLY;BYMONTHDAY=15'], R['ics_count']
    R['ok']=await pg.evaluate("""(()=>{const base=shared(),w=d=>Object.assign({},base,{debts:[d]});return [okShared(base),okFile(JSON.parse(JSON.stringify(S))),
      okShared(w({id:'a',name:'x',type:'cuotas',apr:12,min:1000,balance:3000,due:1,ins:0})),okShared(w({id:'a',name:'x',type:'cuotas',apr:0,min:0,balance:3000,due:1,ins:0})),
      okShared(w({id:'a',name:'x',type:'cuotas',apr:0,min:1000,balance:3000,due:1,ins:0})),okShared(w({id:'a',name:'x',apr:12,min:1000,balance:3000,due:1,ins:0})),okShared(w({id:'a',name:'x',type:'card',apr:12,min:1000,balance:3000,due:1,ins:0}))];})()""")
    assert R['ok']==[True,True,False,False,True,True,True], R['ok']
    # la fusión de tres vías conserva el tipo
    R['merge']=await pg.evaluate("(()=>{const b=[{id:'a',name:'x',type:'card',apr:12,min:1000,balance:3000,due:1,ins:0}],r=b.concat([{id:'c',name:'Zapatos',type:'cuotas',apr:0,min:15000,balance:45000,due:12,ins:0}]);return mergeList(b,b,r).map(d=>d.type);})()")
    assert R['merge']==['card','cuotas'], R['merge']
    # M4 (verificación 7): un teléfono pasa «Tienda» a compra a cuotas y el otro le cambia la tasa al mismo tiempo: la fusión no arma una compra a cuotas con tasa
    R['merge_tasa']=await pg.evaluate("""(()=>{const b=sample();b.debts=[{id:'d1',name:'Tienda',type:'card',balance:300000,apr:36,min:30000,due:5,ins:0}];
      const A=JSON.parse(JSON.stringify(b));A.debts[0].type='cuotas';A.debts[0].apr=0;const B2=JSON.parse(JSON.stringify(b));B2.debts[0].apr=30;
      const M=merge3(b,B2,A),M2=merge3(b,A,B2);return [M.debts[0].type,M.debts[0].apr,okShared(M),M2.debts[0].type,M2.debts[0].apr,okShared(M2)];})()""")
    assert R['merge_tasa']==['cuotas',0,True,'cuotas',0,True], R['merge_tasa']
    # M15 (verificación 8): un teléfono pasa «Tienda» a compra a cuotas (cuota ₡25,000) y el otro le pone mínimo 0 a la tarjeta: la fusión no arma una compra a cuotas sin cuota
    R['merge_min0']=await pg.evaluate("""(()=>{const b=sample();b.debts=[{id:'d1',name:'Tienda',type:'card',balance:300000,apr:36,min:30000,due:5,ins:0}];
      const A=JSON.parse(JSON.stringify(b));Object.assign(A.debts[0],{type:'cuotas',apr:0,min:25000,balance:250000});const B2=JSON.parse(JSON.stringify(b));B2.debts[0].min=0;
      const M=merge3(b,B2,A),M2=merge3(b,A,B2);return [M.debts[0].type,M.debts[0].min,M.debts[0].balance,okShared(M),M2.debts[0].type,M2.debts[0].min,M2.debts[0].balance,okShared(M2)];})()""")
    assert R['merge_min0']==['cuotas',25000,250000,True,'cuotas',25000,250000,True], R['merge_min0']
    R['errs_1']=errs; assert not errs, errs
    await ctx.close()

    # 6b · Tu plan dice lo que hace el motor (B8 y M18 de la verificación 6 del paso 4): la meta del mes y la siguiente salen del motor, no del orden de hoy
    ctx,pg,errs=await nueva()
    async def tuplan(debts,budget,method='snowball'):
      await pg.evaluate("(a)=>{S.debts=a.debts;S.payments=[];S.budget=a.budget;S.method=a.method;S.salary=700000;save();tab='debts';render();}",{'debts':debts,'budget':budget,'method':method}); await pg.wait_for_timeout(200)
      return await pg.evaluate("(()=>{const h=[];simulate(S.debts,S.budget,S.method,{hits:h});return {order:($('planOrder')||{textContent:''}).textContent,cmp:($('planCard').querySelector('.chips.order + .hint')||{textContent:''}).textContent,first:$('planCard').querySelectorAll('.chips.order,[data-action=method-info],[data-action=method]').length+($('planCard').textContent.includes('Cuál va primero')?1:0)+($('planCard').textContent.includes('Primero')?1:0),hits:h.map(l=>l.map(i=>S.debts[i].name)),rows:[...document.querySelectorAll('#splitCard .wz-row')].map(r=>r.textContent.replace(/\\s+/g,' ').trim())};})()")
    D=lambda i,n,ty,b,apr,m,due=15:dict(id=i,name=n,type=ty,balance=b,apr=apr,min=m,due=due,ins=0)
    # B8: el préstamo hace su última cuota este mes. v7.59 (6l S 8, P2 b): lo de más NUNCA va a una compra a cuotas, así que lo que sobra de este mes queda libre
    # (antes iba a Zapatos: ₡15,000 + ₡24,325) y Tu plan nombra al préstamo, la única que cobra intereses
    L1=[D('a','Préstamo del carro','loan',45000,18,50000,10),D('b','Zapatos','cuotas',45000,0,15000),D('c','Tele','cuotas',200000,0,20000,20)]
    for m in ('snowball','avalanche'):
      r=await tuplan(L1,105000,m); R[f'b8_{m}']=r
      assert r['hits'][0]==[] and any(x.startswith('Zapatoscuota · toca pagar el 15₡15,000') for x in r['rows']) and any(x.startswith('Teleacuota') or x.startswith('Telecuota · toca pagar el 20₡20,000') for x in r['rows']), r
      assert r['order']=='Terminás todo en unos 9 meses. Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.', r['order']  # v7.61 (spec cierre de v7.60, punto 9): sin «Primero…» ni «Queda en cero en 1 mes»; lo de más no va a nadie (hits[0]==[]), así que no sale «Lo de más va a»; el fin es el de Tele (10 cuotas)
      assert r['cmp']=='' and r['first']==0, r  # v7.61 (spec cierre de v7.60, punto 9): los dos órdenes dan el mismo plan: sin hint, chips, puerta, «Cuál va primero» ni «Primero»
    # B8 con un préstamo de la mamá al 0 %: después de Zapatos lo de más va a Tele (la más pequeña), no a Mamá como diría el orden de hoy
    r=await tuplan(L1[:1]+[D('m','Mamá','loan',300000,0,20000,5)]+L1[1:],125000); R['b8_mama']=r
    # v7.59 (P2 b): después del préstamo del carro, lo de más va a Mamá (préstamo al 0 %, NO es compra a cuotas) y nunca a Zapatos ni a Tele
    assert r['hits'][:4]==[['Mamá']]*4 and r['hits'][4:]==[[]]*6 and not any(x in ('Zapatos','Tele') for l in r['hits'] for x in l), r['hits']
    assert r['order']=='Lo de más va a Mamá. Terminás todo en unos 9 meses. Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.', r['order']  # v7.61 (spec cierre de v7.60, punto 9): antes: «Primero Mamá, la más pequeña sin contar las compras a cuotas…»
    assert r['cmp']=='' and r['first']==0, r  # v7.61 (spec cierre de v7.60, punto 9): los dos órdenes dan el mismo plan: nada del orden
    # M18: la tarjeta termina antes que Tele; v7.59 (P2 b): después lo de más queda libre, nunca va a Tele: las compras a cuotas «se terminan solas, con su cuota»
    r=await tuplan([D('t','Tarjeta','card',100000,36,5000,10),D('c','Tele','cuotas',200000,0,10000,20)],40000); R['m18_then']=r
    assert not any('Tele' in l for l in r['hits']) and r['hits'][4]==[] and r['order']=='Lo de más va a Tarjeta. Terminás todo en unos 19 meses. Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.', r  # v7.61 (spec cierre de v7.60, punto 9): antes: «Primero Tarjeta, la única que cobra intereses. Queda en cero en unos 4 meses.»; ahora el fin es el de Tele (20 cuotas)
    assert r['cmp']=='' and r['first']==0, r['cmp']  # v7.61 (spec cierre de v7.60, punto 9): nada del orden
    # B1 (verificación 7): la tarjeta termina en el mes 13. v7.59 (P2 b): lo que sobra ese mes ya no va a Refri y Tele; las compras a cuotas «se terminan solas, con su cuota»
    L4=[D('t','Tarjeta de crédito','card',800000,30,60135,15),D('z','Zapatos','cuotas',105000,0,15000,5),D('v','Tele','cuotas',160000,0,10000,20),D('r','Refri','cuotas',140000,0,10000,20),D('l','Lentes','cuotas',80000,0,10000,20)]
    for m in ('snowball','avalanche'):
      r=await tuplan(L4,111957,m); R[f'b1_{m}']=r
      assert not any(x in ('Refri','Tele','Zapatos','Lentes') for l in r['hits'] for x in l) and r['hits'][:12]==[['Tarjeta de crédito']]*12 and len(r['hits'])==16 and r['order']=='Lo de más va a Tarjeta de crédito. Terminás todo en unos 15 meses. Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.', r  # v7.61 (spec cierre de v7.60, punto 9): antes: «Primero Tarjeta de crédito, …»; el fin es el de Tele (16 cuotas)
      assert r['cmp']=='' and r['first']==0, r['cmp']  # v7.61 (spec cierre de v7.60, punto 9): nada del orden
    # y cuando ninguna compra recibe lo de más (todas terminan con su cuota antes que la tarjeta), sí «se terminan solas»
    r=await tuplan(L4[:2]+L4[4:],100000); R['b1_solas']=r
    assert not any(x in ('Zapatos','Lentes') for l in r['hits'] for x in l), r['hits']
    assert r['cmp']=='' and r['first']==0, r['cmp']  # v7.61 (spec cierre de v7.60, punto 9): nada del orden
    # M18 con dos deudas con intereses (una al 0 %): «mientras te quede una deuda con intereses», y la comparación aclara que no cuenta las compras a cuotas
    r=await tuplan([D('m','Mamá','loan',100000,0,10000,5),D('t','Tarjeta 2','card',90000,36.48,2951,10),D('c3','Compra 3','cuotas',120000,0,40000,12),D('c4','Compra 4','cuotas',90000,0,10000,20)],75537); R['m18_two']=r
    assert r['order'].startswith('Lo de más va a Tarjeta 2. Terminás todo en unos ') and r['order'].endswith(' Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.') and 'esas van solas' not in r['order'] and 'Primero' not in r['order'], r['order']  # v7.61 (spec cierre de v7.60, punto 9): antes: «Primero Tarjeta 2, la más pequeña sin contar las compras a cuotas…»
    assert r['cmp']=='' and r['first']==0, r['cmp']  # v7.61 (spec cierre de v7.60, punto 9): nada del orden
    await pg.evaluate("S.lang='en';save();render()")
    r=await tuplan([D('t','Card','card',100000,36,5000,10),D('c','TV','cuotas',200000,0,10000,20)],40000); R['m18_then_en']=r
    assert r['order']=='What you add on top goes to Card. Everything is paid in about 19 months. Your installment purchases charge no interest: they end on their own, with their installment.' and r['cmp']=='' and r['first']==0, r  # v7.61 (spec cierre de v7.60, punto 9): antes «First Card, the only one that charges interest…» y cmp_cuo_one; el fin es el de TV (20 cuotas)
    R['errs_1b']=errs; assert not errs, errs
    await ctx.close()

    # 6c · B2 (verificación 7): anotar la cuota del penúltimo mes no hace decir «última cuota este mes», y el .ics avisa la última cuota
    ICS="(n=>{const ev=remindersICS().replace(/\\r\\n /g,'').split('BEGIN:VEVENT').slice(1);return (ev.find(x=>x.includes('SUMMARY:Pagar '+n))||'').split('\\r\\n').filter(l=>l.startsWith('DTSTART:')||l.startsWith('RRULE:')).join(' ');})"
    async def pagar(pg,did,amt,fecha=None):
      await pg.evaluate(f"shPay('{did}',{amt})"); await pg.wait_for_timeout(300)
      if fecha: await pg.evaluate("document.querySelectorAll('#sheet details').forEach(x=>x.open=true)"); await pg.fill('#pDate',fecha)
      await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(800)
      await pg.evaluate("closeSheet(true);justPaid=false;tab='today';render()"); await pg.wait_for_timeout(300)
    # (a) 10 de octubre: Tele, 2 cuotas de ₡15,000 el día 5, paga la de octubre el 5 → le queda la de noviembre: Hoy no avisa; Deudas «falta 1»; el .ics avisa el 5 de noviembre
    ctx,pg,errs=await nueva(clock='2026-10-10T10:00:00-06:00')
    await pg.evaluate("S.debts=[{id:'t1',name:'Tarjeta',type:'card',balance:300000,apr:36,min:15000,due:15,ins:0},{id:'q1',name:'Tele',type:'cuotas',balance:30000,apr:0,min:15000,due:5,ins:0}];S.payments=[];S.budget=40000;S.planDone=true;save();tab='today';render()"); await pg.wait_for_timeout(300)
    await pagar(pg,'q1',15000,'2026-10-05')
    R['b2_a']=await pg.evaluate("[!!$('cuoCard'),(S.debts.find(d=>d.id==='q1')||{}).balance,cuoLeft(S.debts.find(d=>d.id==='q1')),cuoEnding().map(d=>d.name)]")
    R['b2_a_ics']=await pg.evaluate(ICS+"('Tele')")
    assert R['b2_a']==[False,15000,1,[]], R['b2_a']
    assert R['b2_a_ics']=='DTSTART:20261105T090000 RRULE:FREQ=MONTHLY;BYMONTHDAY=5;COUNT=1', R['b2_a_ics']
    await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(200)
    R['b2_a_fila']=await pg.evaluate("[...document.querySelectorAll('#cuoGroup ~ .row-btn')].map(e=>e.textContent.replace(/\\s+/g,' ').trim())")
    assert len(R['b2_a_fila'])==1 and 'falta 1' in R['b2_a_fila'][0], R['b2_a_fila']
    # en noviembre sí es la última: el aviso sale con la frase de siempre, y sigue después de pagarla
    await pg.clock.set_system_time('2026-11-02T10:00:00-06:00'); await pg.evaluate("render()"); await pg.wait_for_timeout(200)
    await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(200)
    R['b2_a_nov']=await pg.evaluate("($('cuoCard')||{}).textContent||''")
    assert 'Tele: última cuota este mes. Desde diciembre te quedan ₡15,000 más al mes.' in R['b2_a_nov'], R['b2_a_nov']
    await pagar(pg,'q1',15000)
    R['b2_a_nov_pagada']=await pg.evaluate("[(S.debts.find(d=>d.id==='q1')||{}).balance,($('cuoCard')||{}).textContent||'']")
    assert R['b2_a_nov_pagada'][0]==0 and 'Tele: última cuota este mes.' in R['b2_a_nov_pagada'][1], R['b2_a_nov_pagada']
    R['errs_b2a']=errs; assert not errs, errs
    await ctx.close()
    # (b) 10 de octubre, ejemplo + Tele (2 cuotas, día 20) pagada antes de su día: Hoy nombra solo a Zapatos; el .ics de Tele empieza el 20 de noviembre
    ctx,pg,errs=await nueva(clock='2026-10-10T10:00:00-06:00')
    await pg.evaluate("S.debts.push({id:'q9',name:'Tele',type:'cuotas',balance:30000,apr:0,min:15000,due:20,ins:0});S.budget+=15000;save();tab='today';render()"); await pg.wait_for_timeout(300)
    await pagar(pg,'q9',15000)
    R['b2_b']=await pg.evaluate("($('cuoCard')||{}).textContent||''"); R['b2_b_ics']=await pg.evaluate(ICS+"('Tele')")
    assert 'Zapatos: última cuota este mes. Desde noviembre te quedan ₡15,000 más al mes.' in R['b2_b'] and 'Tele' not in R['b2_b'], R['b2_b']
    assert R['b2_b_ics']=='DTSTART:20261120T090000 RRULE:FREQ=MONTHLY;BYMONTHDAY=20;COUNT=1', R['b2_b_ics']
    # sin anotar la cuota de este mes, el .ics de una compra a cuotas empieza este mes, como antes (Lentes, día 20: 4 cuotas desde el 20 de octubre);
    # Refri (día 5) ya tiene anotada la de octubre: 7 cuotas desde el 5 de noviembre
    R['b2_b_otras']=await pg.evaluate("[['Lentes','Refri'].map(n=>(d=>[monthRegular(d).length,cuoLeft(d)])(S.debts.find(d=>d.name===n))),"+ICS+"('Lentes'),"+ICS+"('Refri')]")
    assert R['b2_b_otras']==[[[0,4],[1,7]],'DTSTART:20261020T090000 RRULE:FREQ=MONTHLY;BYMONTHDAY=20;COUNT=4','DTSTART:20261105T090000 RRULE:FREQ=MONTHLY;BYMONTHDAY=5;COUNT=7'], R['b2_b_otras']
    R['errs_b2b']=errs; assert not errs, errs
    await ctx.close()
    # (c) M3 (verificación 7), cambiado en v7.59 (6l S 8, P2 b): solo compras a cuotas; lo de más ya no deja a Lentes en cero («con esto queda en cero»): el aviso nombra solo a Zapatos, cuya última cuota es esta
    ctx,pg,errs=await nueva()
    await pg.evaluate("S.debts=S.debts.filter(d=>d.id==='k4'||d.id==='k5');S.payments=S.payments.filter(p=>p.debt==='k4'||p.debt==='k5');S.budget=mins()+75000;save();tab='today';render()"); await pg.wait_for_timeout(300)
    R['m3']=await pg.evaluate("[($('cuoCard')||{}).textContent||'',monthPayments().filter(x=>x.clears).map(x=>x.d.name)]")
    assert 'Zapatos: última cuota este mes. Desde noviembre te quedan ₡15,000 más al mes.' in R['m3'][0] and 'Lentes' not in R['m3'][0] and sorted(R['m3'][1])==['Zapatos'], R['m3']
    # sin lo de más, solo Zapatos
    await pg.evaluate("S.budget=mins();save();render()"); await pg.wait_for_timeout(200)
    R['m3_sin_mas']=await pg.evaluate("($('cuoCard')||{}).textContent||''"); assert 'Zapatos: última cuota este mes.' in R['m3_sin_mas'], R['m3_sin_mas']
    R['errs_m3']=errs; assert not errs, errs
    await ctx.close()

    # 6d · B5 (verificación 8): con el día de cobro ya pasado y la cuota de este mes sin anotar, esa cuota sigue pendiente en todas partes:
    # «Termina en» (paso 1 y hoja), el aviso de Hoy, la lista del mes, el paso 5, el motor y el .ics dicen el mismo mes.
    # El .ics ya no puede recordar la de este mes: avisa las demás desde el mes que viene (COUNT = cuotas que faltan − 1); si era la única, no lleva evento.
    def ics_last(line):   # mes de la última cuota que avisa el .ics: DTSTART + COUNT − 1
      import re
      m=re.search(r'DTSTART:(\d{4})(\d{2})\d{2}T.*COUNT=(\d+)',line); y,mo,c=int(m.group(1)),int(m.group(2)),int(m.group(3)); k=(mo-1)+c-1
      return (y+k//12,k%12+1)
    # (a) Armá tu plan el 10 de octubre, solo compras a cuotas: Zapatos (₡15,000 × 3, día 5) y Tele (₡20,000 × 6, día 25)
    ctx,pg,errs=await nueva(430,900,clock='2026-10-10T10:00:00-06:00')
    await pg.evaluate("S.debts=[];S.payments=[];S.budget=0;S.planDone=false;save();tab='debts';render();wizOpen();render()"); await pg.wait_for_timeout(250)
    await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(300)
    b5={}
    for nm,q,n,due in [('Zapatos',15000,3,5),('Tele',20000,6,25)]:
      await pg.click('#wType [data-v=cuotas]'); await pg.fill('#wName',nm); await pg.fill('#wMin',str(q)); await pg.fill('#wLeft',str(n)); await pg.select_option('#wDue',str(due)); await pg.wait_for_timeout(150)
      b5['paso1_'+nm]=await pg.evaluate("$('wCuoR').textContent")
      await pg.click('.wiz [data-action=wiz-add]'); await pg.wait_for_timeout(250)
    await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(250)
    # cierre de v7.59 (A, 8 oct): con solo compras a cuotas Armá tu plan no pregunta cuánto más se puede pagar: del paso 1 pasa al 3 (antes: paso 2, «Nada por ahora», paso 3)
    assert await pg.evaluate("wiz.step")==3 and await pg.evaluate("!document.getElementById('wBudget')"), await pg.evaluate("wiz.step")
    await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(300)
    if await pg.query_selector('.wiz [data-action=wiz-choose]'): await pg.click('.wiz [data-action=wiz-choose]'); await pg.wait_for_timeout(300)
    b5['paso5']=await pg.evaluate(CERO5+".join(' ')")
    b5['paso5_lista']=await pg.evaluate("[...document.querySelectorAll('#view .wz-row')].map(e=>e.textContent.replace(/\\s+/g,' ').trim())")
    await pg.click('[data-action=wiz-finish]'); await pg.wait_for_timeout(800)
    await pg.evaluate("closeSheet(true);justPaid=false;tab='today';render()"); await pg.wait_for_timeout(300)
    b5['ics']=await pg.evaluate("["+ICS+"('Zapatos'),"+ICS+"('Tele')]")
    b5['motor']=await pg.evaluate("(R=>S.debts.map(d=>[d.name,R.payoff[d.id],monthRegular(d).length]))(simulate(S.debts,S.budget,S.method))")
    R['b5_a']=b5
    assert b5['paso1_Zapatos']=='Te faltan ₡45,000. Termina en diciembre de 2026.', b5   # octubre (pendiente), noviembre, diciembre
    assert b5['paso1_Tele']=='Te faltan ₡120,000. Termina en marzo de 2027.', b5        # su día todavía no llegó: de octubre a marzo con su cuota
    assert 'Zapatos queda en cero en diciembre de 2026' in b5['paso5'], b5   # v7.60.2 · antes «… en 3 meses (diciembre de 2026).»: los 3 meses los siguen diciendo el motor (['Zapatos',3,0]) y el paso 1
    assert any(r.startswith('Zapatos') and '₡15,000' in r for r in b5['paso5_lista']), b5   # la lista del mes la cobra en octubre
    assert b5['ics']==['DTSTART:20261105T090000 RRULE:FREQ=MONTHLY;BYMONTHDAY=5;COUNT=2','DTSTART:20261025T090000 RRULE:FREQ=MONTHLY;BYMONTHDAY=25;COUNT=6'], b5
    assert ics_last(b5['ics'][0])==(2026,12) and ['Zapatos',3,0] in b5['motor'], b5   # el .ics, el paso 1, el paso 5 y el motor: diciembre
    R['errs_b5a']=errs; assert not errs, errs
    await ctx.close()
    # (b) hoja de Deudas el 10 de octubre: Tele, ₡15,000, falta 1, día 5, sin anotar → termina este mes en todas partes; el .ics no la avisa. En español y en inglés
    # unión con el carril 1: la lista del mes vive en su hoja (Hoy A, shMonth) y la fila dice «toca pagar el 5» (G0)
    # K345 (2 dic): el reloj es el 10 oct y el día 5 ya pasó: en la v8 la fila dice «tocaba pagar el 5» / «was due the 5th» (6v8.86 T1, K151; Wil 25 nov 14:34:08Z, «Sí, los dos»)
    for lang,linea,aviso,lista,rotulo in [('es','Te faltan ₡15,000. Termina en octubre de 2026.','Tele: última cuota este mes. Desde noviembre te quedan ₡15,000 más al mes.','tocaba pagar el 5','¿Cuántas cuotas faltan, contando la de este mes?'),
                                   ('en','You still owe ₡15,000. It ends in October 2026.','Tele: last installment this month. From November on you have ₡15,000 more a month.','was due the 5th',"How many installments are left, counting this month's?")]:
      ctx,pg,errs=await nueva(390,844,lang,clock='2026-10-10T10:00:00-06:00')
      await pg.evaluate("S.debts=[{id:'t1',name:'Tarjeta',type:'card',balance:300000,apr:36,min:15000,due:15,ins:0}];S.payments=[];S.budget=25000;S.planDone=true;save();tab='debts';render()"); await pg.wait_for_timeout(250)
      await pg.click('#view .add[data-action=edit]'); await pg.wait_for_timeout(400)
      await pg.click('#dType [data-v=cuotas]'); await pg.fill('#dName','Tele'); await pg.fill('#dMin','15000'); await pg.fill('#dLeft','1'); await pg.select_option('#dDue','5'); await pg.wait_for_timeout(150)
      hl=await pg.evaluate("$('dCuoR').textContent")
      R['b5_b_rotulo_'+lang]=await pg.evaluate("document.querySelector('label[for=dLeft]').textContent")   # la caja dice que la de este mes cuenta (texto para Wilmer)
      assert R['b5_b_rotulo_'+lang]==rotulo, R['b5_b_rotulo_'+lang]
      await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(600)
      await pg.evaluate("closeSheet(true);justPaid=false;tab='today';render()"); await pg.wait_for_timeout(300)
      r=[hl,await pg.evaluate("($('cuoCard')||{}).textContent||''"),await pg.evaluate("(shMonth(),(x=>(closeSheet(true),x))([...document.querySelectorAll('#sheetBody #payList .mp-row')].map(e=>e.textContent.replace(/\\s+/g,' ').trim()).filter(s=>/Tele/.test(s))))"),
         await pg.evaluate(ICS+"('Tele')"),await pg.evaluate("(c=>[c.split('BEGIN:VEVENT').length,c.split('END:VEVENT').length])(remindersICS())"),
         await pg.evaluate("(d=>{shDebt(d.id);const x=$('dCuoR').textContent;closeSheet(true);return x})(S.debts.find(d=>d.name==='Tele'))")]
      R['b5_b_'+lang]=r
      assert r[0]==linea and r[5]==linea, r
      assert aviso in r[1], r
      assert len(r[2])==1 and lista in r[2][0], r
      assert r[3]=='' and r[4][0]==r[4][1]==3, r   # sin evento de Tele; quedan el de la tarjeta y el del día de pago, completos
      R['errs_b5b_'+lang]=errs; assert not errs, errs
      await ctx.close()
    # (c) el ejemplo «Compras a cuotas» sin tocar nada: el 21 de octubre Lentes (día 20, sin anotar, 4 cuotas) termina en enero en la hoja, en Armá tu plan, en el motor y en el .ics;
    # el 29 de octubre Zapatos (día 28, sin anotar, 1 cuota) termina en octubre: Hoy avisa, la lista la cobra y el .ics ya no la recuerda
    for clk in ('2026-10-21','2026-10-29'):
      ctx,pg,errs=await nueva(390,844,clock=clk+'T10:00:00-06:00')
      r=await pg.evaluate("""(()=>{const R=simulate(S.debts,S.budget,S.method),o={};['k4','k5'].forEach(id=>{const d=S.debts.find(x=>x.id===id);shDebt(id);const h=$('dCuoR').textContent;closeSheet(true);
        o[d.name]={pagada:monthRegular(d).length,falta:cuoLeft(d),hoja:h,motor:monthsLabel(R.payoff[id])};});return o;})()""")
      r['aviso']=await pg.evaluate("cuoEnding().map(d=>d.name)")
      r['ics']=await pg.evaluate("["+ICS+"('Zapatos'),"+ICS+"('Lentes')]")
      r['lista']=await pg.evaluate("monthPayments().filter(x=>x.d.type==='cuotas'&&!x.paid).map(x=>[x.d.name,x.amount])")
      R['b5_c_'+clk]=r
      assert r['Lentes']=={'pagada':0,'falta':4,'hoja':'Te faltan ₡100,000. Termina en enero de 2027.','motor':'en 3 meses (enero de 2027)'}, r
      assert r['ics'][1]=='DTSTART:20261120T090000 RRULE:FREQ=MONTHLY;BYMONTHDAY=20;COUNT=3' and ics_last(r['ics'][1])==(2027,1), r
      assert ['Lentes',25000] in r['lista'] and ['Zapatos',15000] in r['lista'] and r['aviso']==['Zapatos'], r
      if clk=='2026-10-29':
        assert r['Zapatos']=={'pagada':0,'falta':1,'hoja':'Te faltan ₡15,000. Termina en octubre de 2026.','motor':'este mes (octubre de 2026)'} and r['ics'][0]=='', r
      else:
        assert r['Zapatos']['hoja']=='Te faltan ₡15,000. Termina en octubre de 2026.' and r['ics'][0]=='DTSTART:20261028T090000 RRULE:FREQ=MONTHLY;BYMONTHDAY=28;COUNT=1', r   # su día todavía no llegó
      R['errs_b5c_'+clk]=errs; assert not errs, errs
      await ctx.close()

    # (d) con la cuota de este mes ya anotada, el paso 5 cuenta desde el mes que viene, igual que «Termina en», Hoy y el .ics (10 de octubre; Tele, día 5, pagada el 5).
    # El préstamo pagado este mes también: 2 pagos que faltan son noviembre y diciembre. Y «Terminás todo» mira la última en terminar, aunque esté pagada este mes.
    ctx,pg,errs=await nueva(430,900,clock='2026-10-10T10:00:00-06:00')
    for caso,debts,pays,budget,esp1,esp5 in [
      ('tele',"[{id:'t1',name:'Tarjeta',type:'card',balance:300000,apr:36,min:15000,due:15,ins:0},{id:'q1',name:'Tele',type:'cuotas',balance:15000,apr:0,min:15000,due:5,ins:0}]","[{id:'p1',debt:'q1',date:'2026-10-05',total:15000,interest:0,ins:0}]",40000,
       'Te faltan ₡15,000. Termina en noviembre de 2026.',['Tele queda en cero en noviembre de 2026']),
      ('prestamo',"[{id:'l1',name:'Préstamo',type:'loan',balance:30000,apr:0,min:15000,due:5,ins:0},{id:'t1',name:'Tarjeta',type:'card',balance:300000,apr:36,min:15000,due:15,ins:0}]","[{id:'p1',debt:'l1',date:'2026-10-05',total:15000,interest:0,ins:0}]",30000,
       None,['Préstamo queda en cero en diciembre de 2026']),
      ('ultima_pagada',"[{id:'q1',name:'Tele',type:'cuotas',balance:45000,apr:0,min:15000,due:5,ins:0},{id:'q2',name:'Lentes',type:'cuotas',balance:50000,apr:0,min:25000,due:20,ins:0}]","[{id:'p1',debt:'q1',date:'2026-10-05',total:15000,interest:0,ins:0}]",40000,
       'Te faltan ₡45,000. Termina en enero de 2027.',['Lentes queda en cero en noviembre de 2026','Terminás ene. 2027 en 3 meses'])]:   # v7.60.2 · mismas fechas, en las cajitas nuevas · v7.61 (F2, fecha quieta): N cuenta este mes (oct., nov., dic. y ene.: 4), la fecha no cambia
      await pg.evaluate(f"closeSheet(true);wiz=null;S.debts={debts};S.payments={pays};S.budget={budget};S.planDone=true;save();tab='debts';render();wizOpen();render()"); await pg.wait_for_timeout(250)
      await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(300)
      r={}
      i=await pg.evaluate("wiz.debts.findIndex(d=>d.type==='cuotas'&&monthRegular(d).length)")
      if i>=0:
        await pg.click(f'.wiz [data-action=wiz-edit][data-i="{i}"]'); await pg.wait_for_timeout(300)
        r['paso1']=await pg.evaluate("$('wCuoR').textContent"); await pg.click('.wiz [data-action=wiz-add]'); await pg.wait_for_timeout(250)
      await pg.evaluate("wiz.step=5;render()"); await pg.wait_for_timeout(300)
      r['paso5']=await pg.evaluate(P5+".join(' ')")
      R['b5_d_'+caso]=r
      assert r.get('paso1')==esp1, r
      assert all(x in r['paso5'] for x in esp5), r
      await pg.evaluate("wiz=null;render()")
    R['errs_b5d']=errs; assert not errs, errs
    await ctx.close()

    # (e) B6 (verificación 3 del paso de cuotas): una deuda que ya quedó en cero este mes con su pago anotado no corre la fecha final (10 de octubre).
    # Todo lo demás termina este mes: la línea del paso 2 y «Terminás todo» del paso 5 dicen octubre, igual que «… queda en cero». Con una compra a cuotas, una tarjeta
    # o un préstamo en cero. Control: la que tiene su pago anotado y todavía saldo sí corre un mes (SUPUESTO 33): noviembre.
    ctx,pg,errs=await nueva(430,900,clock='2026-10-10T10:00:00-06:00')
    Q="{id:'q1',name:'Lentes',type:'cuotas',balance:25000,apr:0,min:25000,due:20,ins:0},{id:'q2',name:'Tele',type:'cuotas',balance:20000,apr:0,min:20000,due:25,ins:0}"
    for caso,debts,pays,budget,mes,esp5 in [
      ('cuotas_cero',"[{id:'q0',name:'Zapatos',type:'cuotas',balance:0,apr:0,min:15000,due:5,ins:0},"+Q+"]","[{id:'p0',debt:'q0',date:'2026-10-05',total:15000,interest:0,ins:0}]",45000,'octubre',
       ['Tele queda en cero en octubre de 2026','Terminás oct. 2026 este mes']),
      ('cuotas_cero_una',"[{id:'q0',name:'Zapatos',type:'cuotas',balance:0,apr:0,min:15000,due:5,ins:0},{id:'q1',name:'Lentes',type:'cuotas',balance:25000,apr:0,min:25000,due:20,ins:0}]",
       "[{id:'p0',debt:'q0',date:'2026-10-05',total:15000,interest:0,ins:0}]",25000,'octubre',['Terminás oct. 2026 este mes']),   # v7.60.2 · con UNA sola deuda con saldo no sale la cajita «queda en cero» (la de arriba, «Terminás», dice lo mismo: octubre, 1 mes)
      ('tarjeta_cero',"[{id:'t0',name:'Tarjeta',type:'card',balance:0,apr:36,min:20000,due:3,ins:0},"+Q+"]","[{id:'p0',debt:'t0',date:'2026-10-03',total:20000,interest:0,ins:0}]",45000,'octubre',
       ['Tele queda en cero en octubre de 2026','Terminás oct. 2026 este mes']),
      ('prestamo_cero',"[{id:'l0',name:'Préstamo',type:'loan',balance:0,apr:18,min:30000,due:2,ins:0},{id:'t1',name:'Tarjeta',type:'card',balance:20000,apr:36,min:20600,due:22,ins:0},{id:'q2',name:'Tele',type:'cuotas',balance:20000,apr:0,min:20000,due:25,ins:0}]",
       "[{id:'p0',debt:'l0',date:'2026-10-02',total:30000,interest:400,ins:0}]",40600,'octubre',['Tarjeta queda en cero en octubre de 2026','Terminás oct. 2026 este mes']),
      ('control_con_saldo',"[{id:'q1',name:'Lentes',type:'cuotas',balance:25000,apr:0,min:25000,due:20,ins:0},{id:'q2',name:'Tele',type:'cuotas',balance:20000,apr:0,min:20000,due:5,ins:0}]",
       "[{id:'p0',debt:'q2',date:'2026-10-05',total:20000,interest:0,ins:0}]",45000,'noviembre',['Lentes queda en cero en octubre de 2026','Terminás nov. 2026 en 1 mes'])]:   # v7.61 (spec cierre de v7.60, punto 6 y F2): la base es el 1.º del mes (Tele debía ₡40,000: octubre y noviembre) y N cuenta este mes: «en 2 meses», no «en 1 mes»
      await pg.evaluate(f"closeSheet(true);wiz=null;S.debts={debts};S.payments={pays};S.budget={budget};S.planDone=true;save();tab='debts';render();wizOpen();render()"); await pg.wait_for_timeout(250)
      await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(250); await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(250)
      r={}
      if await pg.evaluate("wiz.step")==2:
        await pg.fill('#wBudget','0'); await pg.wait_for_timeout(200); r['paso2']=await pg.evaluate("($('wBudgetR')||{}).textContent||''")
        await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(250)
      else: r['paso2']=None   # cierre de v7.59 (A, 8 oct): con solo compras a cuotas Armá tu plan no pasa por el paso 2: del 1 al 3
      await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(300)
      if await pg.query_selector('.wiz [data-action=wiz-choose]'): await pg.click('.wiz [data-action=wiz-choose]'); await pg.wait_for_timeout(300)
      r['step']=await pg.evaluate("wiz&&wiz.step")
      r['paso5']=await pg.evaluate(P5)
      R['b6_'+caso]=r
      solo_cuotas=caso in ('cuotas_cero','cuotas_cero_una','tarjeta_cero','control_con_saldo')   # tarjeta_cero: la tarjeta ya está en ₡0, lo único vivo son compras a cuotas
      assert r['step']==5 and (r['paso2'] is None if solo_cuotas else r['paso2']==f'Pagando ₡{budget:,} al mes, terminás este mes ({mes} de 2026).'), r
      # cierre de v7.60 (D1, 8 oct): con solo compras a cuotas y DOS que quedan en cero el mismo mes, ninguna es «la primera»: «{name} queda en cero en…» no sale (solo «Terminás todo…»).
      # Con una sola viva (cuotas_cero_una) se queda; el empate se mira en el motor, no en el orden en que aparecen
      # v7.60.2: «Terminás {mes} en N meses» (la cajita de arriba) sale siempre; «{name} queda en cero…» (la cajita final) no sale con una sola deuda con saldo (cuotas_cero_una) ni con el empate
      empate=caso in ('cuotas_cero','tarjeta_cero');   # v7.61 (spec F2, aclaración del 15 oct): la cajita sale del plan desde la base del mes, el mismo de «Terminás nov. 2026»; ahí control_con_saldo no empata: Lentes termina en octubre y Tele (₡40,000 el 1.º) en noviembre
      esp=[x for x in esp5 if not empate or x.startswith('Terminás ')]
      assert all(any(x in s for s in r['paso5']) for x in esp) and (len(esp)>1 or empate or not any('queda en cero' in s for s in r['paso5'])), r
      assert not empate or not any('queda en cero' in s for s in r['paso5']), r
      assert any(s.startswith('Terminás ') and ({'octubre':'oct.','noviembre':'nov.'}[mes]+' 2026 '+('en 1 mes' if caso=='control_con_saldo' else 'este mes')) in s for s in r['paso5']), r   # v7.61 (F2): el control cuenta este mes (octubre y noviembre = 2 meses del plan); en los otros cuatro todo termina este mes · v7.113 (6bl.3): N de calendario, «en 1 mes» y «este mes»   # v7.60.2 · «Terminás todo» dice el mes de la última deuda con saldo (octubre, o noviembre si su pago de este mes ya está anotado)
      await pg.evaluate("wiz=null;render()")
    R['errs_b6']=errs; assert not errs, errs
    await ctx.close()

    # (f) B7 (verificación 3 del paso de cuotas): la última cuota pagada a medias. Ejemplo «Compras a cuotas», 15 de octubre: Zapatos (₡15,000, falta 1, día 28) recibe ₡7,500.
    # Lo que falta es del mes que viene en todas partes: Hoy no avisa, y la hoja, el .ics, el motor y el paso 5 dicen noviembre. Al anotar la otra mitad queda en cero y Hoy avisa.
    # Si la otra mitad no se anota, en noviembre todo dice noviembre y Hoy avisa. En español y en inglés.
    ICS2="(n=>{const ev=remindersICS().replace(/\\r\\n /g,'').split('BEGIN:VEVENT').slice(1);return (ev.find(x=>x.includes('SUMMARY:Pagar '+n)||x.includes('SUMMARY:Pay '+n))||'').split('\\r\\n').filter(l=>l.startsWith('DTSTART:')||l.startsWith('RRULE:')).join(' ');})"   # como ICS, también en inglés («Pay …»)
    # v7.114 · spec 6bs.3 (N5): todos los avisos de la compra en el archivo, con UID, RRULE y DESCRIPTION sin los escapes del .ics
    ICS3="(n=>remindersICS().replace(/\\r\\n /g,'').split('BEGIN:VEVENT').slice(1).filter(x=>x.includes('SUMMARY:Pagar '+n)||x.includes('SUMMARY:Pay '+n)).map(x=>x.split('BEGIN:VALARM')[0].split('\\r\\n').filter(l=>/^(UID|RRULE|DESCRIPTION):/.test(l)).join(' ').replace(/\\\\,/g,',')))"
    # v7.116 · spec 6bx.2 y 116-Q42: el ejemplo «cuotas» cargado en inglés trae «Shoes» (k4), no «Zapatos»; la compra se busca por el nombre del idioma
    ZAP={'es':'Zapatos','en':'Shoes'}
    async def leer_b7(pg,nom='Zapatos'):
      await pg.evaluate("closeSheet(true);justPaid=false;wiz=null;tab='today';render()"); await pg.wait_for_timeout(300)
      r={'saldo':await pg.evaluate("(d=>[d.balance,cuoLeft(d),monthRegular(d).length])(S.debts.find(d=>d.id==='k4'))"),'hoy':await pg.evaluate("($('cuoCard')||{}).textContent||''"),
         'ics':await pg.evaluate(ICS2+f"('{nom}')"),'ics3':await pg.evaluate(ICS3+f"('{nom}')"),'motor':await pg.evaluate("(R=>debtEndLabel(S.debts.find(d=>d.id==='k4'),R))(simulate(S.debts,S.budget,S.method))")}
      await pg.evaluate("shDebt('k4')"); await pg.wait_for_timeout(400); r['hoja']=await pg.evaluate("($('dCuoR')||{}).textContent||''"); await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
      await pg.evaluate("tab='debts';render();wizOpen();render()"); await pg.wait_for_timeout(250)
      for _ in range(8):
        if await pg.query_selector('[data-action=wiz-finish]'): break
        if await pg.query_selector('.wiz [data-action=wiz-choose]'): await pg.click('.wiz [data-action=wiz-choose]'); await pg.wait_for_timeout(300); continue
        await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(250)
      n=json.dumps(nom); r['paso5']=await pg.evaluate(CERO5+f".filter(s=>s.startsWith({n}+' queda en cero')||s.startsWith({n}+' reaches zero'))")   # v7.116 · 116-Q42: el nombre del idioma   # v7.60.2 · la cajita final .wz-zero («Zapatos queda en cero en {mes de año}»)
      await pg.evaluate("wiz=null;tab='today';render()"); await pg.wait_for_timeout(200)
      return r
    async def media(pg,monto=7500):
      await pg.evaluate("closeSheet(true);tab='today';render();shPay('k4',15000)"); await pg.wait_for_timeout(400)
      await pg.fill('#pTotal',str(monto)); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(800)
    # v7.59 (6l S, P6 a, cambia 6l F): con la última cuota pagada a medias, el resto es de ESTE mes: Hoy sigue avisando que termina este mes, y la hoja, el motor, el .ics y el paso 5 dicen octubre
    for lang,aviso,mes5,hoja in [('es','Zapatos: última cuota este mes.','este mes (octubre de 2026)','Te faltan ₡7,500. Termina en octubre de 2026.'),
                                 ('en','Shoes: last installment this month.','this month (October 2026)','You still owe ₡7,500. It ends in October 2026.')]:   # v7.116 · 116-Q42: «Shoes» en inglés
      ctx,pg,errs=await nueva(430,900,lang,clock='2026-10-15T10:00:00-06:00')
      R['b7_nombre_'+lang]=await pg.evaluate("S.debts.find(d=>d.id==='k4').name"); assert R['b7_nombre_'+lang]==ZAP[lang], R['b7_nombre_'+lang]   # v7.116 · 6bx.2: el nombre de la tabla, según el idioma al cargar
      r=await leer_b7(pg,ZAP[lang]); assert aviso in r['hoy'] and r['saldo']==[15000,1,0], r   # antes de pagar: termina este mes
      await media(pg); r=await leer_b7(pg,ZAP[lang]); R['b7_media_'+lang]=r
      assert r['saldo']==[7500,1,1] and aviso in r['hoy'], r
      assert r['hoja']==hoja and r['motor']==mes5 and r['ics']=='DTSTART:20261028T090000' and any(mes5.split('(')[1].rstrip(')') in s for s in r['paso5']), r
      # v7.114 · spec 6bs.3 punto 1 (N5; cambia lo de v7.59, que era un RRULE con COUNT=1 y «₡15,000»): el mes a medias lleva UN aviso aparte, sin RRULE, con el mes en el UID y lo que falta de ese mes (₡7,500)
      assert len(r['ics3'])==1 and r['ics3'][0].startswith('UID:homecoming-k4-202610@homecoming.app DESCRIPTION:') and '₡7,500' in r['ics3'][0] and '₡15,000' not in r['ics3'][0] and 'RRULE' not in r['ics3'][0], r   # v7.60.2 · la fecha de mes5 («octubre de 2026» / «October 2026»), que es lo que dice la cajita
      if lang=='es':
        await media(pg); r=await leer_b7(pg,ZAP[lang]); R['b7_entera']=r   # la otra mitad: queda en cero y ahora sí termina este mes
        assert r['saldo']==[0,0,2] and aviso in r['hoy'] and r['ics']=='', r
      R['errs_b7_'+lang]=errs; assert not errs, errs
      await ctx.close()
    ctx,pg,errs=await nueva(430,900,clock='2026-10-15T10:00:00-06:00')
    await media(pg); await pg.clock.set_system_time('2026-11-03T10:00:00-06:00'); await pg.evaluate("render()"); await pg.wait_for_timeout(200)
    r=await leer_b7(pg); R['b7_noviembre']=r   # la otra mitad no se anotó: en noviembre es la última, en todas partes
    assert r['saldo']==[7500,1,0] and 'Zapatos: última cuota este mes. Desde diciembre' in r['hoy'] and r['hoja']=='Te faltan ₡7,500. Termina en noviembre de 2026.' and r['motor']=='este mes (noviembre de 2026)', r
    assert r['ics']=='DTSTART:20261128T090000' and any('noviembre de 2026' in s for s in r['paso5']), r
    # v7.114 · spec 6bs.3 punto 5 (N5): en noviembre lo que queda (₡7,500) es el último pago y dice otro monto que la cuota: aviso aparte en noviembre, sin RRULE, con «₡7,500»
    assert len(r['ics3'])==1 and r['ics3'][0].startswith('UID:homecoming-k4-202611@homecoming.app DESCRIPTION:') and '₡7,500' in r['ics3'][0] and '₡15,000' not in r['ics3'][0] and 'RRULE' not in r['ics3'][0], r   # v7.60.2 · antes «1 mes (noviembre de 2026)»
    R['errs_b7_nov']=errs; assert not errs, errs
    await ctx.close()

    # 7 · paso 1 de Armá tu plan: tres cajas, saldo derivado, mes de la última cuota, editar y error sin cuotas; a 320 nada se sale
    for W in (390,320):
      ctx,pg,errs=await nueva(W)
      await pg.evaluate("wizOpen();render()"); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(300)
      await pg.click('#wType [data-v=cuotas]'); await pg.wait_for_timeout(100)
      vis=await pg.evaluate("['wBalWrap','wAprWrap','wLeftWrap','wInsWrap','wCuoNote','wUnk'].map(k=>getComputedStyle($(k)).display!=='none'&&$(k).offsetParent!==null)")
      R[f'wiz_vis_{W}']=vis; assert vis==[False,False,True,False,True,False], vis
      R[f'wiz_labels_{W}']=await pg.evaluate("[$('wMinL').textContent,$('wDueL').textContent,$('wTypeH').textContent,$('wCuoNote').textContent]")
      assert R[f'wiz_labels_{W}'][0]=='¿Cuánto pagás al mes?' and R[f'wiz_labels_{W}'][1]=='¿Qué día te la cobran?' and R[f'wiz_labels_{W}'][2]=='Pagás lo mismo cada mes hasta que se acaba. Con intereses, es Préstamo.' and R[f'wiz_labels_{W}'][3]=='Anotala solo si no viene en el pago de tu tarjeta.'   # v7.65 · spec 6n.9, anexo A n.º 51 y 55 · spec 6l T2 (antes: «Credix» en la ayuda y «Si esta cuota ya viene dentro del pago mínimo…»)
      await pg.fill('#wName','Celular'); await pg.fill('#wMin','40,000'); await pg.fill('#wLeft','10'); await pg.select_option('#wDue','5'); await pg.wait_for_timeout(100)
      R[f'wiz_calc_{W}']=await pg.evaluate("$('wCuoR').textContent")
      assert R[f'wiz_calc_{W}']=='Te faltan ₡400,000. Termina en julio de 2027.', R[f'wiz_calc_{W}']   # 1 de octubre: la del 5 cae este mes; 10 cuotas → julio
      R[f'wiz_overflow_{W}']=await pg.evaluate("[document.documentElement.scrollWidth,[...document.querySelectorAll('#view input,#view button,#view .seg')].filter(e=>e.getBoundingClientRect().right>innerWidth+.5||e.getBoundingClientRect().left<-.5).length]")
      assert R[f'wiz_overflow_{W}']==[W,0], R[f'wiz_overflow_{W}']
      await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(300)
      d=await pg.evaluate("wiz.debts[wiz.debts.length-1]")
      assert d['type']=='cuotas' and d['balance']==400000 and d['apr']==0 and d['min']==40000 and d['due']==5 and d['ins']==0 and not d['aprUnknown'], d
      # editar: las tres cajas vuelven llenas y cambiar las cuotas cambia el saldo
      await pg.click('.wz-item:last-of-type .wz-ed'); await pg.wait_for_timeout(300)
      R[f'wiz_fill_{W}']=await pg.evaluate("[document.querySelector('#wType .on').dataset.v,$('wMin').value,$('wLeft').value,$('wDue').value]")
      assert R[f'wiz_fill_{W}']==['cuotas','40,000','10','5'], R[f'wiz_fill_{W}']   # 6l M (v7.60): la cuota se ve con coma de miles; las cuotas que faltan y el día, como siempre
      await pg.fill('#wLeft','9'); await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(300)
      assert await pg.evaluate("wiz.debts[wiz.debts.length-1].balance")==360000
      # sin cuotas que faltan: error propio, no se agrega
      n=await pg.evaluate("wiz.debts.length")
      await pg.click('#wType [data-v=cuotas]'); await pg.fill('#wName','Ropa'); await pg.fill('#wMin','20000'); await pg.select_option('#wDue','3'); await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(200)
      R[f'wiz_err_{W}']=await pg.evaluate("[$('wErr').textContent,wiz.debts.length]")
      assert R[f'wiz_err_{W}']==['Falta cuántas cuotas quedan.',n], R[f'wiz_err_{W}']
      # el paso 2 suma la cuota a «esos {mins}»
      await pg.fill('#wLeft','6'); await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(200); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(300)
      R[f'wiz_mins_{W}']=await pg.evaluate("[wizMins(),$('view').textContent.includes(money(wizMins()))]")
      assert R[f'wiz_mins_{W}'][1], R[f'wiz_mins_{W}']
      # con una sola deuda con interés y compras a cuotas, no hay paso 4 (nada que elegir): del paso 3 al 5 y atrás al 3
      await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(300); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(300)
      R[f'wiz_skip4_{W}']=await pg.evaluate("[wiz.step,wiz.debts.filter(d=>d.balance>.005&&d.type!=='cuotas').length]")
      assert R[f'wiz_skip4_{W}']==[5,1], R[f'wiz_skip4_{W}']
      await pg.click('[data-action=wiz-back]'); await pg.wait_for_timeout(300); assert await pg.evaluate("wiz.step")==3
      R[f'errs_wiz_{W}']=errs; assert not errs, errs
      await ctx.close()

    # 7b · B4 (verificación 7): en Armá tu plan, tocar una compra a cuotas y «Guardar cambios» sin cambiar nada no le sube el saldo (₡35,000 después de un pago de más de ₡10,000)
    ctx,pg,errs=await nueva()
    await pg.evaluate("S.debts.push({id:'q8',name:'Sillón',type:'cuotas',balance:45000,apr:0,min:15000,due:25,ins:0});S.budget+=15000;save();render()")
    await pg.evaluate("shExtra()"); await pg.wait_for_timeout(300); await pg.select_option('#xDebt','q8'); await pg.fill('#xAmt','10000')
    if await pg.locator('#xFromSeg [data-v=otro]').is_visible(): await pg.click('#xFromSeg [data-v=otro]'); await pg.wait_for_timeout(200)   # v8, spec 6v8.78 (P210): con el pago del mes pendiente pregunta de dónde salió; «De otro lado» es el pago extra de antes
    await pg.click('[data-action=extra-confirm]'); await pg.wait_for_timeout(800)
    R['b4_tras_extra']=await pg.evaluate("(d=>[d.balance,cuoLeft(d)])(S.debts.find(d=>d.id==='q8'))"); assert R['b4_tras_extra']==[35000,3], R['b4_tras_extra']
    await pg.evaluate("closeSheet(true);justPaid=false;tab='debts';render();wizOpen();render()"); await pg.wait_for_timeout(250); await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(300)
    i=await pg.evaluate("wiz.debts.findIndex(d=>d.id==='q8')")
    await pg.click(f'.wiz [data-action=wiz-edit][data-i="{i}"]'); await pg.wait_for_timeout(300)
    R['b4_campos']=await pg.evaluate("[$('wMin').value,$('wLeft').value,$('wCuoR').textContent]")
    assert R['b4_campos']==['15,000','3','Te faltan ₡35,000. Termina en diciembre de 2026.'], R['b4_campos']
    # cambiar la cuota sí recalcula, y la línea lo dice antes de guardar; volver a la de antes, otra vez el saldo guardado
    await pg.fill('#wMin','14000'); await pg.wait_for_timeout(100); R['b4_otra_cuota']=await pg.evaluate("$('wCuoR').textContent")
    assert R['b4_otra_cuota']=='Te faltan ₡42,000. Termina en diciembre de 2026.', R['b4_otra_cuota']
    await pg.fill('#wMin','15,000'); await pg.wait_for_timeout(100); R['b4_misma_cuota']=await pg.evaluate("$('wCuoR').textContent")
    assert R['b4_misma_cuota']=='Te faltan ₡35,000. Termina en diciembre de 2026.', R['b4_misma_cuota']
    await pg.click('.wiz [data-action=wiz-add]'); await pg.wait_for_timeout(300)
    R['b4_wiz_guardado']=await pg.evaluate("wiz.debts[%d].balance"%i); assert R['b4_wiz_guardado']==35000, R['b4_wiz_guardado']
    for _ in range(3):
      await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(300)
    if await pg.query_selector('.wiz [data-action=wiz-choose]'): await pg.click('.wiz [data-action=wiz-choose]'); await pg.wait_for_timeout(300)
    await pg.click('[data-action=wiz-finish]'); await pg.wait_for_timeout(800)
    R['b4_tras_plan']=await pg.evaluate("[(d=>[d.balance,cuoLeft(d)])(S.debts.find(d=>d.id==='q8')),"+OKF+"]"); assert R['b4_tras_plan']==[[35000,3],True], R['b4_tras_plan']
    # cambiar las cuotas que faltan sí cambia el saldo (cuota × cuotas), como antes
    await pg.evaluate("closeSheet(true);justPaid=false;wizOpen();render()"); await pg.wait_for_timeout(250); await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(300)
    i=await pg.evaluate("wiz.debts.findIndex(d=>d.id==='q8')")
    await pg.click(f'.wiz [data-action=wiz-edit][data-i="{i}"]'); await pg.wait_for_timeout(300); await pg.fill('#wLeft','2'); await pg.wait_for_timeout(100)
    R['b4_dos']=await pg.evaluate("$('wCuoR').textContent"); await pg.click('.wiz [data-action=wiz-add]'); await pg.wait_for_timeout(300)
    R['b4_dos_guardado']=await pg.evaluate("wiz.debts[%d].balance"%i)
    assert R['b4_dos']=='Te faltan ₡30,000. Termina en noviembre de 2026.' and R['b4_dos_guardado']==30000, (R['b4_dos'],R['b4_dos_guardado'])
    R['errs_b4']=errs; assert not errs, errs
    await ctx.close()

    # 7c · «Termina en» del paso 1 al editar una compra cuya cuota de este mes ya está anotada: cuenta desde el mes que viene, igual que el .ics (Lentes, día 20, pagada el 1 de octubre: noviembre, diciembre y enero)
    ctx,pg,errs=await nueva()
    await pg.evaluate("shPay('k5',25000)"); await pg.wait_for_timeout(300); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)
    await pg.evaluate("closeSheet(true);justPaid=false;tab='debts';render();wizOpen();render()"); await pg.wait_for_timeout(250); await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(300)
    i=await pg.evaluate("wiz.debts.findIndex(d=>d.id==='k5')")
    await pg.click(f'.wiz [data-action=wiz-edit][data-i="{i}"]'); await pg.wait_for_timeout(300)
    R['termina_lentes']=[await pg.evaluate("[$('wMin').value,$('wLeft').value,$('wCuoR').textContent]"),await pg.evaluate("remindersICS().split('BEGIN:VEVENT').find(x=>x.includes('Lentes')).split('\\r\\n').filter(l=>l.startsWith('DTSTART')||l.startsWith('RRULE')).join(' ')")]
    assert R['termina_lentes']==[['25,000','3','Te faltan ₡75,000. Termina en enero de 2027.'],'DTSTART:20261120T090000 RRULE:FREQ=MONTHLY;BYMONTHDAY=20;COUNT=3'], R['termina_lentes']
    # con la de este mes anotada, la caja no dice «contando la de este mes» (las 3 que faltan son noviembre, diciembre y enero); la hoja tampoco
    R['rotulo_lentes']=await pg.evaluate("$('wLeftL').textContent"); assert R['rotulo_lentes']=='¿Cuántas cuotas faltan?', R['rotulo_lentes']
    # una compra nueva con el mismo día sigue empezando este mes (3 cuotas el 20: octubre, noviembre, diciembre)
    await pg.click('.wiz [data-action=wiz-cancel-edit]'); await pg.wait_for_timeout(300)
    await pg.click('#wType [data-v=cuotas]'); await pg.fill('#wMin','25000'); await pg.fill('#wLeft','3'); await pg.select_option('#wDue','20'); await pg.wait_for_timeout(100)
    R['termina_nueva']=await pg.evaluate("$('wCuoR').textContent"); assert R['termina_nueva']=='Te faltan ₡75,000. Termina en diciembre de 2026.', R['termina_nueva']
    R['rotulo_nueva']=await pg.evaluate("$('wLeftL').textContent"); assert R['rotulo_nueva']=='¿Cuántas cuotas faltan, contando la de este mes?', R['rotulo_nueva']
    await pg.evaluate("wiz=null;closeSheet(true);shDebt('k5')"); await pg.wait_for_timeout(300)
    R['rotulo_hoja_lentes']=await pg.evaluate("document.querySelector('label[for=dLeft]').textContent"); assert R['rotulo_hoja_lentes']=='¿Cuántas cuotas faltan?', R['rotulo_hoja_lentes']
    await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(200)
    R['errs_termina']=errs; assert not errs, errs
    await ctx.close()

    # 8 · hoja de agregar deuda desde Deudas: tres cajas, saldo derivado, cambiar solo las cuotas; en inglés también
    ctx,pg,errs=await nueva(390,844,'en')
    await pg.evaluate("tab='debts';render();shDebt('')"); await pg.wait_for_timeout(300); await pg.click('#dType [data-v=cuotas]')
    R['sheet_vis']=await pg.evaluate("['dBalRow','dLeftWrap','dInsWrap','dCuoH','dCuoT','dCuoR'].map(k=>getComputedStyle($(k)).display!=='none')")
    assert R['sheet_vis']==[False,True,False,True,True,False], R['sheet_vis']   # M5: la ayuda del tipo también en la hoja; la línea calculada sale cuando hay cuota y cuotas
    R['sheet_type_h']=await pg.evaluate("$('dCuoT').textContent"); assert R['sheet_type_h']=="You pay the same each month until it ends. With interest, it's a Loan.", R['sheet_type_h']   # spec 6l T2 (antes «record it as a Loan»)
    R['sheet_labels']=await pg.evaluate("[$('dMinL').textContent,document.querySelector('label[for=dDue]').textContent,document.querySelector('#dType [data-v=cuotas]').textContent]")
    assert R['sheet_labels']==['How much do you pay a month?','What day are you charged?','Installment purchase'], R['sheet_labels']
    await pg.fill('#dName','Sofa'); await pg.fill('#dMin','30000'); await pg.fill('#dLeft','12'); await pg.select_option('#dDue','9'); await pg.wait_for_timeout(100)
    R['sheet_calc']=await pg.evaluate("$('dCuoR').textContent"); assert R['sheet_calc']=='You still owe ₡360,000. It ends in September 2027.', R['sheet_calc']   # 1 de octubre: la del 9 cae este mes; 12 cuotas → setiembre
    await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(400)
    d=await pg.evaluate("S.debts[S.debts.length-1]")
    assert d['type']=='cuotas' and d['balance']==360000 and d['apr']==0 and d['min']==30000 and d['ins']==0, d
    assert await pg.evaluate(OKF), 'okFile después de guardar Sofa'
    await pg.evaluate(f"shDebt('{d['id']}')"); await pg.wait_for_timeout(300)
    assert await pg.evaluate("[document.querySelector('#dType .on').dataset.v,$('dLeft').value,getComputedStyle($('dBalRow')).display]")==['cuotas','12','none']
    await pg.fill('#dLeft','11'); await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(400)
    R['sheet_edit']=await pg.evaluate(f"S.debts.find(x=>x.id==='{d['id']}').balance"); assert R['sheet_edit']==330000
    assert await pg.evaluate(OKF), 'okFile después de cambiar las cuotas de Sofa'
    R['en_group']=await pg.evaluate("($('cuoGroup')||{}).textContent||''"); assert R['en_group'].startswith('Your installments · '), R['en_group']
    R['en_rows']=await pg.evaluate("(shCuotas(),(r=>(closeSheet(true),r))([...document.querySelectorAll('#cuoList .row-btn')].map(r=>r.textContent.replace(/\\s+/g,' ').trim())))")   # v7.59 (D7): las filas viven en la hoja «Your installments"
    assert any('1 left' in r for r in R['en_rows']) and any('11 left' in r for r in R['en_rows']), R['en_rows']
    await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(200)
    R['en_aviso']=await pg.evaluate("($('cuoCard')||{}).textContent||''"); assert 'Shoes: last installment this month. From November on you have ₡15,000 more a month.' in R['en_aviso'], R['en_aviso']   # v7.116 · 116-Q42: «Shoes»
    R['errs_sheet']=errs; assert not errs, errs
    await ctx.close()

    # 8c · B4 en la hoja (verificación 7): la línea dice el saldo antes de guardar; sin cambiar la cuota ni las cuotas, el saldo guardado se queda (₡35,000 no es múltiplo de ₡15,000)
    ctx,pg,errs=await nueva()
    await pg.evaluate("S.debts.push({id:'q8',name:'Sillón',type:'cuotas',balance:35000,apr:0,min:15000,due:25,ins:0});save();tab='debts';render()"); await pg.wait_for_timeout(200)
    await pg.evaluate("shDebt('q8')"); await pg.wait_for_timeout(300)
    R['b4h_abre']=await pg.evaluate("[$('dMin').value,$('dLeft').value,$('dCuoR').textContent,$('dCuoT').textContent.includes('Préstamo')]")
    assert R['b4h_abre']==['15,000','3','Te faltan ₡35,000. Termina en diciembre de 2026.',True], R['b4h_abre']
    await pg.fill('#dMin','15,000'); await pg.select_option('#dDue','26'); await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(400)
    R['b4h_igual']=await pg.evaluate("(d=>[d.balance,d.min,d.due])(S.debts.find(d=>d.id==='q8'))"); assert R['b4h_igual']==[35000,15000,26], R['b4h_igual']
    await pg.evaluate("shDebt('q8')"); await pg.wait_for_timeout(300); await pg.fill('#dMin','14000'); await pg.wait_for_timeout(100)
    R['b4h_otra']=await pg.evaluate("$('dCuoR').textContent"); assert R['b4h_otra']=='Te faltan ₡42,000. Termina en diciembre de 2026.', R['b4h_otra']
    await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(400)
    R['b4h_otra_guardada']=await pg.evaluate("[S.debts.find(d=>d.id==='q8').balance,"+OKF+"]"); assert R['b4h_otra_guardada']==[42000,True], R['b4h_otra_guardada']
    # un pago que llega de otro teléfono con la hoja abierta (v7.43, syn-06) no se deshace al guardar solo el nombre: la hoja compara con lo que mostró al abrir
    await pg.evaluate("S.debts.find(d=>d.id==='q8').balance=42000;save();shDebt('q8')"); await pg.wait_for_timeout(300)
    await pg.evaluate("S.debts.find(d=>d.id==='q8').balance=28000"); await pg.fill('#dName','Sillón de la sala'); await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(400)
    R['b4h_sync']=await pg.evaluate("(d=>[d.name,d.balance,d.min])(S.debts.find(d=>d.id==='q8'))"); assert R['b4h_sync']==['Sillón de la sala',28000,14000], R['b4h_sync']
    # una tarjeta: sin línea ni ayuda de compra a cuotas; al pasarla a compra a cuotas, salen
    await pg.evaluate("shDebt('k1')"); await pg.wait_for_timeout(300)
    R['b4h_tarjeta']=await pg.evaluate("['dCuoT','dCuoH','dCuoR'].map(k=>getComputedStyle($(k)).display)")
    await pg.click('#dType [data-v=cuotas]'); await pg.fill('#dLeft','4'); await pg.wait_for_timeout(100)
    R['b4h_tarjeta_a_cuotas']=await pg.evaluate("[['dCuoT','dCuoH','dCuoR'].map(k=>getComputedStyle($(k)).display),$('dMin').value,$('dCuoR').textContent]")
    assert R['b4h_tarjeta']==['none','none','none'] and R['b4h_tarjeta_a_cuotas'][0]==['block','block','block'] and R['b4h_tarjeta_a_cuotas'][2].startswith('Te faltan '), (R['b4h_tarjeta'],R['b4h_tarjeta_a_cuotas'])
    await pg.evaluate("closeSheet(true)")
    R['errs_b4h']=errs; assert not errs, errs
    await ctx.close()

    # 8b · B3 (verificación 7): la hoja revisa la compra a cuotas con las reglas del paso 1. Sin cuota o sin cuotas que faltan, no guarda y lo dice; el respaldo sigue sirviendo
    ctx,pg,errs=await nueva()
    hoja="(()=>[sheetOpen()&&!!$('dName'),($('dErr')||{}).textContent||'',getComputedStyle($('dErr')||document.body).display])()"
    await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(200)
    n0=await pg.evaluate("S.debts.length")
    # (a) compra nueva con solo el nombre
    await pg.click('#view .add[data-action=edit]'); await pg.wait_for_timeout(400)
    await pg.click('#dType [data-v=cuotas]'); await pg.fill('#dName','Tele nueva'); await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(400)
    R['b3_a_sin_cuota']=[await pg.evaluate(hoja),await pg.evaluate("S.debts.length"),await pg.evaluate(OKF)]
    assert R['b3_a_sin_cuota']==[[True,'Falta el pago del mes.','block'],n0,True], R['b3_a_sin_cuota']
    await pg.fill('#dMin','10000')
    # M14 (verificación 8): al escribir, el aviso se va, igual que en el paso 1
    R['m14_aviso_al_escribir']=await pg.evaluate(hoja); assert R['m14_aviso_al_escribir'][2]=='none', R['m14_aviso_al_escribir']
    await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(400)
    R['b3_a_sin_cuotas']=[await pg.evaluate(hoja),await pg.evaluate("S.debts.length"),await pg.evaluate(OKF)]
    assert R['b3_a_sin_cuotas']==[[True,'Falta cuántas cuotas quedan.','block'],n0,True], R['b3_a_sin_cuotas']
    await pg.fill('#dLeft','6'); await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(500)
    R['b3_a_bien']=[await pg.evaluate("sheetOpen()"),await pg.evaluate("(d=>[d.name,d.type,d.min,d.balance,d.apr])(S.debts[S.debts.length-1])"),await pg.evaluate(OKF)]
    assert R['b3_a_bien']==[False,['Tele nueva','cuotas',10000,60000,0],True], R['b3_a_bien']
    # (b) vaciar la cuota de Lentes: no guarda, Lentes queda igual
    l0=await pg.evaluate("(d=>[d.min,d.balance])(S.debts.find(d=>d.id==='k5'))")
    await pg.evaluate("shDebt('k5')"); await pg.wait_for_timeout(300); await pg.fill('#dMin',''); await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(400)
    R['b3_b']=[await pg.evaluate(hoja),await pg.evaluate("(d=>[d.min,d.balance])(S.debts.find(d=>d.id==='k5'))"),await pg.evaluate(OKF)]
    assert R['b3_b']==[[True,'Falta el pago del mes.','block'],l0,True], (l0,R['b3_b'])
    # al cambiar el tipo, el aviso se va
    await pg.click('#dType [data-v=card]'); await pg.wait_for_timeout(100); assert await pg.evaluate("getComputedStyle($('dErr')).display")=='none'
    await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
    # una compra ya terminada se puede renombrar (cuotas que faltan: 0)
    await pg.evaluate("shPay('k4',15000)"); await pg.wait_for_timeout(300); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700); await pg.evaluate("closeSheet(true);justPaid=false;tab='debts';render()"); await pg.wait_for_timeout(300)
    await pg.evaluate("shDebt('k4')"); await pg.wait_for_timeout(300)
    R['b3_terminada_campos']=await pg.evaluate("[$('dMin').value,$('dLeft').value]")
    await pg.fill('#dName','Zapatos de Ana'); await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(400)
    R['b3_terminada']=[await pg.evaluate("sheetOpen()"),await pg.evaluate("(d=>[d.name,d.balance,d.min])(S.debts.find(d=>d.id==='k4'))"),await pg.evaluate(OKF)]
    assert R['b3_terminada']==[False,['Zapatos de Ana',0,15000],True], (R['b3_terminada_campos'],R['b3_terminada'])
    # M7 (verificación 7): con todas las compras a cuotas terminadas, el grupo dice «Tus cuotas», sin «₡0 al mes»
    await pg.evaluate("S.debts.filter(d=>d.type==='cuotas').forEach(d=>d.balance=0);save();tab='debts';render()"); await pg.wait_for_timeout(200)
    R['m7_grupo']=await pg.evaluate("($('cuoGroup')||{}).textContent||''"); assert R['m7_grupo'].replace('›','').strip()=='Tus cuotas', R['m7_grupo']   # v7.59 (D7): con 2 o más es una fila-puerta, con su flecha
    R['errs_b3']=errs; assert not errs, errs
    await ctx.close()
    # (c) «Tarjeta cara»: la tarjeta principal pasa a compra a cuotas sin decir cuántas faltan → no guarda: ni saldo en cero, ni logro, ni tasa 0
    ctx,pg,errs=await nueva()
    await pg.evaluate("loadDemo('cards');S.toured=true;save();tab='debts';render()"); await pg.wait_for_timeout(300)
    c0=await pg.evaluate("(d=>({id:d.id,name:d.name,balance:d.balance,apr:d.apr,type:debtType(d),earned:(S.earned||[]).length}))(S.debts.filter(d=>debtType(d)==='card')[0])")
    await pg.evaluate(f"shDebt('{c0['id']}')"); await pg.wait_for_timeout(300); await pg.click('#dType [data-v=cuotas]'); await pg.wait_for_timeout(150)
    await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(700)
    c1=await pg.evaluate(f"(d=>({{id:d.id,name:d.name,balance:d.balance,apr:d.apr,type:debtType(d),earned:(S.earned||[]).length}}))(S.debts.find(d=>d.id==='{c0['id']}'))")
    R['b3_c']=[c0,c1,await pg.evaluate(hoja),await pg.evaluate(OKF)]
    assert c1==c0 and R['b3_c'][2]==[True,'Falta cuántas cuotas quedan.','block'] and R['b3_c'][3], R['b3_c']
    R['errs_b3c']=errs; assert not errs, errs
    await ctx.close()
    await b.close()
  print(json.dumps(R,ensure_ascii=False))
asyncio.run(main())
