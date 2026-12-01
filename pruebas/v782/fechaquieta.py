"""v7.82 · spec 6w.12 (decisiones de Wilmer, 30 oct 15:15Z). Prueba escrita por otro agente desde el texto del spec
(6w.2, 6w.3, 6w.7, 6w.10 y 6w.12), sin ver el diff ni el código de «Tu lista». Mira lo que se ve en pantalla:

 1. Fecha quieta: el mes de cada fila de «Tu lista» (Progreso) y de «Se va primero» (Hoy) no cambia al anotar
    «Ya pagué» a mitad de mes, y la última fila dice el mismo mes que «Terminás» del paso 5 de Armá tu plan.
    Casos: sample() y loadDemo('cards'), con el pago anotado con el botón «Ya pagué» de Hoy.
 2. Orden: con avalancha, con bola de nieve más compras a cuotas que terminan antes, con empate de fechas y con
    deudas sin fecha: «Tu lista» va de la fecha más cercana a la más lejana; con la misma fecha, en el orden del plan;
    sin fecha, al final en el orden del plan. La primera fila («La próxima») y la cajita «Se va primero» son la misma
    deuda y el mismo mes, y es la que el paso 5 dice que «queda en cero» primero.
 3. Texto nuevo del paso 2 del recorrido de Progreso (ct_prog2b_b), exacto en ES y EN, y que se ve en pantalla.
 4. Sin errores de consola ni de página; «Tu lista» no se sale de la pantalla a 320 px (ES y EN).

Los ok_control_* muestran que el caso sí distingue (el plan de hoy y el quieto difieren, el orden del plan no es el de
las fechas, hay empate, hay deudas sin fecha). Tiene que fallar con fca724d8 y pasar con la versión que lo construye.
v7.114 · spec 6bq.5b 2 (M2, Wilmer 11 nov 04:47:55Z: «Hoy con 2 cajitas. Se quitan "Ahorro de emergencia" y "Se va primero" (o "Tu camino",
que sale en su lugar). Quedan "Tu deuda, en horas de trabajo" y "Hasta tu día de pago". Las cifras quitadas siguen en Progreso») y 6bq.5b 7
(«Las pruebas viejas que buscan lo quitado se actualizan citando esta regla»): la cajita «Se va primero» ya no está en Hoy. Lo que se pedía de ella
(ok_cajita_quieta, ok_cajita_misma_deuda_y_mes, ok_cajita_y_paso5_misma_deuda) pasa a ok_hoy_sin_cajita_se_va_primero: en Hoy no hay #firstMini ni
#wayMini, no se lee «Se va primero» ni «Cuánto del camino llevás», y los rótulos de las cajitas son justo los dos que quedan. La matemática no cambia:
la fecha quieta, el orden y «La próxima» = la que «queda en cero» primero en el paso 5 se siguen midiendo en «Tu lista» (Progreso), fila por fila.
Uso (desde pruebas/): python v782/fechaquieta.py   ·   APP=/carpeta/app para otra copia   ·   CHROME=ruta del Chromium
Reloj fijo: 2026-10-15 10:00 (mitad de mes)."""
import asyncio, functools, http.server, json, os, threading
from playwright.async_api import async_playwright

APP = os.environ.get('APP') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'app')
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
RELOJ = '2026-10-15T10:00:00'

ES_TOUR = 'Tocá para abrir tu álbum y ver cómo se gana cada sticker.'   # 6w.12.3: solo la oración de la tarjeta
EN_TOUR = 'Tap to open your album and see how each sticker is earned.'

# Que no salga ningún recorrido solo ni la bienvenida.
SIN_TOUR = "S.onboarded=true;S.tourDone=true;S.toured=true;S.tips={today:true,debts:true,money:true,progress:true};"

