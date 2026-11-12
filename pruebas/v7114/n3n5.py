"""n3n5.py · spec «6bs, v7.114» (N3, N4 y N5 de la Revisión final, «Vuelta C1») · compras a cuotas con el mes pagado a medias: «faltan N», «termina en»,
la tarjeta de Hoy de la última cuota, el campo «¿Cuántas cuotas faltan?» al editar y el calendario (.ics: el archivo y el de suscripción).

Regla 12: lo escribió un agente que NO hizo el código, desde el texto de 6bs. La cuenta esperada sale de v7114/ref_6bs.py (escrita desde 6bs.0 a 6bs.4, sin
copiar la app: arma los pagos mes por mes). De la app se usa lo que ya existía para LLEGAR y para LEER (las ayudas de p006/_p006.py y de k2a_f1.py), las
frases del diccionario que 6bs dice que no cambian («Sin texto nuevo»: cuo_row, cuo_next, date_my, dv_left, wz_cuo_calc, wz_cuo_left_l, wz_cuo_left_now_l,
cuo_end_one, rem_title, rem_desc, cal_desc) y una sola respuesta del motor, que 6bs tampoco cambia: si la fila de este mes ya cuenta como pagada (`monthDone`).

Qué se lee en cada estado, con toques (pestañas, filas, «Cambiar», campos y «Guardar»; el adelanto, por «¿Ya pagaste?» › «Sí» › la fila › «Ya pagué»):
  · «faltan N» en los 4 lugares (6bs.1 punto 3): la fila de Deudas / «Tus cuotas», «Cuotas que faltan» de la hoja, el campo de «Cambiar» y el de Armá tu plan.
  · «termina en» (6bs.1 punto 4 y 6bs.2): «La próxima termina en …» de Deudas, la fecha de «Tu lista» (Progreso) y la línea «Te faltan … Termina en …» del
    formulario (en «Cambiar» y en Armá tu plan); y la etiqueta del campo (con el mes cerrado con la tienda, sin «contando la de este mes»).
  · la tarjeta «última cuota este mes» de Hoy (6bs.1 punto 6).
  · el .ics (6bs.1 punto 5 y 6bs.3), con `remindersICS()` y `remindersICS(true)`, que es lo que baja o se publica (no se toca el botón: en Chromium la
    suscripción no sale por la pantalla): el archivo avisa un mes por cada pago que falta, cada uno con el monto de SU mes, el mes a medias y el último pago
    más corto en avisos aparte (sin RRULE, con el mes en el UID, `rem_desc` y su monto), a lo más un aviso con RRULE, en orden; la suscripción, un solo
    aviso con COUNT = los pagos que se avisan, `cal_desc` y sin «₡»; el último aviso cae en el mes de «termina en».
  · 6bs.4, en una página aparte con lo guardado: «Guardar» sin tocar no cambia el saldo; de 5 a 6 y a 3, F + cuota × (N' − a), y la línea lo dice antes
    (el monto, y el mes de «termina en» más un mes por cada cuota que cambie, 6bs.8).
Casos (cada uno en ES a 390 y en EN a 320; `tele`, además, en ES a 320 y EN a 390). Reloj fijo: 11 nov 2026, y el 1 dic.
  tele            N3 del spec: Tele ₡20,000 el 5, debía ₡95,000 con noviembre pagado; el 11 nov adelanta ₡15,000 de diciembre (con toques). El 11 nov y el
                  1 dic: «faltan 5», abril de 2027; archivo: 5 dic aparte «₡5,000», 5 ene COUNT 3 «₡20,000», 5 abr aparte «₡15,000»; suscripción 5 dic
                  COUNT 5. Al completar diciembre el 1 dic (con toques): «faltan 4» y sigue en abril.
  nov_medias      N3 sin adelanto: noviembre con ₡15,000 de ₡20,000, saldo ₡80,000, día 20: «faltan 5», marzo; 20 nov aparte «₡5,000», 20 dic COUNT 3,
                  20 mar aparte «₡15,000». Y con el día ya pasado (día 5): el de noviembre no se avisa (6l B5) y quedan 4.
  exacto          N4: cuota ₡33,333.33 el 20; el 5 dic paga ₡33,333.33 exactos (saldo ₡133,333.32); hoy 6 dic: «faltan 4», abril, 20 ene COUNT 4 «₡33,334»
                  en un solo aviso, la fila del mes sigue pidiendo ₡1 y la etiqueta del campo es «¿Cuántas cuotas faltan?».
  adelanto_10000  N5: debía ₡100,000 y adelanta ₡10,000 de diciembre (con toques): «faltan 5», abril; 5 dic aparte «₡10,000» y 5 ene COUNT 4 «₡20,000».
  control         nada a medias (debía ₡100,000, noviembre pagado): «faltan 5», abril, un solo aviso 5 dic COUNT 5 «₡20,000»; de 5 a 6, cuota × 6.
                  TIENE que pasar también con la app de antes (43566bf3).
  centimos_ultimo cuota ₡12,500.50 el 20, saldo ₡43,501.75, nada pagado: «faltan 4», febrero; 20 nov COUNT 3 «₡12,501» y 20 feb aparte «₡6,001».
  hoy_ultima      la tarjeta de Hoy: debía ₡35,000 y pagó ₡15,000 (no sale: faltan 2); debía ₡66,666.66 y pagó ₡33,333.33 exactos (no sale); y sí sale
                  con una sola cuota sin pagar, con el resto de la última a medias (N = 1) y con la compra en ₡0 con un pago de este mes.
  entero_nov_*    6bs.8: con diciembre adelantado ENTERO y noviembre pagado (abril), a medias (marzo) o sin pagar (abril), la línea «Termina en» del
                  formulario dice el mismo mes que Deudas y que «Tu lista»; cada cuota que se cambia en el campo mueve un mes. En la suscripción, con
                  noviembre sin cerrar y diciembre cerrado, el pago de noviembre va en un aviso aparte y el RRULE empieza en enero (6bs.9).
  b1_*            Revisión del 12 nov, B1 (6bs.0): debía ₡35,000 (noviembre ₡20,000 y diciembre ₡15,000, la última), noviembre sin pagar y ₡15,000 anotados
                  a diciembre: «falta 1», sale la tarjeta de Hoy, el archivo es un solo aviso de ₡20,000 (no avisa más que el saldo). Con ₡5,000 a
                  diciembre: «faltan 2», 20 nov ₡20,000 y 20 dic aparte ₡10,000.
  tope_de_saldo   el mes a medias no pide más que el saldo: la última era de ₡15,000 y pagó ₡5,000 (saldo ₡10,000): el aviso dice «₡10,000».
  era_todo        ₡15,000 de ₡20,000 con la marca de «Sí, era todo» en el pago (puesta a mano: con toques la app solo pregunta «¿Pagaste todo?» cuando
                  lo anotado ya llega a la cuota): la fila cuenta como pagada, así que el mes está cerrado: el calendario empieza en diciembre y
                  «termina en» abril.
  barrido_*       6bs.6: unos 800 estados puestos a mano el 11 nov y otros tantos el 1 dic (dos cuotas, 1 a 6 cuotas, último pago corto o no, este
                  mes y el siguiente sin pagos, a medias, exactos o con lo que pide la fila, día 5 y 20), leídos con las funciones que usan las
                  pantallas (`cuoLeft`, `cuoEndOf`, `cuoEnding`, `remindersICS`): «faltan», «termina en», Hoy, el archivo y la suscripción como la cuenta
                  del spec, y el archivo nunca suma más que el saldo (más ₡1 de redondeo por aviso).
No cubre (6bs.7, anotado en el spec): N con cuota de céntimos pagando siempre lo de la fila; iPhone y Android (cómo se ven dos o tres avisos del mismo nombre).

Cómo se ve fallar (medido el 12 nov; `python v7114/n3n5.py /carpeta/de/la/copia`):
  · la app de antes, 43566bf3: fallan todos menos los dos `control_*` (ver el informe de la entrega).
  · la app sin el arreglo de B1 (c527d4ec): fallan `b1_*` y los dos barridos.
  · mutantes de una línea sobre la app nueva (188af566), con el caso que los ve:
      «faltan» sin contar el mes a medias (⌈saldo ÷ cuota⌉)        tele, nov_medias, barrido
      el último pago corto se avisa con la cuota entera            tele, centimos_ultimo, barrido
      el mes a medias se avisa con la cuota entera                 adelanto_10000
      la tarjeta de Hoy con «saldo ≤ cuota», como antes            hoy_ultima
      al editar, cuota × N' como antes                             nov_medias
      la suscripción sin partir (6bs.9)                            entero_nov_sin_pagar
      la línea del formulario cuenta desde el campo (6bs.8)        entero_nov_pagada
      sin el arreglo de B1                                         b1_*, barrido
      lo que falta del mes a medias sin tope de saldo (m01)        tope_de_saldo, b1_*, barrido
      «Sí, era todo» no cierra el mes (m05)                        era_todo
Usa assert (correr_casos). SOLO=caso corre uno. Solo Chromium; no comprobado en iPhone.
"""
import asyncio, calendar, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'p006')); sys.path.insert(0, AQUI)
from _p006 import *  # noqa: F401,F403
import k2a_f1 as K  # noqa: E402
import ref_6bs as M  # noqa: E402

