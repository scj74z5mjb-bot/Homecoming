"""k2a_f1.py · spec 6bo.7, regla 9 y punto 10 i (K2a frente a F1) · el día que se adelanta una cuota de una compra a cuotas, ¿alguna pantalla o salida
muestra un número que choque con otra?

Regla 12: lo escribió un agente que NO hizo el código, desde el texto del spec. De la app se usa lo que ya existía para LLEGAR y para LEER (las ayudas de
p006/_p006.py: estado a mano, reloj fijo en Costa Rica, la tarjeta «¿Ya pagaste?», la hoja de «Sí», `remindersICS()`).

Lo que el spec manda (10 i): son DOS contadores.
  · «faltan N» (cuotas por pagar, `cuoLeft`, con el saldo de hoy): BAJA en 1 el día del adelanto y el 1 del mes siguiente sigue igual. Se lee en cuatro
    lugares y los cuatro tienen que decir lo mismo: la fila de Deudas (`cuo_row`), la hoja de la deuda (`dv_left`), el campo de «Cambiar» (#dLeft) y el
    campo de Armá tu plan al editar (#wLeft).
  · «La próxima termina en …», «Terminás», la fecha quieta y los meses que faltan (Hoy, Deudas, Tu plata, Progreso): NO se mueven el día del adelanto
    (regla 9, con `balAdv`).
  · El calendario (.ics, el archivo y el de suscripción): «tiene que seguir avisando hasta abril y no avisar la cuota ya adelantada» (última frase de 10 i).

Estado (reloj 11 nov 2026, día de pago 10: la hoja de «Sí» llega hasta el 9 dic y trae las filas de diciembre):
  Tele  · compra a cuotas, ₡20,000 el 5, la de noviembre pagada, 5 por pagar (dic a abr: termina en abril de 2027)
  Refri · compra a cuotas, ₡30,000 el 5, la de noviembre pagada, 8 por pagar (termina en julio de 2027)
  Visa  · tarjeta ₡300,000, mínimo ₡25,000 el 20 (para que haya «Terminás»)
Casos (cada uno en ES y en EN):
  a_sin_adelanto      · «faltan 5» en los cuatro lugares; «La próxima termina en abril de 2027»; calendario de Tele: empieza el 5 dic, 5 avisos (dic a abr).
  b_adelanto_pantallas· se adelanta la de diciembre ese día (hoja de «Sí», fila de diciembre de Tele, «Ya pagué»): «faltan 4» en los cuatro; «La próxima
                        termina en …», la fila de Tele en «Tu lista» (meses y fecha) y todas las líneas de plan de las cuatro pestañas, IGUALES que antes.
  b_adelanto_calendario· en ese estado el calendario de Tele NO avisa diciembre (ya pagada) y su último aviso es en abril: DTSTART 5 ene 2027, COUNT 4.
  c_1_dic_pantallas   · con ese adelanto, el 1 dic: «faltan 4» (igual que el 11 nov), «termina en abril de 2027»; y lo mismo que quien NO adelantó y
                        anota la de diciembre el 1 dic con «Ya pagué» (regla 8).
  c_1_dic_calendario  · el 1 dic: empieza el 5 ene 2027, 4 avisos; igual en los dos caminos.
  d_nov_sin_pagar     · Tele con la de noviembre SIN pagar y el día ya pasado (6 por pagar: nov a abr): «faltan 6» en los cuatro, termina en abril, el
                        calendario empieza el 5 dic con 5 avisos (la de noviembre ya no se puede recordar, 6l B5). Aquí no hay adelanto que medir: con
                        una fila de este mes atrasada «¿Ya pagaste?» no sale (6bo.2 regla 4; medido: no sale) y, si saliera, la fila de diciembre no se
                        deja elegir (6bo.6). NO cubierto: llegar a «noviembre sin anotar + diciembre adelantada» borrando después el pago de noviembre.
  e_una_sola_compra   · (solo ES) una sola compra a cuotas: la fila sale directa en Deudas (sin «Tus cuotas»); con el adelanto «faltan 4» y su fecha en
                        «Tu lista» no se mueve.
  f_a_medias_*        · (Revisión final C1; 10 i: «una cuota adelantada A MEDIAS (lo pagado con ese mes no llega a la cuota) se sigue avisando ese mes»)
                        en la fila de diciembre de Tele se escribe ₡10,000 en vez de ₡20,000. La app no pregunta «¿Pagaste todo?». Ese día: el calendario
                        (el archivo y el de suscripción) sigue de diciembre a abril, DTSTART 5 dic 2026 y COUNT 5; «faltan 5» (queda media cuota de
                        diciembre: son 5 pagos por hacer) y «termina en abril», y las líneas de plan iguales que antes (regla 9). El 1 dic: lo mismo en
                        el calendario, y la fila de Tele en «Pagos de este mes» dice lo que falta, ₡10,000 (regla 8 c).
  g_dos_partes_*      · el adelanto completo en dos partes (₡10,000 + ₡10,000, las dos con diciembre, en la misma hoja de «Sí»): como el completo de
                        una vez: DTSTART 5 ene 2027, COUNT 4 (enero a abril), «faltan 4», «termina en abril»; el 1 dic igual.
Además, en cada lectura, tres cuentas hechas con lo que la app misma dice (no con el motor): el último aviso del calendario cae en el mes en que la app dice
que termina; ningún aviso cae en un mes cuya cuota ya está anotada ENTERA (lo anotado
con ese mes llega a la cuota; con media cuota el aviso sigue, C1); los avisos son tantos como «faltan» (menos la de este mes si su día ya pasó sin anotarse).

Cómo se ve fallar (copias en /tmp, nunca en el repo; `python k2a_f1.py /carpeta/de/la/copia`):
  · mutante 1 · `cuoLeft` con `balAdv` («faltan N» no baja el día del adelanto: medido 5 → 5 en los cuatro lugares): fallan b_adelanto_pantallas (ES y EN),
    c_1_dic_pantallas (el 1 dic dice 4 y el día del adelanto decía 5) y e_una_sola_compra.
  · mutante 2 · `cuoEndOf` sin `balAdv` («La próxima termina en» pasa de abril a marzo el día del adelanto): falla b_adelanto_pantallas (ES y EN).
  · C1 · la app de origin/proto/v7114-int (283132b9…2c392289, con 88ab05bf y sin 138b78d0): fallan f_a_medias_calendario y f_a_medias_1_dic (ES y EN):
    con ₡10,000 de diciembre el .ics sale con DTSTART 5 ene 2027 y COUNT 5 (enero a mayo); los otros 15 casos pasan (g_dos_partes también: esa app ya saltaba el mes con cualquier pago). Con 138b78d0: 19 de 19.
v7.114 · spec 6bs (N3 y N5; puesta al día el 12 nov): el ARCHIVO ya no trae un solo aviso por compra: el mes a medias y el último pago más corto van en
avisos aparte, sin RRULE, con su monto (6bs.3). `leer_ics` JUNTA todos los avisos de la compra (el primero, cuántos pagos avisa en total y sus meses), así
que lo que cada caso espera del calendario no cambia: f_a_medias_* sigue pidiendo 5 dic y 5 pagos, de diciembre a abril, en el archivo y en la suscripción
(que sigue con un solo aviso), y además que el archivo traiga diciembre aparte con «₡10,000» y enero a abril con COUNT 4 y «₡20,000».
  · mutante 6bs · «faltan N» sin contar el mes a medias (`a?a+(rest>.005` → `a?(rest>.005`, sobre c527d4ec): fallan los 4 f_a_medias_* (ES y EN).
Medido con la app de 7c49c4c0 (11 nov): pantallas en verde; b_adelanto_calendario en ROJO en ES y EN: con la de diciembre adelantada el .ics de la compra sale
con DTSTART 5 dic 2026 y COUNT 4 (avisa diciembre, ya pagada, y termina en marzo) y el spec pide DTSTART 5 ene 2027 y COUNT 4 (enero a abril). No se arregla aquí.
Reloj fijo. Usa assert (correr_casos). SOLO=caso corre uno.
"""
import asyncio, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p006'))
from _p006 import *  # noqa: F401,F403