# Lee «Tu lista» y la cajita «Se va primero» tal como se ven. Cada mes se pasa a número (año*12+mes) con la lista de
# meses cortos del idioma (t('months_abbr')), sin usar la cuenta de la app.
LEER = r"""async()=>{
  const espera=()=>new Promise(r=>setTimeout(r,450));
  const abbr=t('months_abbr').split(',').map(s=>s.trim());
  const num=s=>{if(!s)return null;const m=s.trim().match(/^(.*\S)\s+(\d{4})$/);if(!m)return 'X:'+s;const i=abbr.indexOf(m[1].trim());return i<0?'X:'+s:(+m[2])*12+i;};
  tab='progress';render();await espera();
  const card=document.getElementById('tuLista');
  const filas=card?[...card.querySelectorAll('.tl-row')].map(r=>{const mo=r.querySelector('.tl-mo');const nm=r.querySelector('.tl-name');
    return{num:(r.querySelector('.tl-num')||{}).textContent,name:nm?nm.textContent.trim():null,mo:mo?mo.textContent.trim():null,v:mo?num(mo.textContent):null,
           next:r.classList.contains('tl-next'),small:(r.querySelector('small')||{}).textContent||null,
           cd:(r.querySelector('.tl-cd b')||{}).textContent||null};}):null;
  tab='today';render();await espera();
  const c=document.getElementById('firstMini');
  /* v7.114 · spec 6bq.5b 2: lo que Hoy muestra en sus cajitas (rótulos a la vista) y si se lee lo quitado */
  const V=document.getElementById('view'),ve=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'};
  const low=s=>String(s||'').toLowerCase(),txt=low(V.innerText);
  const hoy={rotulos:[...V.querySelectorAll('#hoyCajitas .eyebrow')].filter(ve).map(e=>e.textContent.trim()),espera:[t('eb_hours'),t('eb_until')],
             way:!!document.getElementById('wayMini'),lee_seva:txt.includes(low(t('hoy_first'))),lee_camino:txt.includes(low(t('eb_way'))),en_hoy:tab==='today'};
  const mini=c?{eyebrow:(c.querySelector('.eyebrow')||{}).textContent,num:(c.querySelector('.num')||{}).textContent,sub:(c.querySelector('.sub')||{}).textContent,
                v:num((c.querySelector('.num')||{}).textContent),dest:c.dataset.tab}:null;
  return{filas,mini,hoy,proxima:t('tl_next'),seva:t('hoy_first')};}"""

# Lo que la app calcula hoy (control, no es lo que se compara con la pantalla): el mes de cada deuda con el plan de hoy
# (debtEndDate: un mes más si el pago del mes de esa deuda ya está completo) y con el plan quieto (planEndQ, 6w.12.1).
CONTROL = r"""()=>{const P=plan(),mp=monthPayments(),Q=planEndQ(S.debts,S.budget,S.method,P,mp);
  const o={q:!!Q.q,ok:!!P.ok,hoy:{},quieta:{},terminas:monthShort(Q.m,Q.sh||0),pagos_mes:S.payments.filter(p=>p.date.startsWith(localISO().slice(0,7))).length};
  S.debts.forEach(d=>{if(!(d.balance>.005))return;
    o.hoy[d.name]=P.payoff[d.id]?monthShort(P.payoff[d.id],monthDone(d,mp)?1:0):null;
    o.quieta[d.name]=Q.q?(Q.R.payoff[d.id]?monthShort(Q.R.payoff[d.id]):null):o.hoy[d.name];});
  const r=rank(S.debts.map(d=>({...d})),S.method);
  o.orden_plan=r.map(i=>S.debts[i]).filter(d=>d&&d.balance>.005).map(d=>d.name);
  return o;}"""