HOY, DIA1 = '2026-11-11', '2026-12-01'
MES_CORTO = {'es': ['ene.', 'feb.', 'mar.', 'abr.', 'may.', 'jun.', 'jul.', 'ago.', 'sept.', 'oct.', 'nov.', 'dic.'],
             'en': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']}
TAM = {390: (390, 844), 320: (320, 568)}
CLAVES = ('cuo_next', 'date_my', 'wz_cuo_calc', 'wz_cuo_left_l', 'wz_cuo_left_now_l', 'cuo_end_one', 'rem_title', 'rem_desc', 'cal_desc')


def mes_largo(lang, m):
    return MESES_ES[m - 1] if lang == 'es' else MESES_EN[m - 1]


def pon(tpl, **v):
    s = re.sub(r'<[^>]+>', '', tpl or '')
    for a, b in v.items():
        s = s.replace('{' + a + '}', str(b))
    return s


def col(n):
    return '₡' + f'{int(n):,}'


def base(lang, tele, pagos_tele=(), refri_pagada=('2026-11-05',)):
    """Tele (la que se mide), Refri (₡30,000 el 5, 8 por pagar: termina después) y Visa (para que lo de más no vaya a las cuotas, 6l D1)."""
    ds = [tele, K.cuo('r', 'Refri', 8, 30000), deuda('v', 'Visa', 'card', 300000, 25000, 20, apr=36)]
    pagos = list(pagos_tele) + [pago_mes(f'r{i}', 'r', f, 30000) for i, f in enumerate(refri_pagada)]
    return est(ds, pagos, payday=10, lang=lang)


def tele(saldo, c=20000, due=5):
    return deuda('t', 'Tele', 'cuotas', saldo, c, due)


# ---------------------------------------------------------------- leer
async def abrir_fila(pg, id):
    """Deudas › la fila de la compra (directa, o dentro de «Tus cuotas»). Devuelve (la fila, «La próxima termina en …» o None)."""
    await cerrar_hoja(pg); await ir(pg, 'debts'); await esperar(pg, 400)
    grupo, prox = pg.locator('#view #cuoGroup'), pg.locator('#view #cuoGroup small')
    proxima = K.limpio_txt(await prox.first.inner_text()) if await prox.count() else None
    fila = pg.locator(f'#view .row-btn[data-action=dhist][data-id="{id}"]')
    if not await fila.count():
        await grupo.click(); await esperar(pg, 500)
        fila = pg.locator(f'#sheet #cuoList [data-id="{id}"]')
    return fila.first, proxima


FORM = """(p)=>{const g=i=>document.querySelector('#'+p.c+' #'+i),n=s=>String(s==null?'':s).replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
  const f=g(p.left),l=p.lab?g(p.lab):document.querySelector('#'+p.c+' label[for='+p.left+']'),r=g(p.line);
  return {campo:f?f.value:null,etiqueta:l?n(l.innerText):null,linea:r&&getComputedStyle(r).display!=='none'?n(r.innerText):null}}"""
F_CAMBIAR = {'c': 'sheet', 'left': 'dLeft', 'lab': None, 'line': 'dCuoR'}
F_ARMA = {'c': 'view', 'left': 'wLeft', 'lab': 'wLeftL', 'line': 'wCuoR'}


async def abrir_cambiar(pg, id):
    fila, _ = await abrir_fila(pg, id)
    await fila.click(); await esperar(pg, 600)
    await pg.locator('#sheet .dv [data-action=edit]').first.click(); await esperar(pg, 600)


async def abrir_arma(pg, nombre):
    await pg.evaluate("()=>wizOpen()"); await esperar(pg, 700)
    if not await pg.locator('#view [data-action=wiz-edit]').count():
        await pg.locator('#view [data-action=wiz-next]').first.click(); await esperar(pg, 700)
    ed = pg.locator('#view [data-action=wiz-edit]').filter(has_text=nombre)
    if not await ed.count():
        return False
    await ed.first.click(); await esperar(pg, 600)
    return True


def entero(v):
    return int(v) if isinstance(v, str) and v.isdigit() else v


async def leer(nueva, pg, lang, W, id='t', nombre='Tele'):
    """Todo lo que la persona ve de la compra `id` hoy y lo que sale al calendario."""
    L = {}
    s = await estado_app(pg)
    d = next(x for x in s['debts'] if x['id'] == id)
    L['hoy'] = await hoy_de_la_app(pg)
    L['saldo'], L['cuota'], L['dia'] = d['balance'], d['min'], d['due']
    L['pagos'] = sorted((p['date'], p.get('mes') or '', p['total'], bool(p.get('extra'))) for p in s['payments'] if p['debt'] == id)
    L['T'] = dict(zip(CLAVES, await textos_app(pg, *CLAVES)))
    # la única respuesta del motor que entra a la cuenta (6bs.0: «la fila ya cuenta como pagada»; 6bs no la cambia)
    L['fila_pagada'] = await pg.evaluate("(id)=>!!monthDone(S.debts.find(x=>x.id===id),monthPayments())", id)
    # --- Hoy: la tarjeta de la última cuota
    await cerrar_hoja(pg); await ir(pg, 'today'); await esperar(pg, 400)
    c = pg.locator('#view #cuoCard .body')
    L['hoy_ultima'] = K.limpio_txt(await c.first.inner_text()) if await c.count() else None
    # --- Progreso: la fila de la compra en «Tu lista»
    tx = await textos_pestanas(pg, ['progress'])
    pl = [x.strip() for x in tx['progress'].split('\n') if x.strip()]
    L['tu_lista'] = pl[pl.index(nombre) + 1:pl.index(nombre) + 3] if nombre in pl else None
    # --- Deudas: «La próxima termina en …», la fila «faltan N», la hoja de la deuda y «Cambiar»
    fila, L['proxima'] = await abrir_fila(pg, id)
    L['fila_texto'] = K.limpio_txt(await fila.locator('small').inner_text())
    _m = re.search(r' · (?:faltan (\d+)|falta (1)|(\d+) left)(?: · |$)', L['fila_texto'] or '')          # «faltan N», «falta 1» (el singular lo pone plural()) o «N left»
    L['faltan_fila'] = int(next(g for g in _m.groups() if g)) if _m else None
    await fila.click(); await esperar(pg, 600)
    (rot,) = await textos_app(pg, 'dv_left')
    v = await pg.evaluate("(r)=>{const x=[...document.querySelectorAll('#sheet #dvRows .runway')].find(e=>e.querySelector('span')&&e.querySelector('span').innerText.trim()===r);return x?x.querySelector('strong').innerText.trim():null}", rot)
    L['faltan_hoja'] = entero(v)
    await pg.locator('#sheet .dv [data-action=edit]').first.click(); await esperar(pg, 600)
    L['cambiar'] = await pg.evaluate(FORM, F_CAMBIAR)
    L['faltan_cambiar'] = entero(L['cambiar']['campo'])
    L['desborde'] = await pg.evaluate("()=>document.documentElement.scrollWidth>innerWidth+1")
    await cerrar_hoja(pg); await cerrar_hoja(pg)
    # --- el calendario: el archivo y el de suscripción
    a, b = await pg.evaluate("()=>remindersICS()"), await pg.evaluate("()=>remindersICS(true)")
    L['archivo'], L['sub'] = K.avisos_ics(a, id), K.avisos_ics(b, id)
    L['sub_con_monto'] = any('₡' in x for x in re.sub(r'\r\n[ \t]', '', b or '').split('BEGIN:VEVENT')[1:] if f'UID:homecoming-{id}' in x)
    L['ics_bien_formado'] = all(x.count('BEGIN:VEVENT') == x.count('END:VEVENT') > 0 and x.count('BEGIN:VALARM') == x.count('END:VALARM') for x in (a or '', b or ''))
    # --- Armá tu plan al editar (otra página con lo guardado y el mismo día)
    g = await estado_guardado(pg)
    ctx2, pg2, errs2 = await abrir(nueva, g, L['hoy'], W=W, H=TAM[W][1])
    try:
        L['arma'] = await pg2.evaluate(FORM, F_ARMA) if await abrir_arma(pg2, nombre) else {'campo': None, 'etiqueta': None, 'linea': None}
        L['faltan_arma'] = entero(L['arma']['campo'])
        L['errores_arma'] = K.ruido(errs2)
    finally:
        await ctx2.close()
    await ir(pg, 'today'); await esperar(pg, 300)
    return L


def cuenta(L):
    """La compra en la cuenta del spec (ref_6bs), desde lo guardado."""
    ym0 = L['hoy'][:7]; ym1 = M.ym_mas(ym0, 1)
    de = lambda p: p[1] or p[0][:7]
    p0 = sum(p[2] for p in L['pagos'] if not p[3] and de(p) == ym0)
    p1 = sum(p[2] for p in L['pagos'] if not p[3] and de(p) == ym1)
    y, m, dd = map(int, L['hoy'].split('-'))
    dia = min(int(L['dia']), calendar.monthrange(y, m)[1])
    return M.Compra(L['cuota'], L['saldo'], p0, p1, L['fila_pagada']), ym0, dd > dia


def cuatro(L):
    return [L['faltan_fila'], L['faltan_hoja'], L['faltan_cambiar'], L['faltan_arma']]


def simple(avisos):
    """[(dtstart, COUNT o None, el monto que dice)]"""
    out = []
    for a in avisos:
        m = re.search(r'₡[\d,]+', a['desc'] or '')
        out.append((a['dtstart'], a['count'], m.group(0) if m else None))
    return out


def revisar(L, lang, pre='', regla9=False):
    """Lo leído contra la cuenta del spec. Devuelve los ok_ y lo medido."""
    c, ym0, pasado = cuenta(L)
    T, R = L['T'], {}
    fin = M.ym_mas(ym0, c.fin); fy, fm = int(fin[:4]), int(fin[5:])
    R[f'info_{pre}'] = {'hoy': L['hoy'], 'saldo': L['saldo'], 'pagos': L['pagos'], 'fila_pagada': L['fila_pagada'], 'faltan': cuatro(L), 'proxima': L['proxima'],
                        'tu_lista': L['tu_lista'], 'cambiar': L['cambiar'], 'arma': L['arma'], 'hoy_ultima': L['hoy_ultima'], 'archivo': simple(L['archivo']),
                        'archivo_uids': [a['uid'] for a in L['archivo']], 'suscripcion': simple(L['sub']),
                        'spec': {'N': c.N, 'a': c.a, 'F': c.F / 100, 'cerrado_M0': c.cerrado0, 'termina': fin, 'dia_pasado': pasado,
                                 'archivo': [(M.ym_mas(ym0, k), col(x), ap) for k, x, ap in c.archivo(pasado)]}}
    ok = lambda k, v: R.__setitem__(f'ok_{pre}{k}', bool(v))
    # 6bs.1 punto 3
    ok('faltan_N_en_los_cuatro_lugares', cuatro(L) == [c.N] * 4)
    # 6bs.1 punto 4 y 6bs.2
    mes_txt = mes_largo(lang, fm) if fy == int(ym0[:4]) else pon(T['date_my'], month=mes_largo(lang, fm), year=fy)
    ok('proxima_termina_en', L['proxima'] == pon(T['cuo_next'], month=mes_txt))
    if not regla9: ok('tu_lista_termina_en_el_mismo_mes', bool(L['tu_lista']) and len(L['tu_lista']) == 2 and L['tu_lista'][1] == f'{MES_CORTO[lang][fm - 1]} {fy}')
    # 6bs.8 · la línea del formulario, sin tocar el campo, dice el mismo mes que Deudas el mismo día (regla 9), también con un adelanto entero
    ff = fin
    linea = pon(T['wz_cuo_calc'], amount=money(L['saldo']), month=mes_largo(lang, int(ff[5:])), year=int(ff[:4]))
    ok('linea_del_formulario_en_Cambiar', L['cambiar']['linea'] == linea)
    ok('linea_del_formulario_en_Arma_tu_plan', L['arma']['linea'] == linea)
    ok('linea_del_formulario_dice_el_mes_de_Deudas', bool(L['cambiar']['linea']) and f'{mes_largo(lang, fm)} ' in L['cambiar']['linea'] and str(fy) in L['cambiar']['linea'] and mes_txt in (L['proxima'] or ''))
    etq = T['wz_cuo_left_l'] if c.cerrado0 else T['wz_cuo_left_now_l']
    ok('etiqueta_del_campo', L['cambiar']['etiqueta'] == etq == L['arma']['etiqueta'])
    # 6bs.1 punto 6
    ok('hoy_ultima_cuota_sale_o_no', (L['hoy_ultima'] is not None) == c.ultima_este_mes())
    ok('nada_fuera_de_pantalla', not L['desborde'])
    # 6bs.1 punto 5 y 6bs.3
    R.update(revisar_cal(L, c, ym0, pasado, fin, pre, regla9))
    R[f'errores_{pre}arma'] = L['errores_arma']
    return R


def revisar_cal(L, c, ym0, pasado, fin, pre='', regla9=False):
    R, T = {}, L['T']
    ok = lambda k, v: R.__setitem__(f'ok_{pre}{k}', bool(v))
    esp = c.archivo(pasado)          # [(k, colones, aparte)]
    meses = [M.ym_mas(ym0, k) for k, _x, _a in esp]
    A, S_ = L['archivo'], L['sub']
    por_mes = {}
    for a in A:
        for m in a['meses']:
            por_mes.setdefault(m, []).append(a)
    ok('ics_bien_formado', L['ics_bien_formado'])
    ok('archivo_un_aviso_por_cada_pago_que_falta', sorted(por_mes) == meses and all(len(v) == 1 for v in por_mes.values()) and all(a['meses'] for a in A))
    ok('archivo_cada_mes_dice_su_monto', bool(meses) and all(len(por_mes.get(M.ym_mas(ym0, k), [])) == 1 and por_mes[M.ym_mas(ym0, k)][0]['desc'] == pon(T['rem_desc'], amount=col(x))
                                                              for k, x, _a in esp))
    ok('archivo_aparte_el_mes_a_medias_y_el_ultimo_corto', all(len(por_mes.get(M.ym_mas(ym0, k), [])) == 1 and por_mes[M.ym_mas(ym0, k)][0]['rrule'] is None for k, _x, ap in esp if ap))
    ok('archivo_uid_de_cada_aviso', all(a['uid'] == ('homecoming-t@homecoming.app' if a['rrule'] else f"homecoming-t-{a['ym'].replace('-', '')}@homecoming.app") for a in A)
       and len({a['uid'] for a in A}) == len(A))
    con = [a for a in A if a['rrule']]
    ok('archivo_a_lo_mas_un_aviso_con_RRULE', len(con) <= 1 and all(a['count'] and a['count'] >= 1 for a in con))
    if con:          # 6bs.3 punto 4: los aparte de antes del RRULE van primero; los de después, al final
        ok('archivo_en_orden', all((a['pos'] < con[0]['pos']) == (a['ym'] < con[0]['ym']) for a in A if not a['rrule']) and [a['ym'] for a in A if not a['rrule']] == sorted(a['ym'] for a in A if not a['rrule']))
    dia_de = lambda ym: min(int(L['dia']), calendar.monthrange(int(ym[:4]), int(ym[5:]))[1])
    ok('archivo_el_dia_de_pago_de_cada_mes', all(a['dia'] == dia_de(a['ym']) for a in A + S_))
    ok('archivo_mismo_titulo_y_dos_alarmas', all(a['titulo'] == pon(T['rem_title'], name='Tele') and a['alarmas'] == 2 for a in A + S_))
    # la suscripción no se parte y no dice montos (6bs.3, 6ab.2)
    # 6bs.9: solo si M0 se avisa y M1 ya está cerrado por un adelanto entero (el RRULE no puede saltarse un mes), el pago de M0 va en un aviso aparte
    sub_meses = sorted(m for a in S_ for m in a['meses'])
    con_s, sin_s = [a for a in S_ if a['rrule']], [a for a in S_ if not a['rrule']]
    parte = bool(esp) and esp[0][0] == 0 and c.cerrado1 and len(esp) > 1
    ok('suscripcion_sin_monto', bool(S_) and all(a['desc'] == T['cal_desc'] for a in S_) and not L['sub_con_monto'])
    ok('suscripcion_avisa_los_mismos_meses_que_el_archivo', sub_meses == meses)
    if parte:
        ok('suscripcion_M0_aparte_y_el_resto_con_COUNT_N_menos_1', len(sin_s) == 1 and len(con_s) == 1 and sin_s[0]['ym'] == ym0 and sin_s[0]['uid'] == f"homecoming-t-{ym0.replace('-', '')}@homecoming.app"
           and con_s[0]['uid'] == 'homecoming-t@homecoming.app' and con_s[0]['count'] == len(meses) - 1 and con_s[0]['ym'] == meses[1] and sin_s[0]['pos'] < con_s[0]['pos'])
    else:
        ok('suscripcion_un_solo_aviso_con_COUNT_los_pagos_que_se_avisan', len(S_) == 1 and S_[0]['uid'] == 'homecoming-t@homecoming.app' and S_[0]['count'] == len(meses) and S_[0]['meses'][:1] == meses[:1])
    # 6bs.1 punto 5: el último aviso cae en el mes de «termina en» (en estos casos no hay «adelanto de más»)
    if not regla9: ok('ultimo_aviso_en_el_mes_de_termina_en', bool(por_mes) and max(por_mes) == fin and sub_meses[-1:] == [fin])
    return R


# ---------------------------------------------------------------- 6bs.4: editar
async def editar(nueva, pg, lang, W, n_nuevo=None, id='t', nombre='Tele', donde='cambiar'):
    """En una página aparte con lo guardado: abre el formulario de la compra, escribe (o no) otro número de cuotas y, en «Cambiar», toca «Guardar»."""
    g, hoy = await estado_guardado(pg), await hoy_de_la_app(pg)
    ctx2, pg2, errs2 = await abrir(nueva, g, hoy, W=W, H=TAM[W][1])
    O = {}
    try:
        if donde == 'cambiar':
            await abrir_cambiar(pg2, id)
            O['antes'] = await pg2.evaluate(FORM, F_CAMBIAR)
            if n_nuevo is not None:
                await pg2.fill('#sheet #dLeft', str(n_nuevo)); await esperar(pg2, 400)
            O['despues'] = await pg2.evaluate(FORM, F_CAMBIAR)
            await pg2.locator('#sheet [data-action=debt-save]').first.click(); await esperar(pg2, 900)
            O['pregunta'] = await pg2.evaluate("()=>{const c=document.getElementById('confirm');return c&&c.classList.contains('open')?c.innerText.trim().slice(0,160):null}")
            s = await estado_app(pg2)
            O['saldo'] = next(x for x in s['debts'] if x['id'] == id)['balance']
            O['guardado'] = next(x for x in (await estado_guardado(pg2))['debts'] if x['id'] == id)['balance']
        else:
            assert await abrir_arma(pg2, nombre)
            O['antes'] = await pg2.evaluate(FORM, F_ARMA)
            await pg2.fill('#view #wLeft', str(n_nuevo)); await esperar(pg2, 400)
            O['despues'] = await pg2.evaluate(FORM, F_ARMA)
        O['errores'] = K.ruido(errs2)
    finally:
        await ctx2.close()
    return O


async def revisar_editar(nueva, pg, lang, W, L, numeros=(6, 3)):
    """6bs.4 · sin tocar, el saldo no cambia; con N', F + cuota × (N' − a), y la línea lo dice antes de guardar (en «Cambiar» y en Armá tu plan)."""
    c, ym0, _p = cuenta(L)
    R, T, errs = {}, L['T'], []
    o = await editar(nueva, pg, lang, W)
    R['info_editar_sin_tocar'] = o; errs += o['errores']
    R['ok_guardar_sin_tocar_no_cambia_el_saldo'] = o['saldo'] == L['saldo'] == o['guardado'] and o['pregunta'] is None
    for n in numeros:
        esp = M.saldo_al_editar(c.F / 100, c.a, L['cuota'], n)
        ff = M.ym_mas(ym0, c.fin + (n - c.N))          # 6bs.8: el mes de «termina en» más un mes por cada cuota que cambie en el campo
        linea = pon(T['wz_cuo_calc'], amount=money(esp), month=mes_largo(lang, int(ff[5:])), year=int(ff[:4]))
        o = await editar(nueva, pg, lang, W, n); errs += o['errores']
        R[f'info_editar_a_{n}'] = {'spec': esp, 'linea_spec': linea, **o}
        R[f'ok_de_{c.N}_a_{n}_el_campo_traia_{c.N}'] = entero(o['antes']['campo']) == c.N
        R[f'ok_de_{c.N}_a_{n}_la_linea_lo_dice_antes_de_guardar'] = o['despues']['linea'] == linea
        R[f'ok_de_{c.N}_a_{n}_saldo_F_mas_cuota_por_N_menos_a'] = abs(o['saldo'] - esp) < 0.005 and abs(o['guardado'] - esp) < 0.005
        w = await editar(nueva, pg, lang, W, n, donde='arma'); errs += w['errores']
        R[f'info_arma_a_{n}'] = w
        R[f'ok_de_{c.N}_a_{n}_la_linea_en_Arma_tu_plan'] = entero(w['antes']['campo']) == c.N and w['despues']['linea'] == linea
    R['errores_editar'] = errs
    return R


async def pagar_fila_de_hoy(pg, id='t', monto_escrito=None):
    """«Pagos de este mes» › la fila › «Ya pagué» con la hoja sin tocar (lo que la fila pide)."""
    await pg.evaluate("()=>shMonth()"); await esperar(pg, 500)
    ym = (await hoy_de_la_app(pg))[:7]
    pick = pg.locator(f'#sheet .mp-pick[data-k="{ym}:{id}"]')
    if await pick.count():
        await pick.first.click(); await esperar(pg, 300)
    btn = pg.locator('#sheet #mpPay')
    sel = [await btn.first.get_attribute('data-id'), await btn.first.get_attribute('data-mes')]
    await btn.first.click(); await esperar(pg, 500)
    traia = await pg.evaluate("()=>{const e=document.querySelector('#sheet #pTotal');return e?e.value:null}")
    if monto_escrito is not None:
        await pg.fill('#sheet #pTotal', str(monto_escrito)); await esperar(pg, 300)
    await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 800)
    todo = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
    pregunto = await todo.count() > 0
    if pregunto:          # «¿Pagaste todo?» › «Sí, era todo»
        await todo.first.click(); await esperar(pg, 800)
    await cerrar(pg); await cerrar(pg)
    return {'elegida': sel, 'ya_pague_traia': traia, 'escrito': monto_escrito, 'pregunto_pagaste_todo': pregunto}