HOY, DIA1 = '2026-11-11', '2026-12-01'
ABRIL = {'es': 'La próxima termina en abril de 2027', 'en': 'The next one ends in April 2027'}       # cuo_next + date_my (otro año: lleva el año, v7.59)
FECHA_ABR = {'es': 'abr. 2027', 'en': 'Apr 2027'}
MES_PAT = {'es': r'(?:ene|feb|mar|abr|may|jun|jul|ago|set|sep|oct|nov|dic)[a-z]*\.?(?: de)? \d{4}|\b\d+ (?:mes|meses|año|años)\b|Terminás|termina en',
           'en': r'(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? \d{4}|\b\d+ (?:month|months|year|years)\b|finish|ends in|done in'}


def cuo(id, name, n, cuota, due=5):
    return deuda(id, name, 'cuotas', n * cuota, cuota, due)


def base(lang='es', nov_pagada=True, una=False):
    """Tele con 5 por pagar y la de noviembre anotada (o 6 por pagar y la de noviembre sin anotar), Refri y Visa."""
    ds = [cuo('t', 'Tele', 5 if nov_pagada else 6, 20000)] + ([] if una else [cuo('r', 'Refri', 8, 30000)]) + [deuda('v', 'Visa', 'card', 300000, 25000, 20, apr=36)]
    pagos = ([pago_mes('n1', 't', '2026-11-05', 20000)] if nov_pagada else []) + ([] if una else [pago_mes('n2', 'r', '2026-11-05', 30000)])
    return est(ds, pagos, payday=10, lang=lang)


def lineas(texto, lang):
    """Las líneas de una pestaña que hablan de cuándo se termina algo: un mes con año, «N meses», «Terminás», «termina en»."""
    pat = re.compile(MES_PAT[lang], re.I)
    return [x for x in (re.sub(r'\s+', ' ', l).strip() for l in texto.split('\n')) if pat.search(x)]


def ruido(errs):
    """Errores de consola de la app. Se aparta el del contenedor cuando hay otro Chromium corriendo (una imagen que no alcanza a cargar)."""
    return [x for x in sin_errores(errs) if 'ERR_INSUFFICIENT_RESOURCES' not in x]


from ref_6bs import avisos_ics  # noqa: E402  (spec 6bs.3: todos los avisos de una deuda, también los aparte de un solo mes)


def leer_ics(ics, id='t'):
    """Lo que el calendario avisa de la deuda `id`, JUNTANDO todos sus avisos (spec 6bs.3: en el archivo, el mes a medias y el último pago más corto van en
    avisos aparte): {dtstart: el primero, count: cuántos pagos avisa en total, meses: ['2026-12', …] en orden}. None si no trae aviso. Con un solo aviso
    (la suscripción, o el archivo sin nada a medias) da lo mismo que antes. Un mes avisado dos veces sale dos veces en `meses` (y la cuenta no cuadra)."""
    A = avisos_ics(ics, id)
    if not A:
        return None
    if any(a['rrule'] and a['count'] is None for a in A):          # un RRULE sin COUNT no termina nunca: no se puede juntar
        a = A[0]
        return {'dtstart': a['dtstart'], 'count': None, 'meses': []}
    meses = sorted(m for a in A for m in a['meses'])
    return {'dtstart': min(a['dtstart'] for a in A), 'count': len(meses), 'meses': meses}