# «Terminás» del paso 5 de Armá tu plan, abierto con «Revisar mi plan paso a paso» de Deudas y avanzando con los
# botones de cada paso (en el 4, el botón de elegir camino). También lee la frase «{nombre} queda en cero en {mes}».
TERMINAS = r"""async()=>{
  const espera=(ms)=>new Promise(r=>setTimeout(r,ms||550));
  const antes=JSON.stringify(S);
  tab='debts';render();await espera();
  const b0=document.querySelector('#view [data-action=wiz-open]');if(!b0)return{err:'sin wiz-open'};
  b0.click();await espera();
  let v=null,cero=null;
  for(let i=0;i<10;i++){
    const k=[...document.querySelectorAll('.wz-stat')].find(x=>(x.querySelector('.wz-k')||{}).textContent===t('wz5_k_end'));
    if(k){v=(k.querySelector('.wz-v')||{}).textContent;break;}
    const b=document.querySelector('[data-action=wiz-next]')||document.querySelector('[data-action=wiz-choose]');
    if(!b)break;b.click();await espera();}
  const txt=document.getElementById('view').innerText;
  const m=txt.match(/^(.+) queda en cero en (.+)$/m);
  if(m){cero={name:m[1].trim(),cuando:m[2].trim()};}
  wiz=null;try{localStorage.removeItem(KEY+'.wizPausa')}catch(e){}
  tab='today';render();await espera(300);
  return{terminas:v,cero,s_igual:JSON.stringify(S)===antes};}"""


async def pagina(b, port, w=390, lang='es', logros=False):
    ctx = await b.new_context(viewport={'width': w, 'height': 844}, locale='es-CR', service_workers='block')
    if logros: await ctx.add_init_script('window.__v8Logros = true;')   # K233 (spec 6v8.85 punto 6, capa 99f): solo el caso del recorrido mide el paso del álbum, que con los logros fuera de la beta no está
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' else None)
    await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(f'http://127.0.0.1:{port}/index.html'); await pg.wait_for_timeout(500)
    return ctx, pg, errs


async def cargar(pg, js, lang='es'):
    await pg.evaluate("(l)=>{" + js + ";S.lang=l;" + SIN_TOUR + "save();tab='today';render();}", lang)
    await pg.wait_for_timeout(500)


async def pagar_con_boton(pg):
    """«Ya pagué» de Hoy (la tarjeta «Tu próximo pago»), y «Anotar el pago» en la hoja, como el usuario."""
    await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(400)
    b = await pg.query_selector('#view [data-action=pay]')
    if not b:
        return None
    did = await b.get_attribute('data-id')
    nombre = await pg.evaluate("(id)=>(S.debts.find(d=>d.id===id)||{}).name", did)
    n0 = await pg.evaluate("S.payments.length")
    await b.click(); await pg.wait_for_timeout(700)
    await pg.click('#sheetBody [data-action=pay-confirm]'); await pg.wait_for_timeout(900)
    if await pg.evaluate("typeof sheetOpen==='function'&&sheetOpen()"):
        await pg.evaluate("closeSheet(true)")
    await pg.wait_for_timeout(500)
    n1 = await pg.evaluate("S.payments.length")
    return {'id': did, 'nombre': nombre, 'anotado': n1 == n0 + 1}


def orden_esperado(filas, orden_plan):
    """Spec 6w.12.2: por fecha, de la más cercana a la más lejana; empate en el orden del plan; sin fecha al final."""
    pos = {n: i for i, n in enumerate(orden_plan)}
    con = [f for f in filas if isinstance(f['v'], int)]
    sin = [f for f in filas if f['v'] is None]
    con.sort(key=lambda f: (f['v'], pos.get(f['name'], 999)))
    sin.sort(key=lambda f: pos.get(f['name'], 999))
    return [f['name'] for f in con + sin]


def revisar_lista(L):
    """Lo que vale para cualquier «Tu lista»: la primera es «La próxima»; en Hoy ya no está la cajita «Se va primero» (v7.114, spec 6bq.5b 2)."""
    f = L['filas'] or []
    R = {}
    R['ok_hay_filas'] = bool(f)
    R['ok_meses_legibles'] = all(x['v'] is None or isinstance(x['v'], int) for x in f)
    R['ok_solo_la_primera_es_la_proxima'] = bool(f) and f[0]['next'] and (f[0]['small'] or '').strip() == L['proxima'] and not any(x['next'] for x in f[1:])
    R['ok_hoy_sin_cajita_se_va_primero'] = hoy_sin_cajita(L)
    return R


