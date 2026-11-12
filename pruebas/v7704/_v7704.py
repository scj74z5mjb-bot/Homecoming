"""_v7704.py · lo que comparten las pruebas de la v7.70.4, spec 6t.8 (cerrar «¿Pagaste todo?» sin elegir guarda «No, me falta pagar»,
DECIDIDO A). No es una prueba.

Regla 12: la escribió alguien que NO construye la v7.70.4, solo desde el texto de 6t.8 (y 6t.4 para la pregunta y «Después de «Sí» o «No»»),
sin ver el código ni la prueba de quien construye. De la app se usa solo lo que ya existía en la v7.70.3 para LLEGAR y para LEER:
  · «Ya pagué» (la tarjeta de Hoy o «Pagos de este mes»), su campo #pTotal y «Anotar el pago» (data-action=pay-confirm), con el `pagar` de
    pruebas/v7702/t11-pagaste-todo.py, que se reusa tal cual;
  · la hoja de la pregunta: se reconoce por su título de 6t.4 («¿Pagaste todo lo de {nombre} este mes?») y sus botones por su texto
    («Sí, era todo», «No, me falta pagar»; en la v7.70.3 son data-action="pay-all" data-v="1"/"0");
  · #shade (tocar afuera), #sheet (arrastrar con un dedo de verdad por CDP; abrir/cerrar por su clase open), history.back() (el gesto o el
    botón de atrás), la tecla Escape, #toast (el aviso), «Deshacer el último pago» (data-action=undo-pay con #confirmYes; desde la v7.111, spec 6cb, al final de la hoja «Historial de pagos», que abre la fila #paysRow de Progreso);
  · lo guardado (el JSON de localStorage) y, para simular el otro teléfono, shared()/okShared()/applyShared()/save(true)/render(true), que es
    lo que hace syncNow al recibir un cambio (ver v751/v750-6.py).
Lo que se espera sale del texto: el pago que se guarda al cerrar es EL MISMO que guarda «No, me falta pagar» en la misma app (se corre «No»
en otra página con el mismo estado y el mismo reloj y se compara registro por registro, sin el id) y además el que dice 6t.4 a mano (deuda,
fecha, total, sin `all`, saldo bajado); «Tu mes» se compara con el modelo de pruebas/v7702/_v7702.py (modelo_mes).
"""
import copy, importlib.util, json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7702'))
from _v7702 import (base, deuda, modelo_mes, leer_todo, textos, revisar_mes, fecha, money, ir, hoja_abierta, cerrar_hoja,  # noqa: E402,F401
                    un_toque_al_fondo, tx_app, guardado_todo_js, correr_casos, solo_este, esperar, RELOJ, num_de)

_s = importlib.util.spec_from_file_location('t11_v7702', os.path.join(AQUI, '..', 'v7702', 't11-pagaste-todo.py'))
t11 = importlib.util.module_from_spec(_s); _s.loader.exec_module(t11)
pagar, PAGASTE_JS, es_pregunta, est3, con_pago, pagos_de, ORIGEN, titulo_hoja, fila_pagos = (
    t11.pagar, t11.PAGASTE_JS, t11.es_pregunta, t11.est3, t11.con_pago, t11.pagos_de, t11.ORIGEN, t11.titulo_hoja, t11.fila_pagos)

HOY = fecha(RELOJ)   # miércoles 28 oct 2026, 10:00 en Costa Rica
SI, NO = 'Sí, era todo', 'No, me falta pagar'

# ---------------------------------------------------------------- los dos escenarios
# «tarjeta»: una sola tarjeta al 0 % (la de t11 g): saldo ₡1,000,000, mín. ₡20,000, el 20; pago al mes ₡100,000 (toda su parte). «Ya pagué» sale
#   en la tarjeta de Hoy; un pago de ₡50,000 → la pregunta con «Según tu plan ₡100,000», «Pagaste ₡50,000», «tenés ₡50,000 más». Con «No» se
#   guarda y no queda ninguna hoja abierta (6t.4: abierta desde una tarjeta).
# «pagos»: las tres deudas de t11 (partes A 30,000, B 45,000, C 25,000); Tarjeta B por ₡20,000 desde «Pagos de este mes» → la pregunta con
#   ₡45,000 / ₡20,000 / ₡25,000. Con «No» se vuelve a «Pagos de este mes», ya al día («Faltan ₡25,000»).
ESC = {
    'tarjeta': {'est': lambda: est3([deuda('t', 'Tarjeta T', 'card', 1000000, 20000, 20, apr=0)]), 'did': 't', 'nombre': 'Tarjeta T',
                'monto': 50000, 'saldo0': 1000000, 'desde': 'tarjeta', 'faltan': '₡50,000'},
    'pagos': {'est': lambda: est3(), 'did': 'y', 'nombre': 'Tarjeta B', 'monto': 20000, 'saldo0': 200000, 'desde': 'pagos', 'faltan': '₡25,000'},
}