async def n_de(pg, clave, texto):
    """El número {n} de un texto armado con la frase `clave` del diccionario («{cuota} al mes · faltan {n}»)."""
    (tpl,) = await textos_app(pg, clave)
    pat = re.escape(tpl).replace(r'\{cuota\}', '.+?').replace(r'\{n\}', r'(\d+)')
    m = re.search(pat, texto or '')
    return int(m.group(1)) if m else None


async def leer(nueva, pg, lang, id='t', nombre='Tele'):
    """Todo lo que la persona ve de la compra `id` hoy, pantalla por pantalla, y lo que sale al calendario."""
    L = {}
    s = await estado_app(pg)
    d = next(x for x in s['debts'] if x['id'] == id)
    L['saldo'] = d['balance']
    L['pagos'] = sorted((p['date'], p.get('mes') or '', p['total']) for p in s['payments'] if p['debt'] == id)
    # --- las cuatro pestañas: líneas de plan, y la fila de la compra en «Tu lista» (Progreso)
    tx = await textos_pestanas(pg)
    L['plan'] = {k: lineas(v, lang) for k, v in tx.items()}
    pl = [x.strip() for x in tx['progress'].split('\n') if x.strip()]
    L['tu_lista'] = pl[pl.index(nombre) + 1:pl.index(nombre) + 3] if nombre in pl else None          # [«en 5 meses», «abr. 2027»]
    # --- Deudas: «La próxima termina en …» y la fila «faltan N» (directa, o dentro de «Tus cuotas»)
    await cerrar_hoja(pg); await ir(pg, 'debts'); await esperar(pg, 400)
    grupo, prox = pg.locator('#view #cuoGroup'), pg.locator('#view #cuoGroup small')
    L['proxima'] = limpio_txt(await prox.first.inner_text()) if await prox.count() else None
    fila = pg.locator(f'#view .row-btn[data-action=dhist][data-id="{id}"]')          # una sola compra: la fila va directa en Deudas
    if not await fila.count():
        await grupo.click(); await esperar(pg, 500)                                    # dos o más: dentro de «Tus cuotas»
        fila = pg.locator(f'#sheet #cuoList [data-id="{id}"]')
    L['directa'] = not await hoja_abierta(pg)
    L['fila_texto'] = limpio_txt(await fila.first.locator('small').inner_text())
    L['faltan_fila'] = await n_de(pg, 'cuo_row', L['fila_texto'])
    # --- la hoja de la deuda: «Cuotas que faltan»
    await fila.first.click(); await esperar(pg, 600)
    (rot,) = await textos_app(pg, 'dv_left')
    v = await pg.evaluate("(r)=>{const x=[...document.querySelectorAll('#sheet #dvRows .runway')].find(e=>e.querySelector('span')&&e.querySelector('span').innerText.trim()===r);return x?x.querySelector('strong').innerText.trim():null}", rot)
    L['faltan_hoja'] = int(v) if v and v.isdigit() else v
    # --- «Cambiar» en esa hoja: el campo «¿Cuántas cuotas faltan?»
    await pg.locator('#sheet .dv [data-action=edit]').first.click(); await esperar(pg, 600)
    v = await pg.evaluate("()=>{const e=document.querySelector('#sheet #dLeft');return e?e.value:null}")
    L['faltan_cambiar'] = int(v) if v and v.isdigit() else v
    await cerrar_hoja(pg); await cerrar_hoja(pg)
    # --- el calendario: el archivo y el de suscripción
    _archivo = await pg.evaluate("()=>remindersICS()")
    L['cal'] = leer_ics(_archivo, id)
    # spec 6bs.3 (N5): el archivo, aviso por aviso: [DTSTART, COUNT o None (aviso aparte, sin RRULE), el monto que dice]
    L['cal_avisos'] = [[a['dtstart'], a['count'] if a['rrule'] else None, (re.search(r'₡[\d,]+', a['desc'] or '') or [None])[0]] for a in avisos_ics(_archivo, id)]
    L['cal_sub'] = leer_ics(await pg.evaluate("()=>remindersICS(true)"), id)
    # --- lo que el motor dice (solo para informar y para la cuenta del calendario; lo que manda es la pantalla)
    L['motor'] = await pg.evaluate("""(id)=>{const d=S.debts.find(x=>x.id===id),mp=monthPayments(),k=cuoEndOf(d,mp);const dia=Math.min(d.due,new Date(today().getFullYear(),today().getMonth()+1,0).getDate());
      return {cuoLeft:cuoLeft(d),termina:Math.floor(k/12)+'-'+String(k%12+1).padStart(2,'0'),este_mes_anotada:monthDone(d,mp),dia_pasado:today().getDate()>dia}}""", id)
    # --- Armá tu plan al editar (en otra página con el mismo estado guardado y el mismo día, para no dejar esta en el armado)
    g, hoy = await estado_guardado(pg), await hoy_de_la_app(pg)
    ctx2, pg2, errs2 = await abrir(nueva, g, hoy)
    try:
        await pg2.evaluate("()=>wizOpen()"); await esperar(pg2, 700)
        if not await pg2.locator('#view [data-action=wiz-edit]').count():
            await pg2.locator('#view [data-action=wiz-next]').first.click(); await esperar(pg2, 700)
        ed = pg2.locator('#view [data-action=wiz-edit]').filter(has_text=nombre)
        if await ed.count():
            await ed.first.click(); await esperar(pg2, 600)
            v = await pg2.evaluate("()=>{const e=document.getElementById('wLeft');return e?e.value:null}")
            L['faltan_arma'] = int(v) if v and v.isdigit() else v
        else:
            L['faltan_arma'] = None
        L['errores_arma'] = ruido(errs2)
    finally:
        await ctx2.close()
    await ir(pg, 'today'); await esperar(pg, 300)
    return L