def hoy_sin_cajita(L):
    """v7.114 · spec 6bq.5b 2 (M2): Hoy con 2 cajitas, sin «Se va primero» ni «Tu camino»; quedan «Tu deuda, en horas de trabajo» y «Hasta tu día de pago».
    (Antes, 6w.7 y 6w.12.2: la cajita decía la misma deuda y el mismo mes que «La próxima». Esa cifra sigue en «Tu lista», que se mide aparte.)"""
    h = L.get('hoy') or {}
    return bool(h) and h['en_hoy'] and L['mini'] is None and not h['way'] and not h['lee_seva'] and not h['lee_camino'] and h['rotulos'] == h['espera'] and len(h['espera']) == 2


async def caso_quieta(b, port, nombre, js):
    """Punto 1: anotar «Ya pagué» a mitad de mes no mueve el mes de ninguna fila; la última dice lo de «Terminás»."""
    ctx, pg, errs = await pagina(b, port)
    await cargar(pg, js)
    R = {'caso': 'quieta-' + nombre}
    L0 = await pg.evaluate(LEER); T0 = await pg.evaluate(TERMINAS); C0 = await pg.evaluate(CONTROL)
    pago = await pagar_con_boton(pg)
    L1 = await pg.evaluate(LEER); T1 = await pg.evaluate(TERMINAS); C1 = await pg.evaluate(CONTROL)
    R['pago'] = pago
    R['antes'] = {'filas': [(x['name'], x['mo']) for x in L0['filas'] or []], 'cajita': L0['mini'], 'terminas': T0['terminas']}
    R['despues'] = {'filas': [(x['name'], x['mo']) for x in L1['filas'] or []], 'cajita': L1['mini'], 'terminas': T1['terminas']}
    R['control_app'] = {'antes': C0, 'despues': C1}
    # Controles: el pago se anotó con el botón, y después de anotarlo el plan de hoy y el quieto difieren en alguna deuda
    # (si no difieren, el caso no distinguiría entre las dos fechas).
    R['ok_control_pago_anotado'] = bool(pago and pago['anotado'])
    R['ok_control_hay_fecha_quieta'] = C1['q']
    # (antes o después del pago: con loadDemo('cards') ya hay pagos de este mes y difieren desde antes)
    R['ok_control_hoy_y_quieta_difieren'] = any(C['hoy'].get(k) != C['quieta'].get(k) for C in (C0, C1) for k in C['quieta'])
    R['ok_control_mago_no_toca_datos'] = T0['s_igual'] and T1['s_igual']
    R['ok_control_terminas_leido'] = bool(T0['terminas']) and bool(T1['terminas'])
    # 1. El mes de cada fila que sigue pendiente no cambia al anotar el pago.
    a = {x['name']: x['mo'] for x in L0['filas'] or []}
    d = {x['name']: x['mo'] for x in L1['filas'] or []}
    comunes = [k for k in d if k in a]
    R['cambios_de_mes'] = {k: [a[k], d[k]] for k in comunes if a[k] != d[k]}
    R['ok_control_hay_filas_comunes'] = len(comunes) >= 2
    R['ok_mes_quieto_al_pagar'] = bool(comunes) and not R['cambios_de_mes']
    # «Terminás» tampoco salta (es la fecha quieta) y la última fila dice ese mes, antes y después.
    R['ok_terminas_no_salta'] = T0['terminas'] == T1['terminas']
    R['ok_ultima_igual_terminas_antes'] = bool(L0['filas']) and L0['filas'][-1]['mo'] == T0['terminas']
    R['ok_ultima_igual_terminas_despues'] = bool(L1['filas']) and L1['filas'][-1]['mo'] == T1['terminas']
    # Cada fila lleva el mes del plan quieto (6w.12.1: R.payoff de planEndQ, sin corrimiento).
    R['ok_filas_con_fecha_quieta_antes'] = all(x['mo'] == C0['quieta'].get(x['name']) for x in L0['filas'] or []) and bool(L0['filas'])
    R['ok_filas_con_fecha_quieta_despues'] = all(x['mo'] == C1['quieta'].get(x['name']) for x in L1['filas'] or []) and bool(L1['filas'])
    # v7.114 · spec 6bq.5b 2: la cajita «Se va primero» de Hoy se quitó (antes: ok_cajita_quieta); que no está, antes y después del pago, lo mide revisar_lista.
    # control: «La próxima» de «Tu lista» sí lleva deuda y mes (la cifra quitada de Hoy sigue en Progreso)
    R['ok_la_proxima_sigue_en_progreso'] = all(bool(L['filas']) and bool(L['filas'][0]['name']) and isinstance(L['filas'][0]['v'], int) for L in (L0, L1))
    for k, v in revisar_lista(L0).items():
        R[k + '_antes'] = v
    for k, v in revisar_lista(L1).items():
        R[k + '_despues'] = v
    R['ok_orden_por_fecha_antes'] = [x['name'] for x in L0['filas'] or []] == orden_esperado(L0['filas'] or [], C0['orden_plan'])
    R['ok_orden_por_fecha_despues'] = [x['name'] for x in L1['filas'] or []] == orden_esperado(L1['filas'] or [], C1['orden_plan'])
    R['errores'] = errs
    await ctx.close()
    return R


