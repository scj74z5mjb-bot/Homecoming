"""agui_q · v7.114 · spec 6bn.8 b (Wilmer, 11 nov 14:30:34Z: «q»): en Hoy, lo urgente arriba y el aguinaldo debajo.

Del 1 de noviembre al 20 de diciembre, sin el monto del aguinaldo de este año:
  - la lista: «Tu pago no cubre los intereses» (o «solo cubre»), «Armá tu plan», después «Tu aguinaldo», después los demás;
  - Hoy muestra el primer paso y, si ese no es el del aguinaldo y el del aguinaldo está en la lista, también el del aguinaldo debajo, numerados 01 y 02;
  - sin paso urgente, el aguinaldo solo (6bn.8); con los dos urgentes, «no cubre» y el aguinaldo: «Armá tu plan» no sale en la tarjeta de pasos;
  - fuera de fechas o con el aguinaldo de este año anotado, un solo paso (6l A);
  - el contador «{done} de {total}» no cambia; no hay texto nuevo.

Esta prueba la escribió otro agente, no el que hizo el código. Lo esperado sale del spec 6bn.8 b y del estado crudo, no del JS de la app: los títulos están copiados
aquí, el contador se cuenta aquí (plan armado, lo básico, ahorro, gastos del año anotados o descartados: 4 cosas) y lo que se lee es la pantalla
(#stepsCard: filas, números y títulos por innerText). stepsList() se lee solo para el orden de la lista entera, que Hoy no muestra.

Reloj fijo: 11 nov 2026 (y 1 nov, 20 dic; fuera: 15 oct, 31 oct, 21 dic, 22 dic). Estados (todos con lo básico y el ahorro sin anotar, así hay otros pasos pendientes):
  NUEVO   recién llegado: la deuda de la bienvenida (onb), sin planDone; el pago cubre los intereses; gastos del año sin tocar.
  NOCUBRE plan armado; ₡3,000,000 al 36 % (₡90,000 de intereses al mes) y pago de ₡60,000.
  SOLOCUB igual, con ₡2,000,000 (₡60,000 de intereses): el pago solo cubre.
  DOS     las dos cosas: NOCUBRE con el plan sin armar (planDone false).
  LISTO   plan armado y pago que cubre (₡300,000 al 30 %, pago ₡60,000).
Casos (los números son los del encargo):
  1 nuevo · 2 no_cubre · 3 dos_cosas · 4 solo_aguinaldo · 5 fuera_de_fecha · 6 ya_anotado · 7 contador · 8 numeros_320 · 9 toque
Falla con e9c39cbd (6bn.8, N) en 1–3, con el mutante «aguinaldo primero» (L.unshift) en 1–3 y con el mutante «dos pasos sin filtrar» (slice(0,2)) en 4–6.
Usa assert; imprime un JSON por caso; SOLO=caso. App: primer argumento o APP= (carpeta con index.html).
"""
import asyncio, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, '..', 'v766'))
from _v766 import estado, deuda, poner, a_pestana, reloj_de, fecha, esperar  # noqa: E402,F401
from _v764 import async_playwright, CHROME, hacer_nueva, correr_casos  # noqa: E402,F401

HOY = '2026-11-11'
TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}
# títulos del diccionario, copiados del spec (6f, 6aj.1, 6l A); no hay texto nuevo en 6bn.8 b
TIT = {'es': {'under': 'Tu pago no cubre los intereses', 'eq': 'Tu pago solo cubre los intereses', 'plan': 'Armá tu plan', 'agui': 'Tu aguinaldo', 'ess': 'Lo básico',
              'count': '{d} de {t} listos'},
       'en': {'under': 'Your payment does not cover the interest', 'eq': 'Your payment only covers the interest', 'plan': 'Build your plan', 'agui': 'Your aguinaldo',
              'ess': 'Essentials', 'count': '{d} of {t} done'}}