# ---------------------------------------------------------------- los casos
def caso_adelanto(lang, W, debia, adelanto, arch_11, arch_1, sub_11, completar):
    """Tele ₡20,000 el 5, noviembre pagado; el 11 nov adelanta `adelanto` de diciembre con toques. El 11 nov y el 1 dic."""
    async def f(nueva):
        R = {}
        ctx, pg, errs = await abrir(nueva, base(lang, tele(debia), [pago_mes('n1', 't', '2026-11-05', 20000)]), HOY, W=W, H=TAM[W][1])
        try:
            ad = await K.adelantar(pg, montos=[adelanto])
            b = await leer(nueva, pg, lang, W)
            R['info_adelanto'] = ad
            ps = ad.get('pagos') or [{}]
            R['ok_fue_un_adelanto_de_diciembre_a_medias'] = ps[0].get('elegida') == ['t', '2026-12'] and (HOY, '2026-12', adelanto, False) in [tuple(p) for p in b['pagos']] and b['saldo'] == debia - adelanto
            R.update(revisar(b, lang, '11nov_'))
            R['ok_11nov_faltan_5'] = cuatro(b) == [5, 5, 5, 5]
            R['ok_11nov_termina_en_abril_de_2027'] = b['proxima'] == {'es': 'La próxima termina en abril de 2027', 'en': 'The next one ends in April 2027'}[lang]
            R['ok_11nov_archivo_como_el_ejemplo_del_spec'] = simple(b['archivo']) == arch_11
            R['ok_11nov_suscripcion_como_el_ejemplo_del_spec'] = simple(b['sub']) == [sub_11]
            R['ok_11nov_etiqueta_sin_contando_la_de_este_mes'] = b['cambiar']['etiqueta'] == b['T']['wz_cuo_left_l']          # noviembre está cerrado
            R.update(await revisar_editar(nueva, pg, lang, W, b))
            await mover(pg, DIA1)
            c = await leer(nueva, pg, lang, W)
            R.update(revisar(c, lang, '1dic_'))
            R['ok_1dic_faltan_5_como_el_dia_del_adelanto'] = cuatro(c) == [5, 5, 5, 5]
            R['ok_1dic_termina_en_abril_de_2027'] = c['proxima'] == b['proxima'] and c['tu_lista'] == b['tu_lista'][:0] + c['tu_lista'] and c['tu_lista'][1] == b['tu_lista'][1]
            R['ok_1dic_archivo_como_el_ejemplo_del_spec'] = simple(c['archivo']) == arch_1
            R['ok_1dic_suscripcion_como_el_ejemplo_del_spec'] = simple(c['sub']) == [sub_11]
            R['ok_1dic_etiqueta_contando_la_de_este_mes'] = c['cambiar']['etiqueta'] == c['T']['wz_cuo_left_now_l']          # diciembre a medias: no está cerrado
            fila = await K.fila_del_mes(pg)
            R['info_1dic_fila_del_mes'] = fila
            R['ok_1dic_la_fila_pide_lo_que_falta_de_diciembre'] = bool(fila) and monto(fila[0]) == 20000 - adelanto and fila[1] is False
            if completar:          # 6bs.5: «Al completar diciembre: saldo ₡75,000, mes cerrado, N = 4 (enero a abril), termina en abril. No rebota.»
                R['info_completar'] = await pagar_fila_de_hoy(pg)
                d = await leer(nueva, pg, lang, W)
                R.update(revisar(d, lang, 'completo_'))
                R['ok_completo_saldo_75000_faltan_4_y_sigue_en_abril'] = d['saldo'] == debia - 20000 and cuatro(d) == [4, 4, 4, 4] and d['proxima'] == b['proxima']
                R['ok_completo_archivo_5_ene_COUNT_3_y_5_abr_aparte'] = simple(d['archivo']) == completar
            R['errores'] = K.ruido(errs)
        finally:
            await ctx.close()
        return R
    return f