async def caso_orden(b, port, nombre, js, ctl):
    """Punto 2: «Tu lista» por fecha; «La próxima» = «Se va primero» = la que termina antes (la del paso 5)."""
    ctx, pg, errs = await pagina(b, port)
    await cargar(pg, js)
    R = {'caso': 'orden-' + nombre}
    L = await pg.evaluate(LEER); C = await pg.evaluate(CONTROL)
    T = await pg.evaluate(TERMINAS) if C['ok'] else {'terminas': None, 'cero': None, 's_igual': True}
    f = L['filas'] or []
    R['filas'] = [(x['name'], x['mo']) for x in f]
    R['cajita'] = L['mini']; R['hoy'] = L.get('hoy')
    R['orden_plan'] = C['orden_plan']
    R['paso5'] = T
    R.update(revisar_lista(L))
    esp = orden_esperado(f, C['orden_plan'])
    R['orden_esperado'] = esp
    R['ok_orden_por_fecha'] = [x['name'] for x in f] == esp
    fechas = [x['v'] for x in f if isinstance(x['v'], int)]
    R['ok_primera_es_la_que_termina_antes'] = bool(fechas) and f[0]['v'] == min(fechas)
    # Controles del caso: el orden del plan no es el de las fechas (si no, la prueba no distingue).
    R['ok_control_orden_plan_distinto'] = [n for n in C['orden_plan'] if n in esp] != esp
    if 'empate' in ctl:
        vs = [x['v'] for x in f if isinstance(x['v'], int)]
        hay = [v for v in set(vs) if vs.count(v) > 1]
        R['ok_control_hay_empate'] = bool(hay)
        # en el empate, el orden del plan no es el orden en que se anotaron (así se nota si se ordena «estable»)
        nombres_emp = [x['name'] for x in f if x['v'] in hay]
        anot = await pg.evaluate("S.debts.map(d=>d.name)")
        R['ok_control_empate_plan_distinto_de_anotado'] = [n for n in anot if n in nombres_emp] != [n for n in C['orden_plan'] if n in nombres_emp]
    if 'sin_fecha' in ctl:
        R['ok_control_hay_sin_fecha'] = sum(1 for x in f if x['v'] is None) >= 2
        R['ok_sin_fecha_sin_linea'] = all(x['cd'] is None for x in f if x['v'] is None)
    if T.get('cero'):
        # el paso 5 dice qué deuda queda en cero primero: es «La próxima»
        R['ok_paso5_misma_deuda'] = bool(f) and T['cero']['name'] == f[0]['name']
    elif C['ok']:
        R['ok_paso5_misma_deuda'] = False
    R['errores'] = errs
    await ctx.close()
    return R