VISTO = r"""()=>{const n=x=>(x||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();const card=document.getElementById('stepsCard');
  if(!card)return {hay:false,pasos:[],contador:null,lista:(typeof stepsList==='function')?stepsList().map(s=>s.k):null,texto:''};
  const vis=e=>{if(!e)return false;const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'&&parseFloat(q.opacity)>0};
  const pasos=[...card.querySelectorAll('[data-step]')].map(r=>{const b=r.querySelector('button.step'),nn=r.querySelector('.n'),st=r.querySelector('.c strong');
    return {k:r.dataset.step,num:nn?n(nn.innerText):null,numVisible:vis(nn),titulo:st?n(st.innerText):null,accion:b?b.dataset.action:null,top:Math.round(r.getBoundingClientRect().top)}});
  const c=card.querySelector('.steps-count span');
  return {hay:true,pasos,contador:c?n(c.innerText):null,lista:(typeof stepsList==='function')?stepsList().map(s=>s.k):null,texto:n(card.innerText)}}"""

# nada fuera de pantalla ni cortado dentro de la tarjeta de pasos
MEDIDAS = r"""()=>{const card=document.getElementById('stepsCard');if(!card)return null;const W=document.documentElement.clientWidth,cr=card.getBoundingClientRect();const malos=[];
  const nom=e=>e.tagName.toLowerCase()+(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\s+/).join('.'):'');
  for(const e of [card,...card.querySelectorAll('*')]){const r=e.getBoundingClientRect();if(r.width===0&&r.height===0)continue;
    if(r.left<-0.5||r.right>W+0.5)malos.push(nom(e)+' fuera de pantalla: '+Math.round(r.left)+'–'+Math.round(r.right)+' de '+W);
    else if(r.left<cr.left-0.5||r.right>cr.right+0.5)malos.push(nom(e)+' fuera de la tarjeta: '+Math.round(r.left)+'–'+Math.round(r.right)+' (tarjeta '+Math.round(cr.left)+'–'+Math.round(cr.right)+')');
    if(e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflowX!=='visible')malos.push(nom(e)+' cortado: '+e.scrollWidth+' en '+e.clientWidth)}
  // el texto mismo (no su caja): cada renglón dentro de la tarjeta
  const w=document.createTreeWalker(card,NodeFilter.SHOW_TEXT);let tn;while(tn=w.nextNode()){if(!tn.textContent.trim())continue;const g=document.createRange();g.selectNodeContents(tn);
    for(const q of g.getClientRects()){if(q.width>0&&(q.left<cr.left-0.5||q.right>cr.right+0.5)){malos.push('texto «'+tn.textContent.trim().slice(0,30)+'» fuera: '+Math.round(q.left)+'–'+Math.round(q.right));break}}}
  // los números a la izquierda del título y en el mismo renglón de su fila; las filas una debajo de otra, sin montarse
  const filas=[...card.querySelectorAll('[data-step]')].map(r=>{const a=r.getBoundingClientRect(),nn=r.querySelector('.n'),st=r.querySelector('.c strong');const x=nn&&nn.getBoundingClientRect(),y=st&&st.getBoundingClientRect();
    if(x&&y&&!(x.right<=y.left+0.5))malos.push('el número de '+r.dataset.step+' no está a la izquierda del título');
    if(x&&(x.top<a.top-0.5||x.bottom>a.bottom+0.5))malos.push('el número de '+r.dataset.step+' se sale de su fila');
    return [Math.round(a.top),Math.round(a.bottom)]});
  for(let i=1;i<filas.length;i++)if(filas[i][0]<filas[i-1][1]-0.5)malos.push('la fila '+(i+1)+' se monta en la '+i);
  return {W,pagina:document.documentElement.scrollWidth,tarjeta:[Math.round(cr.left),Math.round(cr.right)],filas,malos}}"""

HOJA = r"""()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;const n=x=>(x||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const sa=s.querySelector('#sAgui'),h=s.querySelector('h2,h3,.sheet-title');
  return {titulo:h?n(h.innerText):null,campoAgui:sa?sa.value:null,campoVisible:!!sa&&sa.getBoundingClientRect().height>0,foco:document.activeElement?document.activeElement.id:null,
          guardar:!!s.querySelector('[data-action=ing-save]'),campos:[...s.querySelectorAll('input')].map(i=>i.id)}}"""