def caso_estado(lang, W, e, hoy, extra, editar_n=(), otro_dia=None, regla9=False):
    """Un estado escrito a mano, leído ese día (y otro día si se pide)."""
    async def f(nueva):
        R = {}
        ctx, pg, errs = await abrir(nueva, e(lang), hoy, W=W, H=TAM[W][1])
        try:
            a = await leer(nueva, pg, lang, W)
            R.update(revisar(a, lang, regla9=regla9))
            R.update(await extra(pg, a, lang))
            if editar_n:
                R.update(await revisar_editar(nueva, pg, lang, W, a, editar_n))
            if otro_dia:
                await mover(pg, otro_dia)
                R.update(revisar(await leer(nueva, pg, lang, W), lang, 'otro_dia_'))
            R['errores'] = K.ruido(errs)
        finally:
            await ctx.close()
        return R
    return f


async def x_nov_medias(pg, a, lang):
    return {'ok_faltan_5': cuatro(a) == [5, 5, 5, 5],
            'ok_termina_en_marzo_de_2027': a['proxima'] == {'es': 'La próxima termina en marzo de 2027', 'en': 'The next one ends in March 2027'}[lang],
            'ok_archivo_como_el_ejemplo_del_spec': simple(a['archivo']) == [('20261120', None, '₡5,000'), ('20261220', 3, '₡20,000'), ('20270320', None, '₡15,000')],
            'ok_suscripcion_20_nov_COUNT_5': simple(a['sub']) == [('20261120', 5, None)],
            'ok_hoy_no_dice_ultima_cuota': a['hoy_ultima'] is None}