def limpio_txt(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ')).strip()


def cuatro(L):
    return {'fila_Deudas': L['faltan_fila'], 'hoja_de_la_deuda': L['faltan_hoja'], 'campo_Cambiar': L['faltan_cambiar'], 'campo_Arma_tu_plan': L['faltan_arma']}


def resumen(L):
    return {'faltan': cuatro(L), 'proxima': L['proxima'], 'tu_lista': L['tu_lista'], 'calendario': L['cal'], 'calendario_suscripcion': L['cal_sub'], 'motor': L['motor'],
            'saldo': L['saldo'], 'pagos': L['pagos']}


def cuentas_cal(L, pre, cuota=20000):
    """Tres cuentas del calendario con lo que la app dice en ese mismo estado. Un mes está «ya anotado» cuando lo anotado con ese mes llega a la cuota
    (10 i: media cuota adelantada se sigue avisando)."""
    R, c, mo = {}, L['cal'] or {'meses': [], 'count': None}, L['motor']
    por_mes = {}
    for (_f, mes, _t) in L['pagos']:
        por_mes[mes or _f[:7]] = por_mes.get(mes or _f[:7], 0) + _t
    anotados = {m for m, t in por_mes.items() if t >= cuota}
    R[f'ok_{pre}cal_ultimo_aviso_en_el_mes_en_que_termina'] = bool(c['meses']) and c['meses'][-1] == mo['termina']
    R[f'ok_{pre}cal_no_avisa_un_mes_ya_anotado'] = not (set(c['meses']) & anotados)
    R[f'ok_{pre}cal_tantos_avisos_como_faltan'] = c['count'] == L['faltan_fila'] - (1 if mo['dia_pasado'] and not mo['este_mes_anotada'] else 0)
    R[f'ok_{pre}cal_suscripcion_igual_al_archivo'] = L['cal'] == L['cal_sub']
    return R


async def adelantar(pg, id='t', mes='2026-12', montos=None):
    """«Sí» en «¿Ya pagaste?», elegir la fila de diciembre de la compra, «Ya pagué» con la hoja sin tocar. Devuelve qué pasó.
    `montos`: en vez de la hoja sin tocar, se escribe cada monto en «Ya pagué» (uno por pago, todos sin salir de la hoja de «Sí»: después de tocar «Sí» la
    tarjeta ya no vuelve a salir ese día)."""
    if montos:
        return await adelantar_montos(pg, id, mes, montos)
    (si,) = await textos_app(pg, 'yp_yes')
    await ir(pg, 'today'); await esperar(pg, 300)
    if not await tarjeta_espera(pg, 1500) or not await clic_tarjeta(pg, si):
        return {'tarjeta': False}
    await esperar(pg, 400)
    pick = pg.locator(f'#sheet .mp-pick[data-k="{mes}:{id}"]')
    if not await pick.count():
        return {'tarjeta': True, 'fila': False}
    if await pick.first.is_disabled():
        return {'tarjeta': True, 'fila': True, 'bloqueada': True}
    await pick.first.click(); await esperar(pg, 400)
    btn = pg.locator('#sheet #mpPay')
    sel = (await btn.first.get_attribute('data-id'), await btn.first.get_attribute('data-mes'))
    await btn.first.click(); await esperar(pg, 500)
    await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 800)
    todo = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
    if await todo.count():
        await todo.first.click(); await esperar(pg, 800)
    await cerrar(pg); await cerrar(pg)
    return {'tarjeta': True, 'fila': True, 'bloqueada': False, 'elegida': list(sel)}


async def adelantar_montos(pg, id, mes, montos):
    (si,) = await textos_app(pg, 'yp_yes')
    await ir(pg, 'today'); await esperar(pg, 300)
    if not await tarjeta_espera(pg, 1500) or not await clic_tarjeta(pg, si):
        return {'tarjeta': False}
    await esperar(pg, 400)
    O = {'tarjeta': True, 'pagos': []}
    for monto in montos:
        pick = pg.locator(f'#sheet .mp-pick[data-k="{mes}:{id}"]')
        if not await pick.count() or await pick.first.is_disabled():
            O['pagos'].append({'fila': False}); break
        fila = await pg.evaluate("([i,m])=>{const r=document.querySelector(`#sheet .mp-row[data-id=\"${i}\"][data-mes=\"${m}\"] .amt`);return r?r.innerText.trim():null}", [id, mes])
        await pick.first.click(); await esperar(pg, 400)
        btn = pg.locator('#sheet #mpPay')
        sel = [await btn.first.get_attribute('data-id'), await btn.first.get_attribute('data-mes')]
        await btn.first.click(); await esperar(pg, 500)
        pre = await pg.evaluate("()=>{const e=document.querySelector('#sheet #pTotal');return e?e.value:null}")
        await pg.fill('#sheet #pTotal', str(monto)); await esperar(pg, 300)
        await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 800)
        todo = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
        pregunto = await todo.count() > 0
        if pregunto:
            await todo.first.click(); await esperar(pg, 800)
        O['pagos'].append({'fila_decia': fila, 'elegida': sel, 'ya_pague_traia': pre, 'escrito': monto, 'pregunto_pagaste_todo': pregunto})
    await cerrar(pg); await cerrar(pg)
    return O