def esperado(e):
    """6t.4 «No, me falta pagar»: se guarda como lo escribió, sin la marca; deudas al 0 %: todo es capital (interés 0, póliza 0)."""
    return [{'debt': e['did'], 'date': HOY.isoformat(), 'total': e['monto'], 'extra': None, 'all': None}]


# ---------------------------------------------------------------- leer
ESTADO_JS = r"""()=>{const N=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const sh=document.getElementById('sheet'),sd=document.getElementById('shade'),T=document.getElementById('toast');
  const vis=e=>{if(!e)return false;const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'&&+q.opacity>0};
  const abierta=!!sh&&sh.classList.contains('open');const h=abierta?sh.querySelector('h3,h2'):null;
  const btnPA=[...document.querySelectorAll('#sheet button,#sheet [role=button]')].filter(b=>/Sí, era todo|No, me falta pagar/.test(N(b.textContent)));
  return {hoja_abierta:abierta,fondo_abierto:!!sd&&sd.classList.contains('open'),titulo:h?N(h.textContent):null,
    pregunta_en_pantalla:(abierta&&/¿Pagaste todo/.test(N(sh.innerText)))||btnPA.some(vis),
    formulario_ya_pague:!!document.querySelector('#pTotal')&&vis(document.querySelector('#pTotal'))&&abierta,
    aviso:T?N(T.textContent):null,avisos:(window.__avisos7704||[]).map(N),url:location.href,
    hc_h:(history.state&&history.state.hc)?history.state.h:0}}"""


async def estado_pantalla(pg):
    try:
        return await pg.evaluate(ESTADO_JS)
    except Exception as ex:   # la página se fue (atrás de más): se dice, no se tapa
        return {'error': type(ex).__name__ + ': ' + str(ex)[:160]}


async def guardado(pg):
    return await pg.evaluate(guardado_todo_js())


def registros(g):
    """Los pagos guardados, enteros pero sin el id (el id es al azar)."""
    return [{k: v for k, v in p.items() if k != 'id'} for p in (g or {}).get('payments', [])]


def saldo(g, did):
    return next((d['balance'] for d in (g or {}).get('debts', []) if d['id'] == did), None)


async def vaciar_aviso(pg):
    """Vacía el aviso y empieza a anotar TODO texto que salga a la vista (clase `on`) en window.__avisos7704. Spec 6at.1 (v7.96): un aviso de logro
    tapado por otro vuelve a la fila y sale cuando el otro se va; leer solo el texto de #toast al final (el último) ya no dice qué se mostró."""
    await pg.evaluate("""()=>{const e=document.getElementById('toast');if(e){e.textContent='';e.classList.remove('on')}
      window.__avisos7704=[];if(window.__obs7704)window.__obs7704.disconnect();
      if(e){const reg=()=>{const t=e.textContent;if(e.classList.contains('on')&&t&&window.__avisos7704[window.__avisos7704.length-1]!==t)window.__avisos7704.push(t)};
        window.__obs7704=new MutationObserver(reg);window.__obs7704.observe(e,{childList:true,characterData:true,subtree:true,attributes:true,attributeFilter:['class']})}}""")


async def boton_pregunta(pg, texto):
    """Marca (data-v7704) el botón de la hoja con ese texto; True si está."""
    return await pg.evaluate("""(T)=>{const N=s=>String(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
      const c=[...document.querySelectorAll('#sheet button,#sheet [role=button]')].filter(b=>N(b.textContent).includes(T)&&b.getBoundingClientRect().width>0);
      const m=c.filter(b=>!c.some(o=>o!==b&&b.contains(o)));document.querySelectorAll('[data-v7704]').forEach(e=>e.removeAttribute('data-v7704'));
      if(!m.length)return false;m[0].setAttribute('data-v7704','1');return true}""", texto)


# ---------------------------------------------------------------- las formas de cerrar (6t.8 punto 2)
async def afuera(pg, espera=900):
    """Tocar afuera: un toque en el fondo (#shade), arriba de la hoja."""
    await pg.click('#shade', position={'x': 100, 'y': 8})
    await esperar(pg, espera)