def base(debts, lang='es', **k):
    o = dict(salary=1200000, essentials=0, budget=60000, method='snowball', payday=30, hours=173, fund={'balance': 0, 'monthly': 0}, yearly=[],
             dismissed={'yearly': True}, aguinaldo=0, aguiYear=None, lang=lang, theme='light', cur='₡', name='Ana', tips=TIPS, toured=True)
    o.update(k)
    return estado(debts, **o)


def NUEVO(lang='es', **k):
    e = base([deuda('o', 'Todas mis deudas' if lang == 'es' else 'All my debts', 'card', 300000, 20000, 10, apr=20, onb=True)], lang, dismissed={}, **k)
    e.pop('planDone', None)          # recién llegado: la bienvenida no deja planDone
    return e


def NOCUBRE(lang='es', **k):
    return base([deuda('t', 'Tarjeta', 'card', 3000000, 50000, 10, apr=36)], lang, **k)


def SOLOCUB(lang='es', **k):
    return base([deuda('t', 'Tarjeta', 'card', 2000000, 50000, 10, apr=36)], lang, **k)


def DOS(lang='es', **k):
    return base([deuda('t', 'Tarjeta', 'card', 3000000, 50000, 10, apr=36)], lang, planDone=False, **k)


def LISTO(lang='es', **k):
    return base([deuda('t', 'Tarjeta', 'card', 300000, 20000, 10, apr=30)], lang, **k)


def contador_de(e):
    """Spec 6l A: cuatro cosas (plan armado, lo básico, ahorro, gastos del año anotados o descartados). Contado desde el estado crudo."""
    plan = e.get('planDone') is True
    hechos = [plan, e['essentials'] > 0, e['fund']['balance'] > 0 or e['fund']['monthly'] > 0, len(e['yearly']) > 0 or bool((e.get('dismissed') or {}).get('yearly'))]
    return TIT[e['lang']]['count'].replace('{d}', str(sum(hechos))).replace('{t}', str(len(hechos)))


async def ver(pg, f, e, tab=True):
    await pg.clock.set_fixed_time(reloj_de(fecha(f)))
    await poner(pg, e, espera=300)
    if tab:
        await a_pestana(pg, 'today'); await esperar(pg, 250)
    return await pg.evaluate(VISTO)


def comparar(v, esperado, lang='es'):
    """esperado = [(k, clave del título)] en el orden de pantalla. Devuelve la lista de diferencias (vacía si calza)."""
    malos = []
    visto = [(p['k'], p['num'], p['titulo']) for p in v['pasos']]
    quiero = [(k, f'0{i + 1}', TIT[lang][tk]) for i, (k, tk) in enumerate(esperado)]
    if visto != quiero:
        malos.append(f'se ve {visto}, debía verse {quiero}')
    if any(not p['numVisible'] for p in v['pasos']):
        malos.append('un número no se ve')
    tops = [p['top'] for p in v['pasos']]
    if tops != sorted(tops) or len(set(tops)) != len(tops):
        malos.append(f'las filas no van una debajo de otra: {tops}')
    return malos


def corto(v):
    return [f"{p['num']} {p['titulo']}" for p in v['pasos']]


async def _dos_pasos(nueva, armar, primero, lista, fechas=('2026-11-01', HOY, '2026-12-20'), sin_plan=False):
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha(HOY)))
    malos, vistos = {}, {}
    for f in fechas:
        for nm, e in (('sin_monto', armar()), ('monto_2025', armar(aguinaldo=500000, aguiYear=2025))):
            v = await ver(pg, f, e)
            vistos[f'{f} {nm}'] = corto(v)
            m = comparar(v, [primero, ('agui', 'agui')])
            if v['lista'] != lista:
                m.append(f"lista {v['lista']}, debía ser {lista}")
            if sin_plan and (TIT['es']['plan'] in v['texto'] or any(p['k'] == 'plan' for p in v['pasos'])):
                m.append('«Armá tu plan» sale en la tarjeta de pasos')
            if len(v['pasos']) > 1 and v['pasos'][-1]['accion'] != 'agui-step':
                m.append(f"el paso de abajo lleva data-action={v['pasos'][-1]['accion']!r}")
            if m:
                malos[f'{f} {nm}'] = m
    R['info_vistos'] = vistos
    R['ok_dos_pasos_urgente_y_aguinaldo'] = not malos
    if malos:
        R['diferencias'] = malos
    R['errores'] = errs; await ctx.close()
    return R