async def fila_del_mes(pg, id='t'):
    """Lo que dice la fila de la compra en «Pagos de este mes» hoy: (monto, anotada)."""
    for r in await filas_mes_de_hoy(pg):
        if r['id'] == id:
            return [r['amt'], r['done']]
    return None


# ---------------------------------------------------------------- el recorrido (una vez por idioma) y los casos
MEMO = {}


async def recorrido(nueva, lang):
    """11 nov sin adelanto → adelanto de diciembre → 1 dic; y el otro camino (sin adelanto, el 1 dic se anota diciembre con «Ya pagué»)."""
    if lang in MEMO:
        return MEMO[lang]
    X = {}
    ctx, pg, errs = await abrir(nueva, base(lang), HOY)
    try:
        X['a'] = await leer(nueva, pg, lang)
        X['adelanto'] = await adelantar(pg)
        X['b'] = await leer(nueva, pg, lang)
        await mover(pg, DIA1)
        X['c'] = await leer(nueva, pg, lang)
        X['errs'] = ruido(errs)
    finally:
        await ctx.close()
    ctx, pg, errs = await abrir(nueva, base(lang), DIA1)          # el otro camino de la regla 8
    try:
        await pg.evaluate("()=>shMonth()"); await esperar(pg, 500)
        pick = pg.locator('#sheet .mp-pick[data-k="2026-12:t"]')
        if await pick.count():
            await pick.first.click(); await esperar(pg, 300)
        btn = pg.locator('#sheet #mpPay')
        X['c2_elegida'] = [await btn.first.get_attribute('data-id'), await btn.first.get_attribute('data-mes')]
        await btn.first.click(); await esperar(pg, 500)
        await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 800)
        todo = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
        if await todo.count():
            await todo.first.click(); await esperar(pg, 800)
        await cerrar(pg); await cerrar(pg)
        X['c2'] = await leer(nueva, pg, lang)
        X['errs'] += ruido(errs)
    finally:
        await ctx.close()
    MEMO[lang] = X
    return X


def a_sin_adelanto(lang):
    async def f(nueva):
        X = await recorrido(nueva, lang); a = X['a']
        R = {'info_medido': resumen(a), 'info_plan': a['plan']}
        R['ok_faltan_5_en_los_cuatro_lugares'] = list(cuatro(a).values()) == [5, 5, 5, 5]
        R['ok_proxima_termina_en_abril'] = a['proxima'] == ABRIL[lang]
        R['ok_tu_lista_dice_abril'] = bool(a['tu_lista']) and a['tu_lista'][1] == FECHA_ABR[lang]
        R['ok_hay_lineas_de_plan'] = sum(1 for v in a['plan'].values() if v) >= 2
        R['ok_cal_empieza_el_5_dic_con_5_avisos'] = a['cal'] == {'dtstart': '20261205', 'count': 5, 'meses': ['2026-12', '2027-01', '2027-02', '2027-03', '2027-04']}
        R.update(cuentas_cal(a, ''))
        R['errores'] = X['errs'] + a['errores_arma']
        return R
    return f


def b_pantallas(lang):
    async def f(nueva):
        X = await recorrido(nueva, lang); a, b = X['a'], X['b']
        R = {'info_adelanto': X['adelanto'], 'info_antes': {'faltan': cuatro(a), 'proxima': a['proxima'], 'tu_lista': a['tu_lista']},
             'info_despues': {'faltan': cuatro(b), 'proxima': b['proxima'], 'tu_lista': b['tu_lista'], 'saldo': b['saldo'], 'pagos': b['pagos']}}
        R['ok_fue_un_adelanto_de_diciembre'] = X['adelanto'].get('elegida') == ['t', '2026-12'] and (HOY, '2026-12', 20000) in [tuple(p) for p in b['pagos']] and b['saldo'] == 80000
        R['ok_faltan_baja_a_4_en_los_cuatro_lugares'] = list(cuatro(b).values()) == [4, 4, 4, 4]
        R['ok_proxima_termina_sigue_en_abril'] = b['proxima'] == ABRIL[lang] == a['proxima']
        R['ok_tu_lista_no_se_mueve'] = bool(a['tu_lista']) and a['tu_lista'] == b['tu_lista'] and b['tu_lista'][1] == FECHA_ABR[lang]
        R['ok_hay_lineas_de_plan'] = sum(1 for v in a['plan'].values() if v) >= 2
        R['ok_lineas_de_plan_iguales_en_las_cuatro_pestanas'] = a['plan'] == b['plan']
        if a['plan'] != b['plan']:
            R['dif_plan'] = {k: {'antes': a['plan'][k], 'despues': b['plan'][k]} for k in a['plan'] if a['plan'][k] != b['plan'][k]}
        R['errores'] = X['errs'] + b['errores_arma']
        return R
    return f