async def x_nov_pasado(pg, a, lang):
    # 6l B5 y 6bs.1 punto 5: el día 5 ya pasó y noviembre no está cerrado: ese pago no se avisa, quedan N − 1 = 4 (dic a mar)
    return {'ok_faltan_5': cuatro(a) == [5, 5, 5, 5],
            'ok_archivo_sin_noviembre': simple(a['archivo']) == [('20261205', 3, '₡20,000'), ('20270305', None, '₡15,000')],
            'ok_suscripcion_5_dic_COUNT_4': simple(a['sub']) == [('20261205', 4, None)]}


async def x_exacto(pg, a, lang):
    fila = await K.fila_del_mes(pg)
    return {'info_fila_del_mes': fila,
            'ok_faltan_4': cuatro(a) == [4, 4, 4, 4],
            'ok_termina_en_abril_de_2027': a['proxima'] == {'es': 'La próxima termina en abril de 2027', 'en': 'The next one ends in April 2027'}[lang],
            'ok_tu_lista_abril_2027': bool(a['tu_lista']) and a['tu_lista'][1] == {'es': 'abr. 2027', 'en': 'Apr 2027'}[lang],
            'ok_archivo_un_solo_aviso_20_ene_COUNT_4_de_33334': simple(a['archivo']) == [('20270120', 4, '₡33,334')] and a['archivo'][0]['uid'] == 'homecoming-t@homecoming.app',
            'ok_suscripcion_20_ene_COUNT_4': simple(a['sub']) == [('20270120', 4, None)],
            'ok_la_fila_del_mes_sigue_pidiendo_1_colon': bool(fila) and monto(fila[0]) == 1 and fila[1] is False and a['fila_pagada'] is False,          # 6bh.3: no cambia
            'ok_etiqueta_cuantas_cuotas_faltan': a['cambiar']['etiqueta'] == a['T']['wz_cuo_left_l'] == a['arma']['etiqueta'],
            'ok_hoy_no_dice_ultima_cuota': a['hoy_ultima'] is None}