async def caso_nuevo(nueva):
    """1 · Recién llegado: 01 «Armá tu plan», 02 «Tu aguinaldo»."""
    return await _dos_pasos(nueva, NUEVO, ('plan', 'plan'), ['plan', 'agui', 'ess', 'fund', 'yearly'])


async def caso_no_cubre(nueva):
    """2 · Plan armado y pago que no cubre: 01 «Tu pago no cubre los intereses», 02 aguinaldo. También con el pago que solo cubre."""
    R = await _dos_pasos(nueva, NOCUBRE, ('under', 'under'), ['under', 'agui', 'ess', 'fund'])
    R2 = await _dos_pasos(nueva, SOLOCUB, ('under', 'eq'), ['under', 'agui', 'ess', 'fund'], fechas=(HOY,))
    R['info_vistos_solo_cubre'] = R2['info_vistos']
    R['ok_solo_cubre_y_aguinaldo'] = R2['ok_dos_pasos_urgente_y_aguinaldo']
    if 'diferencias' in R2:
        R['diferencias_solo_cubre'] = R2['diferencias']
    R['errores_solo_cubre'] = R2['errores']
    return R


async def caso_dos_cosas(nueva):
    """3 · Las dos cosas: 01 no cubre, 02 aguinaldo; «Armá tu plan» queda tercero en la lista y no sale en la tarjeta de pasos."""
    return await _dos_pasos(nueva, DOS, ('under', 'under'), ['under', 'plan', 'agui', 'ess', 'fund'], sin_plan=True)


async def _un_paso(pg, f, e, k, tk, lista, malos, vistos, nombre):
    v = await ver(pg, f, e)
    vistos[nombre] = corto(v)
    m = comparar(v, [(k, tk)], e['lang'])
    if v['lista'] != lista:
        m.append(f"lista {v['lista']}, debía ser {lista}")
    if m:
        malos[nombre] = m
    return v


async def caso_solo_aguinaldo(nueva):
    """4 · Plan armado, pago que cubre, con lo básico y el ahorro pendientes: un solo paso, el del aguinaldo (como 6bn.8)."""
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha(HOY)))
    malos, vistos = {}, {}
    for f in ('2026-11-01', HOY, '2026-12-20'):
        await _un_paso(pg, f, LISTO(), 'agui', 'agui', ['agui', 'ess', 'fund'], malos, vistos, f)
    await _un_paso(pg, HOY, LISTO(aguinaldo=500000, aguiYear=2025), 'agui', 'agui', ['agui', 'ess', 'fund'], malos, vistos, HOY + ' monto_2025')
    R['info_vistos'] = vistos
    R['ok_un_solo_paso_el_aguinaldo'] = not malos
    if malos:
        R['diferencias'] = malos
    R['errores'] = errs; await ctx.close()
    return R


async def caso_fuera_de_fecha(nueva):
    """5 · Fuera de fechas con «las dos cosas» (y con los otros estados): un solo paso, sin aguinaldo."""
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha(HOY)))
    malos, vistos = {}, {}
    for f in ('2026-10-15', '2026-10-31', '2026-12-21', '2026-12-22', '2027-01-05'):
        v = await _un_paso(pg, f, DOS(), 'under', 'under', ['under', 'plan', 'ess', 'fund'], malos, vistos, f + ' dos')
        if 'agui' in (v['lista'] or []) or TIT['es']['agui'] in v['texto']:
            malos.setdefault(f + ' dos', []).append('sale el aguinaldo')
    for f in ('2026-10-15', '2026-12-22'):
        await _un_paso(pg, f, NUEVO(), 'plan', 'plan', ['plan', 'ess', 'fund', 'yearly'], malos, vistos, f + ' nuevo')
        await _un_paso(pg, f, LISTO(), 'ess', 'ess', ['ess', 'fund'], malos, vistos, f + ' listo')
    # control: el mismo estado dentro de fechas sí trae el aguinaldo (si no, este caso no mide nada)
    v = await ver(pg, HOY, DOS())
    R['ok_control_en_fecha_si_sale_el_aguinaldo'] = 'agui' in (v['lista'] or [])
    R['info_vistos'] = vistos
    R['ok_fuera_de_fecha_un_paso_sin_aguinaldo'] = not malos
    if malos:
        R['diferencias'] = malos
    R['errores'] = errs; await ctx.close()
    return R