def b_calendario(lang):
    async def f(nueva):
        X = await recorrido(nueva, lang); b = X['b']
        R = {'info_estado': {'hoy': HOY, 'saldo': b['saldo'], 'pagos': b['pagos'], 'faltan': cuatro(b), 'proxima': b['proxima'], 'motor': b['motor']},
             'info_calendario_de_la_app': b['cal'], 'info_calendario_que_pide_el_spec': {'dtstart': '20270105', 'count': 4, 'meses': ['2027-01', '2027-02', '2027-03', '2027-04']}}
        R['ok_fue_un_adelanto_de_diciembre'] = (HOY, '2026-12', 20000) in [tuple(p) for p in b['pagos']]
        R['ok_cal_no_avisa_diciembre_ya_adelantada'] = bool(b['cal']) and '2026-12' not in b['cal']['meses']
        R['ok_cal_sigue_avisando_hasta_abril'] = bool(b['cal']) and b['cal']['meses'][-1:] == ['2027-04']
        R['ok_cal_empieza_el_5_ene_con_4_avisos'] = bool(b['cal']) and (b['cal']['dtstart'], b['cal']['count']) == ('20270105', 4)
        R.update(cuentas_cal(b, ''))
        return R
    return f


def c_pantallas(lang):
    async def f(nueva):
        X = await recorrido(nueva, lang); b, c, c2 = X['b'], X['c'], X['c2']
        R = {'info_1_dic_con_adelanto': {'faltan': cuatro(c), 'proxima': c['proxima'], 'tu_lista': c['tu_lista']},
             'info_1_dic_anotando_ese_dia': {'faltan': cuatro(c2), 'proxima': c2['proxima'], 'tu_lista': c2['tu_lista'], 'elegida': X['c2_elegida'], 'pagos': c2['pagos']}}
        R['ok_faltan_4_el_1_dic_igual_que_el_dia_del_adelanto'] = list(cuatro(c).values()) == [4, 4, 4, 4] == list(cuatro(b).values())
        R['ok_proxima_termina_sigue_en_abril'] = c['proxima'] == ABRIL[lang]
        R['ok_tu_lista_sigue_en_abril'] = bool(c['tu_lista']) and c['tu_lista'][1] == FECHA_ABR[lang]
        R['ok_el_otro_camino_anoto_diciembre_el_1'] = X['c2_elegida'][0] == 't' and (DIA1, '', 20000) in [tuple(p) for p in c2['pagos']]
        R['ok_regla_8_mismos_faltan'] = cuatro(c) == cuatro(c2)
        R['ok_regla_8_misma_proxima_y_tu_lista'] = (c['proxima'], c['tu_lista']) == (c2['proxima'], c2['tu_lista'])
        R['ok_regla_8_mismas_lineas_de_plan'] = c['plan'] == c2['plan']
        if c['plan'] != c2['plan']:
            R['dif_plan'] = {k: {'adelanto': c['plan'][k], 'el_1': c2['plan'][k]} for k in c['plan'] if c['plan'][k] != c2['plan'][k]}
        R['errores'] = c['errores_arma'] + c2['errores_arma']
        return R
    return f


def c_calendario(lang):
    async def f(nueva):
        X = await recorrido(nueva, lang); c, c2 = X['c'], X['c2']
        R = {'info_calendario_con_adelanto': c['cal'], 'info_calendario_anotando_el_1': c2['cal'], 'info_motor': c['motor']}
        R['ok_cal_empieza_el_5_ene_con_4_avisos'] = c['cal'] == {'dtstart': '20270105', 'count': 4, 'meses': ['2027-01', '2027-02', '2027-03', '2027-04']}
        R['ok_regla_8_mismo_calendario'] = c['cal'] == c2['cal']
        R.update(cuentas_cal(c, ''))
        return R
    return f


def d_nov_sin_pagar(lang):
    async def f(nueva):
        ctx, pg, errs = await abrir(nueva, base(lang, nov_pagada=False), HOY)
        try:
            a = await leer(nueva, pg, lang)
            ad = await adelantar(pg)
            s = await estado_app(pg)
        finally:
            await ctx.close()
        R = {'info_medido': resumen(a), 'info_intento_de_adelanto': ad}
        R['ok_faltan_6_en_los_cuatro_lugares'] = list(cuatro(a).values()) == [6, 6, 6, 6]
        R['ok_proxima_termina_en_abril'] = a['proxima'] == ABRIL[lang]
        R['ok_tu_lista_dice_abril'] = bool(a['tu_lista']) and a['tu_lista'][1] == FECHA_ABR[lang]
        R['ok_cal_empieza_el_5_dic_con_5_avisos'] = a['cal'] == {'dtstart': '20261205', 'count': 5, 'meses': ['2026-12', '2027-01', '2027-02', '2027-03', '2027-04']}
        R.update(cuentas_cal(a, ''))
        # con una fila de este mes atrasada la tarjeta no sale (6bo.2 regla 4), y si saliera la fila de diciembre no se deja elegir (6bo.6): no hay por dónde adelantar
        R['ok_no_hubo_por_donde_adelantar_diciembre'] = (ad.get('tarjeta') is False or ad.get('fila') is False or ad.get('bloqueada') is True) and not any(p.get('mes') for p in s['payments'])
        R['errores'] = ruido(errs) + a['errores_arma']
        return R
    return f