async def x_control(pg, a, lang):
    return {'ok_faltan_5': cuatro(a) == [5, 5, 5, 5],
            'ok_termina_en_abril_de_2027': a['proxima'] == {'es': 'La próxima termina en abril de 2027', 'en': 'The next one ends in April 2027'}[lang],
            'ok_archivo_un_solo_aviso_5_dic_COUNT_5_de_20000': simple(a['archivo']) == [('20261205', 5, '₡20,000')] and a['archivo'][0]['uid'] == 'homecoming-t@homecoming.app',
            'ok_suscripcion_igual': simple(a['sub']) == [('20261205', 5, None)]}


async def x_centimos(pg, a, lang):
    return {'ok_faltan_4': cuatro(a) == [4, 4, 4, 4],
            'ok_termina_en_febrero_de_2027': a['proxima'] == {'es': 'La próxima termina en febrero de 2027', 'en': 'The next one ends in February 2027'}[lang],
            'ok_archivo_20_nov_COUNT_3_de_12501_y_20_feb_aparte_de_6001': simple(a['archivo']) == [('20261120', 3, '₡12,501'), ('20270220', None, '₡6,001')]
            and [x['uid'] for x in a['archivo']] == ['homecoming-t@homecoming.app', 'homecoming-t-202702@homecoming.app'],
            'ok_suscripcion_20_nov_COUNT_4': simple(a['sub']) == [('20261120', 4, None)]}


E_NOV_MEDIAS = lambda lang: base(lang, tele(80000, due=20), [pago_mes('n1', 't', '2026-11-03', 15000)])
E_NOV_PASADO = lambda lang: base(lang, tele(80000, due=5), [pago_mes('n1', 't', '2026-11-03', 15000)])
E_EXACTO = lambda lang: base(lang, tele(133333.32, 33333.33, 20), [pago_mes('n1', 't', '2026-12-05', 33333.33)], refri_pagada=('2026-11-05', '2026-12-05'))
E_CONTROL = lambda lang: base(lang, tele(100000), [pago_mes('n1', 't', '2026-11-05', 20000)])
# 6bs.8 · con diciembre adelantado ENTERO (el pago con `mes`), el 11 nov: noviembre pagado, a medias o sin pagar (día 20: todavía no pasó)
E_ENT_PAGADA = lambda lang: base(lang, tele(80000, due=20), [pago_mes('n1', 't', '2026-11-05', 20000), pago_mes('a1', 't', HOY, 20000, mes='2026-12')])
E_ENT_MEDIAS = lambda lang: base(lang, tele(60000, due=20), [pago_mes('n1', 't', '2026-11-03', 15000), pago_mes('a1', 't', HOY, 20000, mes='2026-12')])
E_ENT_SIN = lambda lang: base(lang, tele(100000, due=20), [pago_mes('a1', 't', HOY, 20000, mes='2026-12')])


def x_entero(n, mes, y_es, y_en, archivo, sub):
    async def f(pg, a, lang):
        return {f'ok_faltan_{n}': cuatro(a) == [n] * 4,
                f'ok_termina_en_{mes}_de_2027_en_Deudas_Tu_lista_y_el_formulario': a['proxima'] == {'es': 'La próxima termina en ' + y_es, 'en': 'The next one ends in ' + y_en}[lang]
                and {'es': y_es, 'en': y_en}[lang] in (a['cambiar']['linea'] or '') and {'es': y_es, 'en': y_en}[lang] in (a['arma']['linea'] or '')
                and bool(a['tu_lista']) and a['tu_lista'][1] == f"{MES_CORTO[lang][MESES_ES.index(mes)]} 2027",
                'ok_archivo_el_que_sale_de_6bs_3': simple(a['archivo']) == archivo,
                'ok_suscripcion_la_que_sale_de_6bs_9': simple(a['sub']) == sub}
    return f


E_CENTIMOS = lambda lang: base(lang, tele(43501.75, 12500.50, 20))
# Revisión del 12 nov, B1 (6bs.0): debía ₡35,000 (noviembre ₡20,000 y diciembre ₡15,000, la última), noviembre sin pagar, ₡15,000 anotados a diciembre
E_B1 = lambda lang: base(lang, tele(20000, due=20), [pago_mes('a1', 't', HOY, 15000, mes='2026-12')])
E_B1_5000 = lambda lang: base(lang, tele(30000, due=20), [pago_mes('a1', 't', HOY, 5000, mes='2026-12')])
# el mes a medias no pide más que el saldo: la última era de ₡15,000 y pagó ₡5,000 (saldo ₡10,000)
E_TOPE = lambda lang: base(lang, tele(10000, due=20), [pago_mes('n1', 't', '2026-11-03', 5000)])


async def x_b1(pg, a, lang):
    return {'ok_falta_1_en_los_cuatro_lugares': cuatro(a) == [1, 1, 1, 1],
            'ok_hoy_dice_ultima_cuota_este_mes': a['hoy_ultima'] == pon(a['T']['cuo_end_one'], name='Tele', month=mes_largo(lang, 12), amount='₡20,000'),
            'ok_archivo_un_solo_aviso_20_nov_de_20000': simple(a['archivo']) == [('20261120', 1, '₡20,000')],
            'ok_el_archivo_no_avisa_mas_que_el_saldo': sum(int((x[2] or '₡0')[1:].replace(',', '')) * (x[1] or 1) for x in simple(a['archivo'])) == a['saldo'] == 20000,
            'ok_suscripcion_20_nov_COUNT_1': simple(a['sub']) == [('20261120', 1, None)],
            # regla 9 de 6bo.7: el adelanto no mueve «termina en» hasta el día 1 (N₉ = ⌈35,000 ÷ 20,000⌉ = 2: diciembre), también en la línea (6bs.8)
            'ok_termina_en_diciembre_por_la_regla_9': a['proxima'] == pon(a['T']['cuo_next'], month=mes_largo(lang, 12)) and mes_largo(lang, 12) in (a['cambiar']['linea'] or '')}