# Empates de mes (casos de Revisión, informe /mnt/project-files/revision/v782-fecha-quieta-revision-2026-10-30.md, C1 y C2):
# D3 · con fecha quieta: X ₡60,000 e Y ₡65,000 terminan el mismo mes; Y paga su fila exacta (₡30,000) y hoy queda más pequeña que X,
#      pero en la base del mes (la del paso 5) X sigue más pequeña.
# J  · sin fecha quieta (el pago «Todas mis deudas» de la bienvenida va a X): X e Y terminan el mismo mes en el plan de hoy y X corre un mes.
# En los dos, «La próxima», «Se va primero» y la deuda que «queda en cero» en el paso 5 tienen que ser la misma.
EMP_D3 = """S=sample();S.method='snowball';S.budget=50000;S.payments=[{id:'py',debt:'y',date:'2026-10-15',total:30000,interest:0,ins:0}];S.debts=[
 {id:'x',onb:false,name:'Préstamo X',type:'loan',balance:60000,apr:0,min:20000,due:5,ins:0},
 {id:'y',onb:false,name:'Préstamo Y',type:'loan',balance:35000,apr:0,min:30000,due:10,ins:0}]"""
EMP_J = """S=sample();S.method='snowball';S.budget=40000;S.payments=[{id:'pre1',debt:'onb1',date:'2026-10-01',total:20000,interest:0,ins:0,pre:1,to:'x',name:'Todas mis deudas'}];S.debts=[
 {id:'x',onb:false,name:'Préstamo X',type:'loan',balance:60000,apr:0,min:20000,due:5,ins:0},
 {id:'y',onb:false,name:'Préstamo Y',type:'loan',balance:60000,apr:0,min:20000,due:10,ins:0}]"""


async def caso_empate_paso5(b, port, nombre, js, quieta):
    ctx, pg, errs = await pagina(b, port)
    await cargar(pg, js)
    R = {'caso': 'empate-paso5-' + nombre}
    L = await pg.evaluate(LEER); C = await pg.evaluate(CONTROL)
    T = await pg.evaluate(TERMINAS) if C['ok'] else {'terminas': None, 'cero': None, 's_igual': True}
    f = L['filas'] or []
    R['filas'] = [(x['name'], x['mo']) for x in f]; R['cajita'] = L['mini']; R['paso5'] = T; R['control'] = {'q': C['q'], 'hoy': C['hoy'], 'quieta': C['quieta']}
    R['ok_control_fecha_quieta_como_se_espera'] = C['q'] == quieta
    vs = [x['v'] for x in f if isinstance(x['v'], int)]
    R['ok_control_hay_empate_o_vuelta'] = len(vs) == 2
    R['ok_control_paso5_lee_la_deuda'] = bool(T.get('cero'))
    R['ok_lista_y_paso5_misma_deuda'] = bool(f) and bool(T.get('cero')) and T['cero']['name'] == f[0]['name']
    # v7.114 · spec 6bq.5b 2: sin la cajita «Se va primero» en Hoy (antes: ok_cajita_y_paso5_misma_deuda); «La próxima» y el paso 5 se comparan arriba
    R['ok_hoy_sin_cajita_se_va_primero'] = hoy_sin_cajita(L)
    R['hoy'] = L.get('hoy')
    R['ok_control_s_igual'] = T.get('s_igual', True)
    R['errores'] = errs
    await ctx.close()
    return R