async def e_una_sola_compra(nueva):
    ctx, pg, errs = await abrir(nueva, base('es', una=True), HOY)
    try:
        a = await leer(nueva, pg, 'es')
        ad = await adelantar(pg)
        b = await leer(nueva, pg, 'es')
    finally:
        await ctx.close()
    R = {'info_antes': resumen(a), 'info_adelanto': ad, 'info_despues': resumen(b)}
    R['ok_la_fila_sale_directa_en_Deudas'] = a['directa'] and a['proxima'] is None and a['faltan_fila'] == 5
    R['ok_faltan_5_antes'] = list(cuatro(a).values()) == [5, 5, 5, 5]
    R['ok_fue_un_adelanto_de_diciembre'] = ad.get('elegida') == ['t', '2026-12'] and b['saldo'] == 80000
    R['ok_faltan_baja_a_4_en_los_cuatro_lugares'] = list(cuatro(b).values()) == [4, 4, 4, 4]
    R['ok_tu_lista_no_se_mueve'] = bool(a['tu_lista']) and a['tu_lista'] == b['tu_lista'] and b['tu_lista'][1] == FECHA_ABR['es']
    R['ok_lineas_de_plan_iguales_en_las_cuatro_pestanas'] = a['plan'] == b['plan']
    if a['plan'] != b['plan']:
        R['dif_plan'] = {k: {'antes': a['plan'][k], 'despues': b['plan'][k]} for k in a['plan'] if a['plan'][k] != b['plan'][k]}
    R['info_calendario_despues'] = b['cal']          # el calendario con adelanto se juzga en b_adelanto_calendario
    R['errores'] = ruido(errs) + a['errores_arma'] + b['errores_arma']
    return R


# ---------------------------------------------------------------- Revisión final C1: la cuota adelantada a medias, y entera en dos partes
DIC_A_ABR = {'dtstart': '20261205', 'count': 5, 'meses': ['2026-12', '2027-01', '2027-02', '2027-03', '2027-04']}          # 10 i: a medias, se sigue avisando ese mes
ENE_A_ABR = {'dtstart': '20270105', 'count': 4, 'meses': ['2027-01', '2027-02', '2027-03', '2027-04']}                     # 10 i: adelantada entera
# spec 6bs.3 punto 1 (N5): en el ARCHIVO, diciembre a medias va en un aviso aparte (sin RRULE) con lo que falta de ese mes, y enero a abril en el de siempre
MEDIAS_ARCHIVO = [['20261205', None, '₡10,000'], ['20270105', 4, '₡20,000']]
MEMO2 = {}


async def recorrido_montos(nueva, lang, montos):
    """11 nov sin adelanto → adelanto de diciembre con esos montos escritos → 1 dic."""
    k = (lang, tuple(montos))
    if k in MEMO2:
        return MEMO2[k]
    X = {}
    ctx, pg, errs = await abrir(nueva, base(lang), HOY)
    try:
        X['a'] = await leer(nueva, pg, lang)
        X['adelanto'] = await adelantar(pg, montos=montos)
        X['b'] = await leer(nueva, pg, lang)
        await mover(pg, DIA1)
        X['c'] = await leer(nueva, pg, lang)
        X['fila_1_dic'] = await fila_del_mes(pg)
        X['errs'] = ruido(errs)
    finally:
        await ctx.close()
    MEMO2[k] = X
    return X


def f_a_medias_calendario(lang):
    async def f(nueva):
        X = await recorrido_montos(nueva, lang, [10000]); a, b = X['a'], X['b']
        R = {'info_adelanto': X['adelanto'], 'info_estado': {'hoy': HOY, 'saldo': b['saldo'], 'pagos': b['pagos'], 'faltan': cuatro(b), 'proxima': b['proxima'], 'motor': b['motor']},
             'info_calendario_de_la_app': b['cal'], 'info_calendario_suscripcion': b['cal_sub'], 'info_calendario_que_pide_el_spec': DIC_A_ABR}
        ps = X['adelanto'].get('pagos') or [{}]
        R['ok_fue_media_cuota_de_diciembre'] = ps[0].get('elegida') == ['t', '2026-12'] and [tuple(p) for p in b['pagos']] == [('2026-11-05', '', 20000), (HOY, '2026-12', 10000)] and b['saldo'] == 90000
        R['ok_no_pregunto_pagaste_todo'] = ps[0].get('pregunto_pagaste_todo') is False
        R['ok_cal_sigue_avisando_diciembre'] = bool(b['cal']) and b['cal']['meses'][:1] == ['2026-12']
        R['ok_cal_ultimo_aviso_en_abril_no_en_mayo'] = bool(b['cal']) and b['cal']['meses'][-1:] == ['2027-04']
        R['ok_cal_archivo_5_dic_con_5_avisos'] = b['cal'] == DIC_A_ABR
        R['info_archivo_aviso_por_aviso'] = b['cal_avisos']
        R['ok_cal_archivo_diciembre_aparte_con_lo_que_falta'] = b['cal_avisos'] == MEDIAS_ARCHIVO          # spec 6bs.3 punto 1 (N5)
        R['ok_cal_suscripcion_5_dic_con_5_avisos'] = b['cal_sub'] == DIC_A_ABR
        R['ok_faltan_5_en_los_cuatro_lugares'] = list(cuatro(b).values()) == [5, 5, 5, 5]          # queda media cuota de diciembre: 5 pagos por hacer
        R['ok_proxima_termina_sigue_en_abril'] = b['proxima'] == ABRIL[lang] == a['proxima']
        R['ok_tu_lista_no_se_mueve'] = bool(a['tu_lista']) and a['tu_lista'] == b['tu_lista'] and b['tu_lista'][1] == FECHA_ABR[lang]
        R['ok_lineas_de_plan_iguales_en_las_cuatro_pestanas'] = a['plan'] == b['plan'] and sum(1 for v in a['plan'].values() if v) >= 2
        if a['plan'] != b['plan']:
            R['dif_plan'] = {k: {'antes': a['plan'][k], 'despues': b['plan'][k]} for k in a['plan'] if a['plan'][k] != b['plan'][k]}
        R.update(cuentas_cal(b, ''))
        R['errores'] = X['errs'] + b['errores_arma']
        return R
    return f