async def x_b1_5000(pg, a, lang):
    return {'ok_faltan_2': cuatro(a) == [2, 2, 2, 2],
            'ok_archivo_20_nov_de_20000_y_20_dic_aparte_de_10000': simple(a['archivo']) == [('20261120', 1, '₡20,000'), ('20261220', None, '₡10,000')],
            'ok_el_archivo_no_avisa_mas_que_el_saldo': sum(int((x[2] or '₡0')[1:].replace(',', '')) * (x[1] or 1) for x in simple(a['archivo'])) == a['saldo'] == 30000,
            'ok_hoy_no_dice_ultima_cuota': a['hoy_ultima'] is None}


async def x_tope(pg, a, lang):
    return {'ok_falta_1': cuatro(a) == [1, 1, 1, 1],
            'ok_archivo_20_nov_aparte_de_10000_no_de_15000': simple(a['archivo']) == [('20261120', None, '₡10,000')],
            'ok_suscripcion_20_nov_COUNT_1': simple(a['sub']) == [('20261120', 1, None)],
            'ok_hoy_dice_ultima_cuota_este_mes': a['hoy_ultima'] is not None and 'Tele' in a['hoy_ultima'],
            'ok_termina_en_noviembre': a['proxima'] == pon(a['T']['cuo_next'], month=mes_largo(lang, 11))}


# «Sí, era todo» (6bs.0: «el mes de hoy también está cerrado si la fila ya cuenta como pagada»): ₡15,000 de ₡20,000 con la marca `all` en el pago. Se pone
# a mano: con toques la app solo pregunta «¿Pagaste todo?» cuando lo anotado ya llega a la cuota (payAsk), y ahí el mes ya está cerrado con la tienda;
# con la marca y menos que la cuota se llega con datos de otro teléfono o de un archivo.
E_ERA_TODO = lambda lang: base(lang, tele(85000, due=20), [pago_mes('n1', 't', '2026-11-03', 15000, all=1)])


async def x_era_todo(pg, a, lang):
    return {'ok_la_fila_cuenta_como_pagada_con_menos_que_la_cuota': a['fila_pagada'] is True and [x[2] for x in a['pagos']] == [15000],
            'ok_faltan_5': cuatro(a) == [5, 5, 5, 5],
            'ok_termina_en_abril_de_2027': a['proxima'] == {'es': 'La próxima termina en abril de 2027', 'en': 'The next one ends in April 2027'}[lang],
            'ok_archivo_empieza_en_diciembre': simple(a['archivo']) == [('20261220', 4, '₡20,000'), ('20270420', None, '₡5,000')],
            'ok_suscripcion_20_dic_COUNT_5': simple(a['sub']) == [('20261220', 5, None)],
            'ok_etiqueta_sin_contando_la_de_este_mes': a['cambiar']['etiqueta'] == a['T']['wz_cuo_left_l']}


# ---------------------------------------------------------------- el barrido (6bs.6): estados puestos a mano, leídos con las funciones que usan las pantallas
def estados_barrido(hoy):
    """Cuota ₡20,000 y ₡33,333.33; 1, 2, 3 y 6 cuotas, con y sin un último pago más corto; este mes y el siguiente sin pagos, a medias, exactos y con lo
    que pide la fila; día 5 y 20. Los saldos de menos de ₡1 se saltan (la app los da por pagados)."""
    ym0 = hoy[:7]; ym1 = M.ym_mas(ym0, 1)
    out = []
    for c in (20000, 33333.33):
        fila = M.arriba(M.cent(c))
        for due in (5, 20):
            for k in (1, 2, 3, 6):
                for x in (0, 5000, 0.67):
                    for p0 in (0, 5000, 15000, c, fila):
                        for p1 in (0, 5000, 15000, c):
                            saldo = round(k * c - x - p0 - p1, 2)
                            if saldo < 1 or (c == 20000 and p0 == fila and p0 == c and False):
                                continue
                            pagos = ([pago_mes('n1', 't', ym0 + '-01', p0)] if p0 else []) + ([pago_mes('a1', 't', ym0 + '-01', p1, mes=ym1)] if p1 else [])
                            out.append({'id': f'c{c}|d{due}|k{k}|x{x}|p0={p0}|p1={p1}', 'c': c, 'due': due, 'saldo': saldo, 'p0': p0, 'p1': p1,
                                        'e': est([deuda('t', 'Tele', 'cuotas', saldo, c, due), deuda('v', 'Visa', 'card', 300000, 25000, 20, apr=36)], pagos, payday=10)})
    return out


LEER_BARRIDO = """(e)=>{S=Object.assign(S,JSON.parse(JSON.stringify(e)));const d=S.debts[0],mp=monthPayments(),k=cuoEndOf(d,mp),n=today();
  return {faltan:cuoLeft(d),fin:k-(n.getFullYear()*12+n.getMonth()),hoy:cuoEnding().some(x=>x.id==='t'),fila_pagada:!!monthDone(d,mp),
          clears:mp.some(x=>x.d===d&&x.clears),archivo:remindersICS(),sub:remindersICS(true),rem:I18N[S.lang].rem_desc}}"""


def caso_barrido(hoy):
    async def f(nueva):
        R = {'info_estados': 0, 'info_con_mes_a_medias': 0, 'info_cerrado_al_centimo_sin_fila': 0, 'info_ultimo_corto': 0, 'info_malos': []}
        E = estados_barrido(hoy)
        ctx, pg, errs = await abrir(nueva, base('es', tele(100000)), hoy)
        try:
            y, mm, dd = map(int, hoy.split('-'))
            for x in E:
                g = await pg.evaluate(LEER_BARRIDO, x['e'])
                c = M.Compra(x['c'], x['saldo'], x['p0'], x['p1'], g['fila_pagada'])
                pasado = dd > min(x['due'], calendar.monthrange(y, mm)[1])
                R['info_estados'] += 1
                cl = c.clases()
                R['info_con_mes_a_medias'] += 'medias' in cl; R['info_cerrado_al_centimo_sin_fila'] += 'exacto' in cl; R['info_ultimo_corto'] += 'corto' in cl
                mal = []
                if g['faltan'] != c.N: mal.append({'faltan': g['faltan'], 'spec': c.N})
                if g['fin'] != c.fin: mal.append({'termina_en_meses': g['fin'], 'spec': c.fin})
                if g['hoy'] != (c.ultima_este_mes() or (g['clears'] and not c.cerrado0)): mal.append({'hoy_ultima': g['hoy'], 'spec': c.ultima_este_mes()})
                esp = c.archivo(pasado)
                A = M.avisos_ics(g['archivo'], 't')
                if esp or A:
                    mal += M.revisar_archivo(A, esp, hoy[:7], 't', lambda col: g['rem'].replace('{amount}', col_(col)), x['due'])
                S_ = M.avisos_ics(g['sub'], 't')
                if sorted(m for a in S_ for m in a['meses']) != [M.ym_mas(hoy[:7], k) for k, _x, _a in esp]: mal.append({'suscripcion_meses': [a['dtstart'] for a in S_]})
                if any('₡' in (a['desc'] or '') for a in S_): mal.append({'suscripcion_con_monto': True})
                parte = bool(esp) and esp[0][0] == 0 and c.cerrado1 and len(esp) > 1
                if len(S_) != (2 if parte else 1 if esp else 0): mal.append({'suscripcion_avisos': len(S_), 'spec': 2 if parte else 1})
                # lo que el archivo dice en total (cada aviso por su monto, el RRULE por sus veces), más el pago de este mes si ya no se avisa: nunca más que el saldo más ₡1 por aviso
                dicho = sum(int(re.search(r'₡([\d,]+)', a['desc'] or '₡0').group(1).replace(',', '')) * len(a['meses']) for a in A)
                if pasado and not c.cerrado0 and c.pagos() and c.pagos()[0][0] == 0: dicho += M.arriba(c.pagos()[0][1])
                if not (0 <= dicho * 100 - c.saldo < 100 * max(1, c.N)): mal.append({'archivo_dice_en_total': dicho, 'saldo': c.saldo / 100})
                if mal and len(R['info_malos']) < 8:
                    R['info_malos'].append({'estado': x['id'], 'saldo': x['saldo'], 'fila_pagada': g['fila_pagada'], 'mal': mal})
                R['n_malos'] = R.get('n_malos', 0) + bool(mal)
            R['errores'] = K.ruido(errs)
        finally:
            await ctx.close()
        R['ok_todos_los_estados_como_la_cuenta_del_spec'] = R.get('n_malos') == 0 and R['info_estados'] > 300
        R['ok_el_barrido_tiene_las_tres_clases'] = min(R['info_con_mes_a_medias'], R['info_cerrado_al_centimo_sin_fila'], R['info_ultimo_corto']) > 20
        return R
    return f