async def _cdp(pg):
    if not hasattr(pg, '_v7704_cdp'):
        pg._v7704_cdp = await pg.context.new_cdp_session(pg)
    return pg._v7704_cdp


async def arrastrar(pg, dy=260, espera=900, pasos=14):
    """Arrastrar la hoja hacia abajo con un dedo de verdad (Input.dispatchTouchEvent de CDP, como tui/_tui.py dedo_arrastre): el dedo se
    pone en la manija de arriba de #sheet y baja `dy` px. Devuelve dónde empezó."""
    r = await pg.evaluate("()=>{const s=document.getElementById('sheet').getBoundingClientRect();return {x:s.left+s.width/2,y:s.top+12,top:s.top}}")
    cs = await _cdp(pg)
    x, y0 = r['x'], r['y']
    await cs.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y0}]})
    for i in range(1, pasos + 1):
        await cs.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x, 'y': y0 + dy * i / pasos}]})
        await pg.wait_for_timeout(16)
    await cs.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
    await esperar(pg, espera)
    return r


async def atras(pg, espera=900):
    """Atrás del navegador (lo mismo que dispara el gesto del iPhone): history.back()."""
    await pg.evaluate("()=>{history.back()}")
    await esperar(pg, espera)


async def escape(pg, espera=900):
    await pg.keyboard.press('Escape')
    await esperar(pg, espera)


CIERRES = {'afuera': afuera, 'arrastrar': arrastrar, 'atras': atras, 'escape': escape}


# ---------------------------------------------------------------- llegar a la pregunta
async def abrir_pregunta(R, k, nueva, esc):
    """Página nueva con el estado del escenario, «Ya pagué» de la deuda, el monto, «Anotar el pago». Controles: la pregunta sale (6t.4) y no se
    guardó nada todavía. Devuelve (ctx, pg, errs, est)."""
    E = ESC[esc]
    est = E['est']()
    ctx, pg, errs = await nueva(est=est)
    q = await pagar(pg, E['did'], E['monto'])
    R[f'info_{k}_desde'] = ORIGEN.get('desde')
    R[f'ok_control_{k}_pregunta_sale'] = es_pregunta(q, E['nombre'])
    R[f'ok_control_{k}_desde_{E["desde"]}'] = ORIGEN.get('desde') == E['desde']
    g = await guardado(pg)
    R[f'ok_control_{k}_nada_guardado_antes'] = registros(g) == [] and saldo(g, E['did']) == E['saldo0']
    R[f'info_{k}_antes'] = await estado_pantalla(pg)
    await vaciar_aviso(pg)
    return ctx, pg, errs, est


# ---------------------------------------------------------------- «No» de referencia (en la misma app, el mismo estado y el mismo reloj)
_REF = {}


async def referencia_no(nueva, esc):
    """Lo que hace «No, me falta pagar» en ESTA app: los registros guardados (sin id), el saldo, el aviso, la hoja que queda (título) y los
    números de Hoy y de Tu plata. Se calcula una vez por escenario."""
    if esc in _REF:
        return _REF[esc]
    R = {}
    ctx, pg, errs, est = await abrir_pregunta(R, 'ref', nueva, esc)
    ok = R['ok_control_ref_pregunta_sale'] and await boton_pregunta(pg, NO)
    if ok:
        await pg.click('[data-v7704="1"]'); await esperar(pg, 900)
    P = await estado_pantalla(pg)
    g = await guardado(pg)
    fila = await fila_pagos(pg, ESC[esc]['did']) if P.get('hoja_abierta') else None
    await cerrar_hoja(pg)
    L = await leer_todo(pg)
    _REF[esc] = {'ok': bool(ok), 'registros': registros(g), 'saldo': saldo(g, ESC[esc]['did']), 'pantalla': P, 'fila_pagos': fila,
                 'hoy': L['hoy'], 'arriba': L['arriba'], 'errores': errs, 'controles': R}
    await ctx.close()
    return _REF[esc]