async def caso_ya_anotado(nueva):
    """6 · Con el aguinaldo de este año anotado: un solo paso (recién llegado, y también con las dos cosas)."""
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha(HOY)))
    malos, vistos = {}, {}
    for f in (HOY, '2026-12-01'):
        await _un_paso(pg, f, NUEVO(aguinaldo=500000, aguiYear=2026), 'plan', 'plan', ['plan', 'ess', 'fund', 'yearly'], malos, vistos, f + ' nuevo')
        await _un_paso(pg, f, DOS(aguinaldo=500000, aguiYear=2026), 'under', 'under', ['under', 'plan', 'ess', 'fund'], malos, vistos, f + ' dos')
        await _un_paso(pg, f, LISTO(aguinaldo=500000, aguiYear=2026), 'ess', 'ess', ['ess', 'fund'], malos, vistos, f + ' listo')
    R['info_vistos'] = vistos
    R['ok_con_el_monto_de_este_anio_un_solo_paso'] = not malos
    if malos:
        R['diferencias'] = malos
    R['errores'] = errs; await ctx.close()
    return R


async def caso_contador(nueva):
    """7 · El contador «{done} de {total}» no cambia: el mismo con el paso del aguinaldo (11 nov) y sin él (15 oct), y el que se cuenta desde el estado.
    Estos valores son los mismos que da e9c39cbd (se corre esta prueba contra esa app: este caso pasa allá)."""
    R = {}
    for L in ('es', 'en'):
        ctx, pg, errs = await nueva(390, 844, locale='es-CR' if L == 'es' else 'en-US', reloj=reloj_de(fecha(HOY)))
        for nm, armar, quiero in (('nuevo', NUEVO, (0, 4)), ('no_cubre', NOCUBRE, (2, 4)), ('dos_cosas', DOS, (1, 4))):
            e = armar(L)
            esperado = contador_de(e)
            sin = await ver(pg, '2026-10-15', e)
            con = await ver(pg, HOY, e)
            R[f'info_{L}_{nm}'] = {'oct': sin['contador'], 'nov': con['contador'], 'esperado': esperado}
            R[f'ok_control_{L}_{nm}_modelo'] = esperado == TIT[L]['count'].replace('{d}', str(quiero[0])).replace('{t}', str(quiero[1]))
            R[f'ok_{L}_{nm}_contador_igual_con_y_sin_aguinaldo'] = bool(con['contador']) and sin['contador'] == con['contador']
            R[f'ok_{L}_{nm}_contador_del_estado'] = con['contador'] == esperado
            R[f'ok_control_{L}_{nm}_en_nov_esta_el_aguinaldo'] = 'agui' in (con['lista'] or []) and 'agui' not in (sin['lista'] or [])
        R[f'errores_{L}'] = errs; await ctx.close()
    return R


async def caso_numeros_320(nueva):
    """8 · 01 y 02 visibles, en español y en inglés, a 320, 360 y 390 px; a 320 nada fuera de pantalla ni cortado en la tarjeta de pasos."""
    R = {}
    for L in ('es', 'en'):
        for W in (320, 360, 390):
            ctx, pg, errs = await nueva(W, 740, locale='es-CR' if L == 'es' else 'en-US', reloj=reloj_de(fecha(HOY)))
            for nm, armar, primero in (('nuevo', NUEVO, ('plan', 'plan')), ('no_cubre', NOCUBRE, ('under', 'under')), ('solo_cubre', SOLOCUB, ('under', 'eq')),
                                       ('dos_cosas', DOS, ('under', 'under'))):
                v = await ver(pg, HOY, armar(L))
                m = comparar(v, [primero, ('agui', 'agui')], L)
                med = await pg.evaluate(MEDIDAS)
                if med is None:
                    m.append('no hay tarjeta de pasos')
                else:
                    m += med['malos']
                    if med['pagina'] > med['W']:
                        m.append(f"la página mide {med['pagina']} en {med['W']}")
                    if len(med['filas']) != 2:
                        m.append(f"{len(med['filas'])} filas, debían ser 2")
                k = f'{L}_{W}_{nm}'
                R[f'info_{k}'] = {'pasos': corto(v), 'filas': med and med['filas'], 'tarjeta': med and med['tarjeta']}
                R[f'ok_{k}'] = not m
                if m:
                    R[f'diferencias_{k}'] = m[:8]
            R[f'errores_{L}_{W}'] = errs; await ctx.close()
    return R