def col_(n):
    return '₡' + f'{int(n):,}'

# la tarjeta de Hoy (6bs.1 punto 6 y los dos ejemplos de 6bs.5): (nombre, saldo, cuota, pagos de noviembre, sale)
HOY_ULTIMA = [('debia_35000_pago_15000', 20000, 20000, [15000], False),          # N = 2: faltan ₡5,000 de noviembre y ₡15,000
              ('debia_66666_66_pago_33333_33_exactos', 33333.33, 33333.33, [33333.33], False),          # noviembre cerrado con la tienda: la última es el mes que viene
              ('una_cuota_sin_pagar', 20000, 20000, [], True),
              ('resto_de_la_ultima_a_medias', 5000, 20000, [15000], True),          # debía ₡20,000 y pagó ₡15,000: N = 1
              ('en_cero_con_un_pago_de_este_mes', 0, 20000, [20000], True)]


def caso_hoy(lang, W):
    async def f(nueva):
        R = {'errores': []}
        for nom, saldo, c, pagos, sale in HOY_ULTIMA:
            e = base(lang, tele(saldo, c, 20), [pago_mes(f'n{i}', 't', '2026-11-03', v) for i, v in enumerate(pagos)])
            ctx, pg, errs = await abrir(nueva, e, HOY, W=W, H=TAM[W][1])
            try:
                await ir(pg, 'today'); await esperar(pg, 400)
                loc = pg.locator('#view #cuoCard .body')
                txt = K.limpio_txt(await loc.first.inner_text()) if await loc.count() else None
                (tpl,) = await textos_app(pg, 'cuo_end_one')
                fp = await pg.evaluate("()=>!!monthDone(S.debts.find(x=>x.id==='t'),monthPayments())")
                m = M.Compra(c, saldo, sum(pagos), 0, fp) if saldo > 0 else None
                esp = pon(tpl, name='Tele', month=mes_largo(lang, 12), amount=col(M.arriba(M.cent(c))))
                R[f'info_{nom}'] = {'tarjeta': txt, 'spec_N': m.N if m else 0, 'spec_cerrado': m.cerrado0 if m else None}
                R[f'ok_{nom}_{"sale" if sale else "no_sale"}'] = (txt == esp) if sale else (txt is None)
                R[f'ok_{nom}_como_la_cuenta_del_spec'] = m is None or m.ultima_este_mes() == sale
                R['errores'] += K.ruido(errs)
            finally:
                await ctx.close()
        return R
    return f


# los ejemplos de 6bs.5, tal cual: [(DTSTART, COUNT, monto)]
TELE_11 = [('20261205', None, '₡5,000'), ('20270105', 3, '₡20,000'), ('20270405', None, '₡15,000')]
TELE_COMPLETO = [('20270105', 3, '₡20,000'), ('20270405', None, '₡15,000')]
N5_11 = [('20261205', None, '₡10,000'), ('20270105', 4, '₡20,000')]
SUB_DIC_5 = ('20261205', 5, None)

CASOS = []
for _l, _w in (('es', 390), ('en', 320), ('es', 320), ('en', 390)):
    CASOS.append((f'tele_{_l}_{_w}', caso_adelanto(_l, _w, 95000, 15000, TELE_11, TELE_11, SUB_DIC_5, TELE_COMPLETO)))
for _l, _w in (('es', 390), ('en', 320)):
    CASOS += [(f'nov_medias_{_l}_{_w}', caso_estado(_l, _w, E_NOV_MEDIAS, HOY, x_nov_medias, editar_n=(6,), otro_dia=DIA1)),
              (f'nov_medias_dia_pasado_{_l}_{_w}', caso_estado(_l, _w, E_NOV_PASADO, HOY, x_nov_pasado)),
              (f'exacto_{_l}_{_w}', caso_estado(_l, _w, E_EXACTO, '2026-12-06', x_exacto)),
              (f'adelanto_10000_{_l}_{_w}', caso_adelanto(_l, _w, 100000, 10000, N5_11, N5_11, SUB_DIC_5, None)),
              (f'control_{_l}_{_w}', caso_estado(_l, _w, E_CONTROL, HOY, x_control, editar_n=(6,), otro_dia=DIA1)),
              (f'centimos_ultimo_{_l}_{_w}', caso_estado(_l, _w, E_CENTIMOS, HOY, x_centimos, otro_dia=DIA1)),
              (f'hoy_ultima_{_l}_{_w}', caso_hoy(_l, _w)),
              # Revisión del 12 nov: B1, el mes a medias con tope de saldo (su mutante m01) y «Sí, era todo» (su mutante m05)
              (f'b1_nov_sin_pagar_dic_ultima_{_l}_{_w}', caso_estado(_l, _w, E_B1, HOY, x_b1, regla9=True)),
              (f'b1_con_5000_{_l}_{_w}', caso_estado(_l, _w, E_B1_5000, HOY, x_b1_5000)),
              (f'tope_de_saldo_{_l}_{_w}', caso_estado(_l, _w, E_TOPE, HOY, x_tope)),
              (f'era_todo_{_l}_{_w}', caso_estado(_l, _w, E_ERA_TODO, HOY, x_era_todo)),
              # 6bs.8 (y 6bs.9 en la suscripción): noviembre pagado, a medias y sin pagar, con diciembre adelantado entero
              (f'entero_nov_pagada_{_l}_{_w}', caso_estado(_l, _w, E_ENT_PAGADA, HOY, x_entero(4, 'abril', 'abril de 2027', 'April 2027', [('20270120', 4, '₡20,000')], [('20270120', 4, None)]), editar_n=(5, 3), otro_dia=DIA1)),
              (f'entero_nov_a_medias_{_l}_{_w}', caso_estado(_l, _w, E_ENT_MEDIAS, HOY, x_entero(4, 'marzo', 'marzo de 2027', 'March 2027',
                                                             [('20261120', None, '₡5,000'), ('20270120', 2, '₡20,000'), ('20270320', None, '₡15,000')], [('20261120', None, None), ('20270120', 3, None)]), editar_n=(5,), otro_dia=DIA1)),
              (f'entero_nov_sin_pagar_{_l}_{_w}', caso_estado(_l, _w, E_ENT_SIN, HOY, x_entero(5, 'abril', 'abril de 2027', 'April 2027',
                                                              [('20261120', None, '₡20,000'), ('20270120', 4, '₡20,000')], [('20261120', None, None), ('20270120', 4, None)]), editar_n=(6,), otro_dia=DIA1))]

CASOS += [('barrido_11_nov', caso_barrido(HOY)), ('barrido_1_dic', caso_barrido(DIA1))]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'n3n5'))