# ---------------------------------------------------------------- revisar «como No»
async def revisar_como_no(R, k, pg, nueva, esc, est, P=None):
    """Después de cerrar: lo guardado, el aviso, las hojas y la pantalla son los de «No» (6t.8 puntos 2 y 3; 6t.4 «Después de «Sí» o «No»»)."""
    E = ESC[esc]
    ref = await referencia_no(nueva, esc)
    R[f'ok_control_{k}_referencia_no'] = ref['ok'] and ref['registros'] and len(ref['registros']) == 1 and not ref['errores']
    P = P or await estado_pantalla(pg)
    R[f'info_{k}_despues'] = P
    if 'error' in P:
        R[f'ok_{k}_sigue_en_la_app'] = False
        return
    g = await guardado(pg)
    regs = registros(g)
    R[f'info_{k}_guardado'] = regs
    R[f'info_{k}_guardado_con_no'] = ref['registros']
    R[f'ok_{k}_un_pago_guardado'] = len(regs) == 1
    R[f'ok_{k}_el_pago_de_6t4'] = pagos_de(g) == esperado(E)
    R[f'ok_{k}_sin_marca_all'] = len(regs) == 1 and 'all' not in regs[0]
    R[f'ok_{k}_igual_que_con_no'] = regs == ref['registros']
    R[f'ok_{k}_saldo_bajo_una_vez'] = saldo(g, E['did']) == E['saldo0'] - E['monto'] == ref['saldo']
    pre = ((await tx_app(pg, 'pay_toast', hours='§')) or '§').split('§')[0].strip()
    # spec 6at.1: el aviso de las horas SALIÓ (aunque después vuelva a la vista el de un logro que él tapó): se mira todo lo que se mostró, no solo el último texto
    R[f'ok_{k}_aviso_de_las_horas'] = bool(pre) and any(a.startswith(pre) for a in P.get('avisos', []))
    # spec 6at.1: los avisos de las horas que salieron son los mismos que con «No» (el de logro que vuelve después depende del tiempo y no se compara)
    hs = [a for a in P.get('avisos', []) if pre and a.startswith(pre)]
    R[f'ok_{k}_aviso_igual_que_con_no'] = bool(hs) and hs == [a for a in ref['pantalla'].get('avisos', []) if a.startswith(pre)]
    R[f'ok_{k}_la_pregunta_no_queda'] = not P['pregunta_en_pantalla']
    R[f'ok_{k}_sin_formulario_de_ya_pague'] = not P['formulario_ya_pague']
    if E['desde'] == 'tarjeta':
        R[f'ok_{k}_ninguna_hoja_abierta'] = not P['hoja_abierta'] and not P['fondo_abierto']
    else:   # «Pagos de este mes», ya al día, como con «No»
        fila = await fila_pagos(pg, E['did']) if P['hoja_abierta'] else None
        R[f'info_{k}_fila_pagos'] = fila
        R[f'ok_{k}_vuelve_a_pagos_de_este_mes'] = P['hoja_abierta'] and P['titulo'] == ref['pantalla'].get('titulo') and fila is not None
        R[f'ok_{k}_pagos_al_dia_como_con_no'] = fila is not None and fila == ref['fila_pagos'] and f'Faltan {E["faltan"]}' in fila
    # la pantalla al día: «Tu mes» como el modelo (pendiente lo que falta, sin marca), y Hoy y arriba iguales que con «No»
    await cerrar_hoja(pg)
    TX = await textos(pg)
    L = await leer_todo(pg)
    M = modelo_mes(con_pago(est, E['did'], HOY.isoformat(), E['monto']), HOY)
    revisar_mes(R, k, L, M, TX)
    R[f'ok_{k}_hoy_y_arriba_igual_que_con_no'] = (L['hoy'], L['arriba']) == (ref['hoy'], ref['arriba'])
    R[f'ok_{k}_la_deuda_queda_pendiente'] = any(f['titulo'] == TX['mn_o_debts'] and f['linea'] == TX['mp_to_pay'] and not f['ok']
                                               for f in (L['mes'] or {}).get('filas', []))