async def caso_tour(b, port, lang):
    """Punto 3: el texto del paso 2 del recorrido de Progreso, exacto y en pantalla."""
    ctx, pg, errs = await pagina(b, port, logros=True)
    # sin pagos, Progreso no tiene «Deshacer el último pago» y el último paso es el del álbum (ct_prog2b); desde la v7.100 (spec 6az.3) era el 4 de 4;
    # v7.111 · spec 6cb.4: con deudas sale el paso 2 «Tus intereses» y Progreso tiene 5 pasos: el del álbum es el 5 de 5
    await cargar(pg, "S=sample();S.payments=[]", lang)
    R = {'caso': 'tour-' + lang}
    R['texto_dicc'] = await pg.evaluate("(l)=>I18N[l].ct_prog2b_b", lang)
    R['ok_texto_exacto'] = R['texto_dicc'] == (ES_TOUR if lang == 'es' else EN_TOUR)
    R['ok_dicc_es_y_en'] = await pg.evaluate("(a)=>I18N.es.ct_prog2b_b===a[0]&&I18N.en.ct_prog2b_b===a[1]", [ES_TOUR, EN_TOUR])
    await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(500)
    await pg.evaluate("startTour('progress',4)"); await pg.wait_for_timeout(1500)   # spec 6cb.4: el del álbum es el paso 5 de 5 (antes 4 de 4)
    vis = await pg.evaluate("""()=>{const e=document.getElementById('tourB');if(!e)return null;const r=e.getBoundingClientRect(),cs=getComputedStyle(e),
        tt=document.getElementById('tour');return{txt:e.textContent.trim(),t:(document.getElementById('tourT')||{}).textContent,
        visible:r.width>0&&r.height>0&&cs.visibility!=='hidden'&&+getComputedStyle(tt).opacity>0.5&&r.bottom<=innerHeight&&r.top>=0,
        n:(document.getElementById('tourN')||{}).textContent}}""")
    R['en_pantalla'] = vis
    R['ok_control_paso_del_album'] = bool(vis) and vis['t'] == await pg.evaluate("t('ct_prog2b_t')")
    R['ok_se_ve_en_el_paso2'] = bool(vis) and vis['visible'] and vis['txt'] == (ES_TOUR if lang == 'es' else EN_TOUR) and vis['n'].startswith('5')
    R['errores'] = errs
    await ctx.close()
    return R


async def caso_320(b, port, lang):
    """Punto 4: a 320 px nada de «Tu lista» se sale (con tachadas y un nombre largo)."""
    ctx, pg, errs = await pagina(b, port, w=320)
    await cargar(pg, "S=sample();S.debts[2].name='Préstamo hipotecario del Banco Nacional de Costa Rica'", lang)
    pago = await pagar_con_boton(pg)
    # una deuda ya pagada para que salgan las tachadas
    await pg.evaluate("S.debts[0].balance=0;save();tab='progress';render()"); await pg.wait_for_timeout(600)
    m = await pg.evaluate("""()=>{const c=document.getElementById('tuLista');if(!c)return null;const W=document.documentElement.clientWidth;
        const fuera=[...c.querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.left<-0.5||r.right>W+0.5)}).map(e=>e.className+':'+e.textContent.slice(0,30));
        const cortados=[...c.querySelectorAll('.tl-mo')].filter(e=>e.getClientRects().length>1||e.scrollWidth>e.clientWidth+1).map(e=>e.textContent);
        return{W,fuera,cortados,scroll:document.documentElement.scrollWidth,filas:c.querySelectorAll('.tl-row').length}}""")
    R = {'caso': '320-' + lang, 'pago': pago, 'medida': m}
    R['ok_control_hay_filas_320'] = bool(m) and m['filas'] >= 1
    R['ok_nada_fuera_320'] = bool(m) and not m['fuera'] and m['scroll'] <= m['W'] and not m['cortados']
    R['errores'] = errs
    await ctx.close()
    return R


# Avalancha: la tarjeta de 36 % es la primera del plan pero la grande; el préstamo pequeño termina antes con su cuota.
AVAL = """S=sample();S.method='avalanche';S.payments=[];S.budget=420000;S.debts=[
 {id:'a1',name:'Tarjeta grande',type:'card',balance:3000000,apr:36,min:120000,due:10,ins:0},
 {id:'a2',name:'Préstamo pequeño',type:'loan',balance:300000,apr:10,min:60000,due:20,ins:0},
 {id:'a3',name:'Carro',type:'loan',balance:5000000,apr:12,min:150000,due:25,ins:0}]"""
