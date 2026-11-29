"""t11-pagaste-todo · spec 6t.4 (DECIDIDO B, texto aprobado) y 6t.5 puntos 1 a 4 y 7, con la hoja de «Ya pagué» de verdad.

390 × 844, español, reloj 28 oct 2026, deudas al 0 % (así la parte de cada una sale exacta de la regla de bola de nieve):
  Tarjeta A (x) saldo ₡30,000, mín. ₡5,000, vence el 10; Tarjeta B (y) ₡200,000, mín. ₡10,000, el 20; Préstamo C (z) ₡500,000, mín. ₡25,000, el 25.
  Pago al mes D = ₡100,000. Mínimos 40,000; lo de más (60,000) va a la de menor saldo: Tarjeta A queda saldada con 30,000 y lo que sobra (35,000)
  pasa a Tarjeta B. Partes: A 30,000, B 45,000, C 25,000 (control: la app da esas mismas).
  a) «Anotar el pago» de Tarjeta B por ₡20,000 → en vez de cerrar, la hoja pregunta: «¿Pagaste todo lo de Tarjeta B este mes?», cajitas
     «Según tu plan» ₡45,000 y «Pagaste» ₡20,000 (y el formulario ya no se ve), botones «Sí, era todo» y «No, me falta pagar», y «Si era todo, tenés ₡25,000 más para
     gastar este mes.»; todavía no se guardó nada. «Sí, era todo» → como hoy al guardar un pago (spec f44fc02, 6e8): la pregunta se va, sale
     el aviso de las horas y se vuelve a «Pagos de este mes», ya al día (en g, abierto desde la tarjeta de Hoy, no queda hoja); lo mismo con
     «No» en b, c2 y g; el pago se guarda como se escribió, con all: 1; D' = 75,000: «Tus deudas»
     «Pagado ✓» −₡20,000 y «Por pagar» −₡55,000; lo que te queda sube ₡25,000 (₡387,500) en «Tu mes», arriba y Hoy               (falla)
  f) sigue de a: «Deshacer el último pago» (desde la v7.111, spec 6cb: Progreso → «Historial de pagos ›» → al final de la hoja) → el pago y la marca se van; vuelve D (una fila −₡100,000; ₡362,500)
     (falla porque en a no hubo marca; lo de después de Deshacer ya da con la v7.70.1)
  b) lo mismo con «No, me falta pagar» → el pago se guarda sin marca; «Pagado ✓» −₡20,000 y «Por pagar» −₡80,000; ₡362,500     (falla)
  c) Tarjeta B por ₡5,000 (menos que su mínimo de ₡10,000) → no hay pregunta; se guarda; −₡5,000 y −₡95,000          (la pregunta: pasa)
  c2) Tarjeta B por ₡10,000 (justo el mínimo) → sí hay pregunta, con «tenés ₡35,000 más»                                         (falla)
  d) deuda por terminar (6t.5 punto 8): Tarjeta W saldo ₡20,000, mín. ₡20,000, y Tarjeta B; pago de ₡15,000 a W → no hay pregunta (el mínimo
     se mide con el saldo de inicio de mes, ₡20,000, no con los ₡5,000 de después)                                     (la pregunta: pasa)
  e) Tarjeta B por ₡20,000 con fecha del 28 de setiembre (mes pasado) → no hay pregunta; se guarda con esa fecha            (la pregunta: pasa)
     v7.116 · spec 6bu.18 (b2-15, Wil 13 nov 07:23:17Z y 08:08:10Z): una fecha anterior al inicio del plan no se guarda. Sin S.startAt y sin
     pagos el inicio es el 1 del mes de hoy (1 oct), así que el caso e lleva S.startAt = 2026-09-15 (inicio: 1 set) y sigue igual que antes.
  e0) (6bu.18) lo mismo sin S.startAt y sin pagos: no se anota nada, la hoja sigue abierta con el formulario y el aviso dice «Esa fecha es de
     antes de tu plan. Elegí una desde el 1 de octubre de 2026.»                                                                (falla con la v7.115)
  h) «Me cayó plata extra» de ₡20,000 a Tarjeta B → no hay pregunta; se guarda como extra                                  (la pregunta: pasa)
  g) «Terminás todo en unos {n} meses.» (Deudas) con una sola tarjeta al 0 %, saldo ₡1,000,000, mín. ₡20,000, pago al mes ₡100,000, pago de
     ₡50,000: con «No» el mes se cierra suponiendo que pagás los ₡50,000 que faltan (900,000 → 9 meses más); con «Sí» no (950,000 → 10 más).
     Con MARCA_MUEVE_PLAN encendido (lo que pide 6t.5 punto 7): n(Sí) = n(No) + 1. Si la app trae el interruptor apagado, n(Sí) = n(No).   (falla)
El inglés de la pregunta se escribe al construir (6t.4): no se prueba. Los pagos de la bienvenida (pre) tampoco (ver LEEME).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7702 import (base, deuda, modelo_mes, leer_todo, textos, revisar_mes, fecha, solo_este, RELOJ, ir, hoja_abierta, cerrar_hoja,  # noqa: E402
                    guardado_todo_js, esperar, tx_app, un_toque_al_fondo)

HOY = fecha(RELOJ)
PARTES = {'x': 30000, 'y': 45000, 'z': 25000}


def deudas3():
    return [deuda('x', 'Tarjeta A', 'card', 30000, 5000, 10, apr=0), deuda('y', 'Tarjeta B', 'card', 200000, 10000, 20, apr=0),
            deuda('z', 'Préstamo C', 'loan', 500000, 25000, 25, apr=0)]


def est3(debts=None, budget=100000):
    e = base(budget=budget)
    e['debts'] = debts or deudas3()
    e['payments'] = []
    return e


def con_pago(est, did, f, tot, **k):
    """El estado que la app debería haber guardado: el pago y el saldo bajado (deudas al 0 %: todo el total es capital)."""
    import json
    e = json.loads(json.dumps(est))
    e['payments'].append(dict({'id': 'm' + str(len(e['payments'])), 'debt': did, 'date': f, 'total': tot, 'interest': 0, 'ins': 0}, **k))
    for d in e['debts']:
        if d['id'] == did:
            d['balance'] = max(0, d['balance'] - tot)
    return e


PAGASTE_JS = r"""()=>{const N=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();const sh=document.getElementById('sheet');
  if(!sh||!sh.classList.contains('open'))return null;const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'};
  return {texto:N(sh.innerText),botones:[...sh.querySelectorAll('button,[role=button]')].filter(vis).map(b=>N(b.textContent)),form:!!document.querySelector('#sheet [data-action=pay-confirm]')&&vis(document.querySelector('#sheet [data-action=pay-confirm]'))}}"""


ORIGEN = {}   # de dónde se abrió el último «Ya pagué»: 'tarjeta' (Hoy) o 'pagos' («Pagos de este mes», con su título y la fila de la deuda antes)


async def titulo_hoja(pg):
    return await pg.evaluate("()=>{const h=document.querySelector('#sheet.open h3, #sheet.open h2');return h?String(h.textContent).replace(/\\s+/g,' ').trim():null}")


async def fila_pagos(pg, did):
    """La fila de la deuda en «Pagos de este mes» (la fila que tiene su botón mp-pick), su texto; None si no está."""
    return await pg.evaluate("(id)=>{const b=document.querySelector('#sheet.open [data-action=mp-pick][data-id=\"'+id+'\"]');const r=b&&(b.closest('.mp-row')||b.parentElement);return r?String(r.innerText).replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim():null}", did)


async def pagar(pg, did, monto, fecha_pago=None):
    """«Ya pagué» de la deuda `did` desde Deudas: escribe el total (y la fecha) y toca «Anotar el pago». Devuelve lo que la hoja dice después
    (None si la hoja se cerró, como hoy)."""
    # «Ya pagué» de esa deuda: el de la tarjeta de Hoy si es la que sigue; si no, en «Pagos de este mes» (Hoy → la hoja del mes)
    await cerrar_hoja(pg)
    await ir(pg, 'today')
    directo = await pg.evaluate("(id)=>{const b=document.querySelector('#view .focus-card [data-action=pay][data-id=\"'+id+'\"]');if(!b)return false;b.click();return true}", did)
    ok = directo or await pg.evaluate("()=>{const b=document.querySelector('#view [data-action=month]');if(!b)return false;b.click();return true}")
    await esperar(pg, 500)
    ORIGEN.clear(); ORIGEN.update(desde='tarjeta' if directo else 'pagos', deuda=did)
    if ok and not directo:   # en «Pagos de este mes» se elige la deuda (mp-pick) y el botón «Ya pagué» de abajo pasa a ser el de esa deuda
        ORIGEN.update(titulo=await titulo_hoja(pg), fila=await fila_pagos(pg, did))
        await pg.evaluate("(id)=>{const b=document.querySelector('#sheet [data-action=mp-pick][data-id=\"'+id+'\"]');if(b)b.click()}", did)
        await esperar(pg, 350)
        ok = await pg.evaluate("(id)=>{const b=document.querySelector('#sheet [data-action=pay][data-id=\"'+id+'\"]');if(!b)return false;b.click();return true}", did)
    if not ok:
        return {'error': 'sin botón de pago'}
    await esperar(pg, 500)
    if not await pg.locator('#pTotal').count():
        return {'error': 'sin hoja de pago'}
    await pg.fill('#pTotal', str(monto))
    if fecha_pago:
        await pg.evaluate("(v)=>{const e=document.getElementById('pDate');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}", fecha_pago)
    await pg.evaluate("()=>document.querySelector('#sheet [data-action=pay-confirm]').click()")
    await esperar(pg, 900)
    return await pg.evaluate(PAGASTE_JS) or {'texto': '', 'botones': [], 'form': False, 'cerrada': True}


def sin_pregunta(q):
    """Se guardó como hoy: la hoja no pregunta y el formulario de «Ya pagué» ya no está (la hoja se cerró o volvió a «Pagos de este mes»)."""
    return bool(q) and 'error' not in q and '¿Pagaste todo' not in q['texto'] and not q['form']


def es_pregunta(q, nombre):
    return bool(q) and 'error' not in q and f'¿Pagaste todo lo de {nombre} este mes?' in q['texto']


async def despues(R, k, pg, faltan=None):
    """6t.4, después de «Sí» o «No» (spec f44fc02): lo mismo que hoy al guardar un pago (closeSheet(), regla de 6e8 «una hoja abierta desde otra
    vuelve a ella»): la pregunta se va, sale el aviso de las horas («Pago anotado. …», pay_toast) y
      · si «Ya pagué» se abrió desde «Pagos de este mes» (a, b, c2): se vuelve a esa hoja, ya al día (la fila de la deuda cambió; con «No» dice
        «Faltan {resto}», con «Sí» ya no dice «Faltan»), sin la pregunta y sin el formulario de «Ya pagué»;
      · si se abrió desde la tarjeta de Hoy (g): no queda ninguna hoja abierta."""
    abierta = await hoja_abierta(pg)
    aviso = await pg.evaluate("()=>{const e=document.getElementById('toast');return e?String(e.textContent).replace(/\\s+/g,' ').trim():null}")
    pre = ((await tx_app(pg, 'pay_toast', hours='§')) or '§').split('§')[0].strip()
    q = await pg.evaluate(PAGASTE_JS)
    titulo = await titulo_hoja(pg) if abierta else None
    fila = await fila_pagos(pg, ORIGEN.get('deuda')) if abierta else None
    R[f'info_{k}_despues'] = {'desde': ORIGEN.get('desde'), 'hoja_abierta': abierta, 'titulo_de_la_hoja': titulo, 'titulo_antes': ORIGEN.get('titulo'),
                              'fila_antes': ORIGEN.get('fila'), 'fila_despues': fila, 'aviso': aviso, 'aviso_empieza': pre}
    if ORIGEN.get('desde') == 'pagos':
        sin_nada = bool(q) and '¿Pagaste todo' not in q['texto'] and not q['form']
        R[f'ok_{k}_vuelve_a_pagos_de_este_mes'] = abierta and bool(titulo) and titulo == ORIGEN.get('titulo') and fila is not None
        R[f'ok_{k}_sin_pregunta_ni_formulario'] = abierta and sin_nada
        al_dia = fila is not None and fila != ORIGEN.get('fila')
        al_dia = al_dia and ((f'Faltan {faltan}' in fila) if faltan else ('Faltan' not in fila))
        R[f'ok_{k}_pagos_al_dia'] = al_dia
        # revisor F1: UN toque al fondo cierra «Pagos de este mes» (se abrió desde Hoy) y no deja la pregunta ni el formulario; no cambia lo guardado
        antes = pagos_de(await guardado(pg))
        await un_toque_al_fondo(pg)
        q2 = await pg.evaluate(PAGASTE_JS)
        R[f'info_{k}_un_toque'] = {'hoja_abierta': await hoja_abierta(pg), 'texto': ((q2 or {}).get('texto') or '')[:120]}
        R[f'ok_{k}_un_toque_cierra'] = not await hoja_abierta(pg)
        R[f'ok_{k}_un_toque_no_cambia_lo_guardado'] = pagos_de(await guardado(pg)) == antes
    else:
        R[f'ok_{k}_ninguna_hoja_abierta'] = not abierta
    R[f'ok_{k}_aviso_de_las_horas'] = bool(aviso) and bool(pre) and aviso.startswith(pre)


async def tocar_boton(pg, texto):
    ok = await pg.evaluate("""(T)=>{const N=s=>String(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();const sh=document.getElementById('sheet');if(!sh)return false;
      const c=[...sh.querySelectorAll('button,[role=button]')].filter(b=>N(b.textContent).includes(T)&&b.getBoundingClientRect().width>0);
      const m=c.filter(b=>!c.some(o=>o!==b&&b.contains(o)));if(!m.length)return false;m[0].setAttribute('data-v7702','1');return true}""", texto)
    if ok:
        await pg.evaluate("()=>{const e=document.getElementById('toast');if(e)e.textContent=''}")
        await pg.click('[data-v7702="1"]')
        await pg.evaluate("()=>document.querySelectorAll('[data-v7702]').forEach(e=>e.removeAttribute('data-v7702'))")
        await esperar(pg, 900)
    return ok


def revisar_pregunta(R, k, q, nombre, parte, pagaste, resto):
    sale = es_pregunta(q, nombre)
    R[f'info_{k}_hoja'] = q
    R[f'ok_{k}_pregunta_sale'] = sale
    tx = q['texto'] if sale else ''
    # las etiquetas de las cajitas pueden ir en mayúsculas por CSS (innerText las da así): sin distinguir mayúsculas
    R[f'ok_{k}_cajita_segun_tu_plan'] = bool(re.search(r'Según tu plan\W{0,6}' + re.escape(parte), tx, re.I))
    R[f'ok_{k}_cajita_pagaste'] = bool(re.search(r'Pagaste\W{0,6}' + re.escape(pagaste), tx, re.I))
    R[f'ok_{k}_botones'] = sale and any('Sí, era todo' in b for b in q['botones']) and any('No, me falta pagar' in b for b in q['botones'])
    R[f'ok_{k}_linea'] = f'Si era todo, tenés {resto} más para gastar este mes.' in tx
    R[f'ok_{k}_sin_formulario_debajo'] = sale and not q['form']


async def guardado(pg):
    return await pg.evaluate(guardado_todo_js())


def pagos_de(g):
    return [{k: p.get(k) for k in ('debt', 'date', 'total', 'extra', 'all')} for p in (g or {}).get('payments', [])]


async def mes(R, k, pg, est, TX, partes=None):
    await cerrar_hoja(pg)
    L = await leer_todo(pg)
    M = modelo_mes(est, HOY, partes=partes)
    revisar_mes(R, k, L, M, TX)
    return M


TERMINAS = re.compile(r'Terminás todo en unos (\d+) meses')


async def terminas(pg):
    await cerrar_hoja(pg)
    await ir(pg, 'debts')
    t = await pg.evaluate("()=>String(document.getElementById('view').innerText).replace(/\\s+/g,' ')")
    m = TERMINAS.search(t)
    return int(m.group(1)) if m else None


async def caso(nueva):
    R = {}
    est0 = est3()
    # control: las partes del plan de este mes son las de la regla (si no, el escenario está mal armado, no la app)
    ctx, pg, errs = await nueva(est=est0)
    TX = await textos(pg)
    partes_app = await pg.evaluate("()=>Object.fromEntries(monthPayments().map(x=>[x.d.id,x.plan]))")
    R['info_partes_app'] = partes_app
    R['ok_control_partes'] = partes_app == PARTES

    # a) «Sí, era todo»
    q = await pagar(pg, 'y', 20000)
    revisar_pregunta(R, 'a', q, 'Tarjeta B', '₡45,000', '₡20,000', '₡25,000')
    g = await guardado(pg)
    R['info_a_antes_de_tocar'] = pagos_de(g)
    R['ok_a_nada_guardado_antes_de_tocar'] = es_pregunta(q, 'Tarjeta B') and pagos_de(g) == [] and next(d for d in g['debts'] if d['id'] == 'y')['balance'] == 200000
    R['ok_a_toca_si'] = es_pregunta(q, 'Tarjeta B') and await tocar_boton(pg, 'Sí, era todo')
    await despues(R, 'a_si', pg)
    g = await guardado(pg)
    R['info_a_guardado'] = pagos_de(g)
    R['ok_a_guardado_con_marca'] = pagos_de(g) == [{'debt': 'y', 'date': '2026-10-28', 'total': 20000, 'extra': None, 'all': 1}]
    R['ok_a_saldo'] = next(d for d in g['debts'] if d['id'] == 'y')['balance'] == 180000
    est_a = con_pago(est0, 'y', '2026-10-28', 20000, all=1)
    M = await mes(R, 'a_si', pg, est_a, TX, partes=PARTES)
    R['ok_control_a_modelo'] = M['D'] == 75000 and M['queda'] == 387500
    # f) Deshacer · v7.111, spec 6cb (Y): «Deshacer el último pago» ya no está en Progreso; va al final de la hoja «Historial de pagos» (shPays),
    # que abre la fila «Historial de pagos ›», «con el mismo botón y la misma confirmación»
    await ir(pg, 'progress')
    hp = pg.locator('#view [data-action=pays]')
    R['ok_f_hay_fila_historial'] = await hp.count() == 1
    if await hp.count():
        await hp.scroll_into_view_if_needed(); await hp.click(); await esperar(pg, 600)
    ub = pg.locator('#sheet [data-action=undo-pay]')
    R['ok_f_habia_marca'] = R['ok_a_guardado_con_marca']   # sin la marca de a, Deshacer no prueba nada
    R['ok_f_hay_deshacer'] = await ub.count() == 1
    if await ub.count():
        await ub.scroll_into_view_if_needed(); await ub.click(); await esperar(pg, 500)
        if await pg.locator('#confirmYes').count() and await pg.locator('#confirmYes').is_visible():
            await pg.click('#confirmYes'); await esperar(pg, 900)
    g = await guardado(pg)
    R['info_f_guardado'] = pagos_de(g)
    R['ok_f_sin_pago_ni_marca'] = pagos_de(g) == [] and next(d for d in g['debts'] if d['id'] == 'y')['balance'] == 200000
    M = await mes(R, 'f_deshacer', pg, est0, TX)
    R['ok_control_f_modelo'] = M['D'] == 100000 and M['queda'] == 362500
    R['errores_af'] = errs
    await ctx.close()

    # b) «No, me falta pagar»
    ctx, pg, errs = await nueva(est=est0)
    TX = await textos(pg)
    q = await pagar(pg, 'y', 20000)
    revisar_pregunta(R, 'b', q, 'Tarjeta B', '₡45,000', '₡20,000', '₡25,000')
    R['ok_b_toca_no'] = es_pregunta(q, 'Tarjeta B') and await tocar_boton(pg, 'No, me falta pagar')
    await despues(R, 'b_no', pg, faltan='₡25,000')
    g = await guardado(pg)
    R['info_b_guardado'] = pagos_de(g)
    R['ok_b_guardado_sin_marca'] = pagos_de(g) == [{'debt': 'y', 'date': '2026-10-28', 'total': 20000, 'extra': None, 'all': None}]
    await mes(R, 'b_no', pg, con_pago(est0, 'y', '2026-10-28', 20000), TX)
    R['errores_b'] = errs
    await ctx.close()

    # c) menos que el mínimo; c2) justo el mínimo
    for k, monto, sale, resto in (('c_menos_del_minimo', 5000, False, None), ('c2_justo_el_minimo', 10000, True, '₡35,000')):
        ctx, pg, errs = await nueva(est=est0)
        TX = await textos(pg)
        q = await pagar(pg, 'y', monto)
        if sale:
            revisar_pregunta(R, k, q, 'Tarjeta B', '₡45,000', '₡10,000', resto)
            R[f'ok_{k}_toca_no'] = await tocar_boton(pg, 'No, me falta pagar')
            await despues(R, k, pg, faltan=resto)
        else:
            R[f'info_{k}_hoja'] = q
            R[f'ok_{k}_sin_pregunta'] = sin_pregunta(q)
            g = await guardado(pg)
            R[f'ok_{k}_guardado'] = pagos_de(g) == [{'debt': 'y', 'date': '2026-10-28', 'total': monto, 'extra': None, 'all': None}]
            await mes(R, k, pg, con_pago(est0, 'y', '2026-10-28', monto), TX)
        R[f'errores_{k}'] = errs
        await ctx.close()

    # d) deuda por terminar
    est_d = est3([deuda('w', 'Tarjeta W', 'card', 20000, 20000, 15, apr=0), deuda('y', 'Tarjeta B', 'card', 200000, 10000, 20, apr=0)])
    ctx, pg, errs = await nueva(est=est_d)
    TX = await textos(pg)
    pa = await pg.evaluate("()=>Object.fromEntries(monthPayments().map(x=>[x.d.id,x.plan]))")
    R['info_d_partes_app'] = pa
    R['ok_control_d_partes'] = pa.get('w') == 20000
    q = await pagar(pg, 'w', 15000)
    R['info_d_hoja'] = q
    R['ok_d_por_terminar_sin_pregunta'] = sin_pregunta(q)
    g = await guardado(pg)
    R['ok_d_guardado'] = pagos_de(g) == [{'debt': 'w', 'date': '2026-10-28', 'total': 15000, 'extra': None, 'all': None}]
    await mes(R, 'd_por_terminar', pg, con_pago(est_d, 'w', '2026-10-28', 15000), TX)
    R['errores_d'] = errs
    await ctx.close()

    # e0) v7.116 · spec 6bu.18: sin S.startAt y sin pagos el inicio del plan es el 1 del mes de hoy; el 28 set no se guarda y avisa (texto de 6bu.18)
    ctx, pg, errs = await nueva(est=est0)
    await pg.evaluate("()=>{const e=document.getElementById('toast');if(e)e.textContent=''}")
    q = await pagar(pg, 'y', 20000, '2026-09-28')
    aviso = await pg.evaluate("()=>{const e=document.getElementById('toast');return e?String(e.textContent).replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim():null}")
    R['info_e0_hoja'] = q
    R['info_e0_aviso'] = aviso
    R['ok_e0_antes_del_inicio_aviso'] = aviso == 'Esa fecha es de antes de tu plan. Elegí una desde el 1 de octubre de 2026.'
    R['ok_e0_antes_del_inicio_sigue_el_formulario'] = bool(q) and 'error' not in q and bool(q.get('form'))
    g = await guardado(pg)
    R['info_e0_guardado'] = pagos_de(g)
    R['ok_e0_antes_del_inicio_nada_guardado'] = pagos_de(g) == [] and next(d for d in g['debts'] if d['id'] == 'y')['balance'] == 200000
    R['errores_e0'] = errs
    await ctx.close()

    # e) fecha del mes pasado, con el plan empezado en setiembre (S.startAt, 6bu.18: el inicio es el 1 del mes de startAt)
    est_e = dict(est0, startAt='2026-09-15')
    ctx, pg, errs = await nueva(est=est_e)
    TX = await textos(pg)
    q = await pagar(pg, 'y', 20000, '2026-09-28')
    R['info_e_hoja'] = q
    R['ok_e_mes_pasado_sin_pregunta'] = sin_pregunta(q)
    g = await guardado(pg)
    R['info_e_guardado'] = pagos_de(g)
    R['ok_e_guardado_con_su_fecha'] = pagos_de(g) == [{'debt': 'y', 'date': '2026-09-28', 'total': 20000, 'extra': None, 'all': None}]
    await mes(R, 'e_mes_pasado', pg, con_pago(est_e, 'y', '2026-09-28', 20000), TX)
    R['errores_e'] = errs
    await ctx.close()

    # h) «Me cayó plata extra»
    ctx, pg, errs = await nueva(est=est0)
    TX = await textos(pg)
    await ir(pg, 'today')
    ok = await pg.evaluate("()=>{const b=document.querySelector('#view [data-action=extra]');if(!b)return false;b.click();return true}")
    await esperar(pg, 500)
    R['ok_control_h_hoja_extra'] = ok and await pg.locator('#xAmt').count() == 1
    if R['ok_control_h_hoja_extra']:
        await pg.fill('#xAmt', '20000')
        await pg.select_option('#xDebt', 'y')
        await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «¿De dónde salió esta plata?» → «De otro lado», el pago extra de siempre (K175, 29 nov)
        await pg.evaluate("()=>document.querySelector('#sheet [data-action=extra-confirm]').click()")
        await esperar(pg, 900)
    q = await pg.evaluate(PAGASTE_JS)
    R['info_h_hoja'] = q
    R['ok_h_extra_sin_pregunta'] = not (q and 'Pagaste todo' in q['texto'])
    g = await guardado(pg)
    R['info_h_guardado'] = pagos_de(g)
    R['ok_h_guardado_extra'] = [(p['debt'], p['total'], bool(p['extra']), p['all']) for p in pagos_de(g)] == [('y', 20000, True, None)]
    R['errores_h'] = errs
    await ctx.close()

    # g) «Terminás»
    est_g = est3([deuda('t', 'Tarjeta T', 'card', 1000000, 20000, 20, apr=0)])
    n = {}
    for k, boton in (('no', 'No, me falta pagar'), ('si', 'Sí, era todo')):
        ctx, pg, errs = await nueva(est=est_g)
        if k == 'no':
            n['antes'] = await terminas(pg)
            R['info_g_interruptor'] = await pg.evaluate("()=>{try{return typeof MARCA_MUEVE_PLAN==='undefined'?null:MARCA_MUEVE_PLAN}catch(e){return null}}")
        q = await pagar(pg, 't', 50000)
        R[f'ok_g_{k}_pregunta_sale'] = es_pregunta(q, 'Tarjeta T')
        R[f'ok_g_{k}_linea'] = bool(q) and 'Si era todo, tenés ₡50,000 más para gastar este mes.' in (q.get('texto') or '')
        R[f'ok_g_{k}_toca'] = es_pregunta(q, 'Tarjeta T') and await tocar_boton(pg, boton)
        await despues(R, f'g_{k}', pg)
        n[k] = await terminas(pg)
        R[f'errores_g_{k}'] = errs
        await ctx.close()
    R['info_g_terminas'] = n
    R['ok_control_g_se_lee'] = None not in n.values()
    apagado = R['info_g_interruptor'] is False
    R['ok_g_terminas_con_la_marca'] = None not in n.values() and (n['si'] == n['no'] if apagado else n['si'] == n['no'] + 1)
    return R


if __name__ == '__main__':
    solo_este('t11-pagaste-todo', caso)