async def deshacer(R, k, pg, est, esc):
    """«Deshacer el último pago» (Progreso, con su confirmación) quita el pago que guardó el cierre: lo guardado y «Tu mes» vuelven a lo de antes."""
    E = ESC[esc]
    # Puesta al día (12 nov) · spec 6cb, v7.111 (Progreso «Y», Wil 6 nov 16:41:47Z): «"Deshacer el último pago": hoy solo está en la tarjeta del
    # historial de Progreso. En Y pasa al final de la hoja "Historial de pagos" (shPays), debajo de la lista, con el mismo botón y la misma
    # confirmación.» Se entra por la fila «Historial de pagos ›» de Progreso (6cb punto 7). En Progreso ya no hay botón, y se comprueba.
    # Al final se cierra la hoja (6bj.2: sin pagos se cierra sola; con pagos queda abierta y al día).
    await cerrar_hoja(pg)
    await ir(pg, 'progress')
    R[f'ok_{k}_deshacer_ya_no_en_progreso_6cb'] = await pg.locator('#view [data-action=undo-pay]').count() == 0
    fila = pg.locator('#view #paysRow [data-action=pays]')
    if await fila.count():
        await fila.scroll_into_view_if_needed(); await fila.click(); await esperar(pg, 600)
    ub = pg.locator('#sheet.open [data-action=undo-pay]')
    hay = await ub.count() == 1
    R[f'ok_{k}_hay_deshacer'] = hay
    if hay:
        await ub.scroll_into_view_if_needed(); await ub.click(); await esperar(pg, 500)
        if await pg.locator('#confirmYes').count() and await pg.locator('#confirmYes').is_visible():
            await pg.click('#confirmYes'); await esperar(pg, 900)
    await cerrar_hoja(pg)
    g = await guardado(pg)
    R[f'info_{k}_guardado_despues_de_deshacer'] = registros(g)
    R[f'ok_{k}_deshacer_quita_el_pago'] = hay and registros(g) == [] and saldo(g, E['did']) == E['saldo0']
    TX = await textos(pg)
    L = await leer_todo(pg)
    revisar_mes(R, k + '_deshacer', L, modelo_mes(est, HOY), TX)


# ---------------------------------------------------------------- otro teléfono quita la deuda
QUITAR_JS = """(id)=>{const o=shared();o.debts=o.debts.filter(d=>d.id!==id);const ok=okShared(o);if(ok){applyShared(o);save(true);render(true);}return ok}"""


async def quitar_desde_otro_telefono(pg, did):
    """Lo que hace syncNow cuando llega del otro teléfono un plan sin esa deuda: okShared → applyShared → save(true) → render(true)."""
    ok = await pg.evaluate(QUITAR_JS, did)
    await esperar(pg, 500)
    return ok


# ---------------------------------------------------------------- un cierre de punta a punta
async def un_cierre(R, k, nueva, esc, forma, con_deshacer=True):
    """La pregunta abierta → se cierra con `forma` (sin tocar «Sí» ni «No») → es lo mismo que «No» (revisar_como_no) → «Deshacer» lo quita."""
    ctx, pg, errs, est = await abrir_pregunta(R, k, nueva, esc)
    if R[f'ok_control_{k}_pregunta_sale']:
        await CIERRES[forma](pg)
        await revisar_como_no(R, k, pg, nueva, esc, est)
        if con_deshacer and R.get(f'ok_{k}_un_pago_guardado'):
            await deshacer(R, k, pg, est, esc)
        elif con_deshacer:
            R[f'ok_{k}_deshacer_quita_el_pago'] = False   # sin pago guardado no hay nada que deshacer: no se puede dar por bueno
    R[f'errores_{k}'] = errs
    await ctx.close()


async def revisar_uno(R, k, pg, nueva, esc, est):
    """Para dos cierres seguidos (6t.8 punto 3): UN pago, el mismo que con «No», el saldo bajó una vez, el aviso, la pregunta no queda, y
    «Tu mes» como con un solo pago. No mira qué hoja queda (la segunda acción puede cerrar también «Pagos de este mes»)."""
    E = ESC[esc]
    ref = await referencia_no(nueva, esc)
    P = await estado_pantalla(pg)
    R[f'info_{k}_despues'] = P
    g = await guardado(pg)
    regs = registros(g)
    R[f'info_{k}_guardado'] = regs
    R[f'ok_{k}_un_solo_pago'] = len(regs) == 1
    R[f'ok_{k}_igual_que_con_no'] = regs == ref['registros']
    R[f'ok_{k}_saldo_bajo_una_vez'] = saldo(g, E['did']) == E['saldo0'] - E['monto']
    if 'error' in P:
        R[f'ok_{k}_sigue_en_la_app'] = False
        return
    pre = ((await tx_app(pg, 'pay_toast', hours='§')) or '§').split('§')[0].strip()
    # spec 6at.1: el aviso de las horas SALIÓ (aunque después vuelva a la vista el de un logro que él tapó): se mira todo lo que se mostró, no solo el último texto
    R[f'ok_{k}_aviso_de_las_horas'] = bool(pre) and any(a.startswith(pre) for a in P.get('avisos', []))
    R[f'ok_{k}_la_pregunta_no_queda'] = not P['pregunta_en_pantalla']
    R[f'ok_{k}_sin_formulario_de_ya_pague'] = not P['formulario_ya_pague']
    await cerrar_hoja(pg)
    TX = await textos(pg)
    L = await leer_todo(pg)
    revisar_mes(R, k, L, modelo_mes(con_pago(est, E['did'], HOY.isoformat(), E['monto']), HOY), TX)