async def caso_toque(nueva):
    """9 · Tocar el paso del aguinaldo (el de abajo, 02) con el pago que no cubre abre lo mismo que cuando va solo (LISTO, 6bn.8): «Lo que te llega al mes»
    en «Cambiar», con el campo del aguinaldo vacío y con el foco (6bn.3, 66-Q4). Y tocar el de arriba (01) sigue llevando a Deudas."""
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha(HOY)))
    hojas = {}
    for nm, e, n in (('solo', LISTO(), 1), ('no_cubre', NOCUBRE(), 2), ('nuevo', NUEVO(), 2)):
        v = await ver(pg, HOY, e)
        fila = [p for p in v['pasos'] if p['k'] == 'agui']
        R[f'ok_{nm}_el_paso_lleva_agui_step'] = len(fila) == 1 and fila[0]['accion'] == 'agui-step' and len(v['pasos']) == n and v['pasos'][-1]['k'] == 'agui'
        if not fila:
            hojas[nm] = None; continue
        await pg.click('#stepsCard [data-step=agui] button.step'); await esperar(pg, 600)
        hojas[nm] = await pg.evaluate(HOJA)
        R[f'info_{nm}_hoja'] = hojas[nm]
        h = hojas[nm]
        R[f'ok_{nm}_abre_cambiar_con_el_aguinaldo_vacio'] = bool(h) and h['campoAgui'] == '' and h['campoVisible'] and h['guardar']
        R[f'ok_{nm}_foco_en_el_aguinaldo'] = bool(h) and h['foco'] == 'sAgui'
        if nm == 'no_cubre' and h:      # y guarda: con ₡600,000 el paso se va y queda uno solo, el urgente
            await pg.fill('#sAgui', '600000'); await esperar(pg, 200)
            await pg.click('#sheet [data-action=ing-save]'); await esperar(pg, 600)
            await pg.evaluate("()=>closeSheet(true)"); await esperar(pg, 400)
            await a_pestana(pg, 'today'); await esperar(pg, 300)
            d = await pg.evaluate(VISTO)
            R['info_no_cubre_despues_de_guardar'] = corto(d)
            R['ok_no_cubre_despues_de_guardar_queda_un_paso'] = comparar(d, [('under', 'under')]) == []
    R['ok_la_misma_hoja_que_cuando_va_solo'] = bool(hojas.get('solo')) and hojas.get('no_cubre') == hojas.get('solo')
    # el paso de arriba sigue haciendo lo suyo
    v = await ver(pg, HOY, NOCUBRE())
    if v['pasos'] and v['pasos'][0]['k'] == 'under':
        await pg.click('#stepsCard [data-step=under] button.step'); await esperar(pg, 600)
        R['info_tab_tras_tocar_01'] = await pg.evaluate("()=>{const a=document.querySelector('nav .tab.active,[data-action=tab].active,[data-action=tab][aria-current],[data-action=tab][aria-selected=true]');return a?a.dataset.tab:null}")
        R['ok_el_01_lleva_a_deudas'] = R['info_tab_tras_tocar_01'] == 'debts' and not await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')}")
    else:
        R['ok_el_01_lleva_a_deudas'] = False
    R['errores'] = errs; await ctx.close()
    return R


CASOS = [('nuevo', caso_nuevo), ('no_cubre', caso_no_cubre), ('dos_cosas', caso_dos_cosas), ('solo_aguinaldo', caso_solo_aguinaldo), ('fuera_de_fecha', caso_fuera_de_fecha),
         ('ya_anotado', caso_ya_anotado), ('contador', caso_contador), ('numeros_320', caso_numeros_320), ('toque', caso_toque)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'agui_q v7.114'))