def f_a_medias_1_dic(lang):
    async def f(nueva):
        X = await recorrido_montos(nueva, lang, [10000]); c = X['c']
        R = {'info_estado': {'hoy': DIA1, 'saldo': c['saldo'], 'pagos': c['pagos'], 'faltan': cuatro(c), 'proxima': c['proxima'], 'motor': c['motor'], 'fila_de_Tele_en_Pagos_de_este_mes': X['fila_1_dic']},
             'info_calendario_de_la_app': c['cal'], 'info_calendario_suscripcion': c['cal_sub'], 'info_calendario_que_pide_el_spec': DIC_A_ABR}
        R['ok_sigue_siendo_media_cuota'] = (HOY, '2026-12', 10000) in [tuple(p) for p in c['pagos']] and c['saldo'] == 90000
        R['ok_la_fila_de_diciembre_dice_lo_que_falta_10000'] = bool(X['fila_1_dic']) and monto(X['fila_1_dic'][0]) == 10000 and X['fila_1_dic'][1] is False          # regla 8 c
        R['ok_cal_archivo_5_dic_con_5_avisos'] = c['cal'] == DIC_A_ABR
        R['info_archivo_aviso_por_aviso'] = c['cal_avisos']
        R['ok_cal_archivo_diciembre_aparte_con_lo_que_falta'] = c['cal_avisos'] == MEDIAS_ARCHIVO          # spec 6bs.3 punto 1 (N5)
        R['ok_cal_suscripcion_5_dic_con_5_avisos'] = c['cal_sub'] == DIC_A_ABR
        R['ok_faltan_5_en_los_cuatro_lugares'] = list(cuatro(c).values()) == [5, 5, 5, 5]
        R['ok_proxima_termina_en_abril'] = c['proxima'] == ABRIL[lang]
        R['ok_tu_lista_dice_abril'] = bool(c['tu_lista']) and c['tu_lista'][1] == FECHA_ABR[lang]
        R.update(cuentas_cal(c, ''))
        R['errores'] = c['errores_arma']
        return R
    return f


def g_dos_partes(lang):
    async def f(nueva):
        X = await recorrido_montos(nueva, lang, [10000, 10000]); a, b, c = X['a'], X['b'], X['c']
        R = {'info_adelanto': X['adelanto'], 'info_dia_del_adelanto': resumen(b), 'info_1_dic': resumen(c), 'info_fila_1_dic': X['fila_1_dic'],
             'info_calendario_que_pide_el_spec': ENE_A_ABR}
        ps = X['adelanto'].get('pagos') or []
        R['ok_fueron_dos_medias_cuotas_de_diciembre'] = [p.get('elegida') for p in ps] == [['t', '2026-12']] * 2 and \
            [tuple(p) for p in b['pagos']] == [('2026-11-05', '', 20000), (HOY, '2026-12', 10000), (HOY, '2026-12', 10000)] and b['saldo'] == 80000
        R['ok_la_fila_pedia_10000_la_segunda_vez'] = len(ps) == 2 and monto(ps[1].get('fila_decia')) == 10000
        for pre, L in (('', b), ('1_dic_', c)):
            R[f'ok_{pre}cal_archivo_5_ene_con_4_avisos'] = L['cal'] == ENE_A_ABR
            R[f'ok_{pre}cal_suscripcion_5_ene_con_4_avisos'] = L['cal_sub'] == ENE_A_ABR
            R[f'ok_{pre}faltan_4_en_los_cuatro_lugares'] = list(cuatro(L).values()) == [4, 4, 4, 4]
            R[f'ok_{pre}proxima_termina_en_abril'] = L['proxima'] == ABRIL[lang]
            R[f'ok_{pre}tu_lista_dice_abril'] = bool(L['tu_lista']) and L['tu_lista'][1] == FECHA_ABR[lang]
            R.update(cuentas_cal(L, pre))
        R['ok_lineas_de_plan_iguales_el_dia_del_adelanto'] = a['plan'] == b['plan']
        R['ok_1_dic_la_fila_de_diciembre_sale_pagada'] = X['fila_1_dic'] is None or X['fila_1_dic'][1] is True
        R['errores'] = X['errs'] + b['errores_arma'] + c['errores_arma']
        return R
    return f


CASOS = []
for _l in ('es', 'en'):
    CASOS += [(f'a_sin_adelanto_{_l}', a_sin_adelanto(_l)), (f'b_adelanto_pantallas_{_l}', b_pantallas(_l)), (f'b_adelanto_calendario_{_l}', b_calendario(_l)),
              (f'c_1_dic_pantallas_{_l}', c_pantallas(_l)), (f'c_1_dic_calendario_{_l}', c_calendario(_l)), (f'd_nov_sin_pagar_{_l}', d_nov_sin_pagar(_l))]
CASOS.append(('e_una_sola_compra', e_una_sola_compra))
for _l in ('es', 'en'):
    CASOS += [(f'f_a_medias_calendario_{_l}', f_a_medias_calendario(_l)), (f'f_a_medias_1_dic_{_l}', f_a_medias_1_dic(_l)), (f'g_dos_partes_{_l}', g_dos_partes(_l))]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'k2a_f1'))