# Sample con avalancha (sin cambiar los datos): sirve para ver que el caso común sigue bien.
SAMPLE_AVAL = "S=sample();S.method='avalanche'"
# Bola de nieve con compras a cuotas que terminan antes que la pequeña del plan.
CUOTAS = "loadDemo('cuotas');S.method='snowball'"
# Empate: dos compras a cuotas que terminan el mismo mes; la de saldo menor va antes en bola de nieve, pero se anotó
# después (así un orden «estable» por fecha la dejaría segunda).
EMPATE = """S=sample();S.method='snowball';S.payments=[];S.budget=600000;S.debts=[
 {id:'e1',name:'Tarjeta',type:'card',balance:2500000,apr:36,min:100000,due:10,ins:0},
 {id:'e2',name:'Tele a cuotas',type:'cuotas',balance:200000,apr:0,min:50000,due:5,ins:0},
 {id:'e3',name:'Cama a cuotas',type:'cuotas',balance:120000,apr:0,min:30000,due:5,ins:0},
 {id:'e4',name:'Préstamo',type:'loan',balance:4000000,apr:18,min:150000,due:15,ins:0}]"""
# Sin fecha: con avalancha, las dos primeras del plan no terminan nunca (la cuota no cubre el interés); la última del
# plan es la única con fecha y tiene que ir primero; las sin fecha al final, en el orden del plan.
SIN_FECHA = """S=sample();S.method='avalanche';S.payments=[];S.budget=230000;S.debts=[
 {id:'s3',name:'Préstamo viejo',type:'loan',balance:8000000,apr:30,min:50000,due:12,ins:0},
 {id:'s2',name:'Celular a cuotas',type:'cuotas',balance:100000,apr:0,min:50000,due:5,ins:0},
 {id:'s1',name:'Tarjeta sin fondo',type:'card',balance:10000000,apr:36,min:130000,due:8,ins:0}]"""


async def main():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP)
    http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    port = srv.server_port
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        out = []
        out.append(await caso_quieta(b, port, 'sample', "S=sample()"))
        out.append(await caso_quieta(b, port, 'cards', "loadDemo('cards')"))
        out.append(await caso_orden(b, port, 'avalancha', AVAL, ()))
        out.append(await caso_orden(b, port, 'cuotas', CUOTAS, ()))
        out.append(await caso_orden(b, port, 'empate', EMPATE, ('empate',)))
        out.append(await caso_orden(b, port, 'sin-fecha', SIN_FECHA, ('sin_fecha',)))
        out.append(await caso_empate_paso5(b, port, 'd3', EMP_D3, True))   # C1 de Revisión
        out.append(await caso_empate_paso5(b, port, 'j', EMP_J, True))   # C2 de Revisión. K233: True desde K179 (spec 6v8.108 convención 2, «Terminás deja F2 en este caso»): con el pago de la bienvenida asignado (to: 'x') la base ya se sabe y la fecha queda quieta; antes, False (el arreglo de antes)
        r = await caso_orden(b, port, 'sample-avalancha', SAMPLE_AVAL, ())
        r.pop('ok_control_orden_plan_distinto', None)  # aquí el plan y las fechas coinciden: solo mira que siga bien
        out.append(r)
        for l in ('es', 'en'):
            out.append(await caso_tour(b, port, l))
        for l in ('es', 'en'):
            out.append(await caso_320(b, port, l))
        await b.close()
    srv.shutdown()
    print(json.dumps(out, ensure_ascii=False, indent=1))
    malos = [(r['caso'], k) for r in out for k, v in r.items() if k.startswith('ok_') and v is not True]
    malos += [(r['caso'], 'errores') for r in out if r['errores']]
    print('RESUMEN', json.dumps({'app': os.path.abspath(APP), 'casos': len(out), 'oks': sum(1 for r in out for k in r if k.startswith('ok_')),
                                 'fallan': ['%s %s' % m for m in malos]}, ensure_ascii=False))
    assert not malos, 'fechaquieta falla: ' + ', '.join('%s %s' % m for m in malos)


asyncio.run(main())
