"""V-1 (v7.115) · la fila pagada dice el mes cuando el pago es de otro mes (spec «6bt», Wilmer R2, 12 nov).

Regla 12: lo escribió un agente que NO hizo el cambio, desde el texto de 6bt (y de 6bo.7 para saber cómo se guarda un adelanto: la fecha del día en que se
anotó y `mes`, el mes siguiente al de esa fecha, para el que cuenta). Los textos esperados están escritos a mano aquí, copiados de 6bt.1; no se leen del
diccionario de la app. De la app se usa lo que ya existía para LLEGAR y LEER (las ayudas de v7114/p006/_p006.py: estado en localStorage, reloj fijo,
shMonth(), wizOpen(), la tarjeta «¿Ya pagaste?», .mp-row, .wz-row, #splitCard).

6bt.1, la regla:
  · la fecha del pago es del mismo mes y año que hoy  → «pagado el {day}»            / «paid on the {day}» (con ordinal: «1st»)
  · es de otro mes o de otro año                      → «pagado el {day} {month}»    / «paid on {month} {day}» (mes corto, número sin «th»; sin año)
6bt.2, las 5 filas de las 4 listas (el nombre de cada caso empieza con la fila):
  mes     la hoja «Pagos de este mes»
  deudas  Deudas, «Cuánto va a cada deuda este mes»
  arma    el paso 5 de Armá tu plan, la lista de pagos del mes
  aque    el paso 5 de Armá tu plan, la fila del pago en «¿A qué deuda fue?» (y, después de contestar, la fila de esa deuda en la lista: «es el mismo pago,
          así que dice lo mismo»)
  hasta   la hoja «Pagos hasta el…» de «¿Ya pagaste?» (se llega tocando «Sí» en la tarjeta de Hoy)

Estado (reloj fijo: martes 1 dic 2026, 10:00 en Costa Rica; día de pago 30; el pago del mes es la suma de las cuotas, sin nada de más):
  Tarjeta Credomatic  vence el 20 · diciembre ADELANTADO el 15 nov (fecha 2026-11-15, mes 2026-12), ₡1,250,000 (7 cifras, 6bt.3)  → «pagado el 15 nov.» / «paid on Nov 15»
  Préstamo            vence el 10 · diciembre pagado HOY, 1 dic, ₡60,000                                                         → «pagado el 1» / «paid on the 1st»
  Carro               vence el 25 · sin pagar (para que salga la tarjeta «¿Ya pagaste?»)
  y noviembre pagado en las tres (sin eso no hay adelanto, 6bo.6 punto 4).
«¿A qué deuda fue?» (aque): la deuda de la bienvenida con un pago anotado antes del plan (pre) y dos deudas en Armá tu plan.
  · `aque_hoy_*`: el pago es de hoy (lo que una persona puede tener): «pagado el 1» en la pregunta y, después de contestar, en la lista.
  · `aque_otro_*`: ESTADO FORZADO. Un pago de antes del plan nunca lleva `mes` (la app se lo quita al cargar, 6bo.7 regla 10 f), así que en esa fila un
    pago de otro mes no se puede tener usando la app. Para que el mutante de esa fila se pueda cazar, el caso le pone la fecha 15 nov y `mes` al pago YA
    cargado, dentro de la página (sin guardar), y abre Armá tu plan. Va dicho en el informe: es la única forma de ver esa fila con otro mes.
Casos de más (a 390): `enero_<l>` (hoy 2 ene 2027, adelanto del 15 dic 2026: «pagado el 15 dic.» / «paid on Dec 15», sin año, 6bt.1 punto 4) y `set_es`
(hoy 1 oct 2026, adelanto del 30 set: «pagado el 30 set.», el ejemplo de 6bt.1), en «Pagos de este mes» y en Deudas.

Medidas (6bt.3), a 320×568, 390×844 y 440×956, en español y en inglés, con getBoundingClientRect de las letras (un Range sobre el texto, no la caja):
  · el texto «pagado el…» no se sale de la pantalla (ni de su fila) y no se corta con «…»;
  · no se monta sobre el monto (las cajas de las letras del texto y las del monto no se tocan; en las hojas, tampoco las del «✓» de debajo del monto);
  · el monto tampoco se sale; la página no se desliza de lado;
  · renglones del texto: se informa (`info_renglones`); se aceptan dos (6bt.3: a 320 con un monto de 7 cifras), tres no.

Cómo se ve fallar (medido el 12 nov, 39 casos; `python v7115/v1_pagado_mes.py /carpeta/de/la/app` o APP=carpeta):
  · v7.115 (65c5786b, /tmp/claude-0/w7115/app): pasan los 39, con la letra del contenedor y con letra-angosta.conf.
  · v7.114 (7cb5675d, /tmp/claude-0/w7114int/app): fallan 33 (mes_*, deudas_*, arma_*, hasta_*, aque_otro_*, enero_*, set_es: la fila del adelanto dice
    «pagado el 15» / «paid on the 15th»); pasan los 6 `aque_hoy_*` (son controles: un pago de hoy dice lo mismo antes y después).
  · mutantes sobre la v7.115, una fila de vuelta a `t('paid_on',…)` cada uno (/tmp/claude-0/v1mut/m1…m5); en todos, lo único que falla es el texto:
      m1 la hoja del mes        → mes_* (6), enero_* y set_es
      m2 Deudas                 → deudas_* (6), enero_* y set_es
      m3 la lista del paso 5    → arma_* (6) y aque_otro_* (6, por la fila de la lista después de contestar)
      m4 «¿A qué deuda fue?»    → aque_otro_* (6, por la fila de la pregunta): solo se caza con el estado forzado
      m5 «Pagos hasta el…»      → hasta_* (6)
  · las medidas también se vieron fallar: con un CSS de prueba (V764_INIT) que corre el texto sobre el monto o lo saca de la pantalla, fallan
    `…_no_tapa_el_monto`, `…_texto_en_pantalla` y `…_pagina_no_se_desliza`.
  · a 320 con ₡1,250,000 (v7.115): el texto queda a 21 px o más del monto en las cinco filas (con las dos letras); en Deudas en español pasa a dos renglones con la letra
    del contenedor (6bt.3 lo acepta) y cabe en uno con la angosta.
Usa assert (correr_casos). SOLO=caso corre uno (o varios con coma). Reloj fijo. Correr también con FONTCONFIG_FILE=$PWD/letra-angosta.conf desde pruebas/.
Solo Chromium; no comprobado en iPhone (la letra de Apple no está en el contenedor).
"""
import asyncio, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7114', 'p006'))
from _p006 import *  # noqa: F401,F403

HOY = '2026-12-01'
TAM = {320: (320, 568), 390: (390, 844), 440: (440, 956)}
# 6bt.1, escrito a mano. (fecha del pago, hoy) → lo que dice la fila
ESPERA = {
    'hoy': {'es': 'pagado el 1', 'en': 'paid on the 1st'},              # 1 dic 2026 visto el 1 dic 2026
    'otro': {'es': 'pagado el 15 nov.', 'en': 'paid on Nov 15'},        # 15 nov 2026 visto el 1 dic 2026
    'enero': {'es': 'pagado el 15 dic.', 'en': 'paid on Dec 15'},       # 15 dic 2026 visto el 2 ene 2027 (otro año: sin año)
    'set': {'es': 'pagado el 30 set.'},                                 # 30 set 2026 visto el 1 oct 2026
}
VIEJO = {'es': 'pagado el 15', 'en': 'paid on the 15th'}                # lo que decía antes (solo para el informe)
TXT = {'es': {'si': 'Sí', 'aque': '¿A qué deuda fue?'}, 'en': {'si': None, 'aque': None}}   # en inglés se leen del diccionario (yp_yes, f_extra_to: ya existían)


# ---------------------------------------------------------------- estados
def tres(lang, hoy=HOY, adelanto='2026-11-15', mes='2026-12', antes=('2026-11-05', '2026-11-10', '2026-11-25'), paga_hoy=True):
    """Las tres deudas con los saldos de HOY (ya sin lo pagado). El pago del mes = las cuotas (1,250,000 + 60,000 + 90,000)."""
    ds = [deuda('v', 'Tarjeta Credomatic', 'card', 3500000, 1250000, 20, apr=0), deuda('p', 'Préstamo', 'loan', 1080000, 60000, 10, apr=0),
          deuda('c', 'Carro', 'loan', 3910000, 90000, 25, apr=0)]
    pagos = [pago_mes('n1', 'v', antes[0], 1250000), pago_mes('n2', 'p', antes[1], 60000), pago_mes('n3', 'c', antes[2], 90000),
             pago_mes('a1', 'v', adelanto, 1250000, mes=mes)]
    if paga_hoy:
        pagos.append(pago_mes('d1', 'p', hoy, 60000))
    return est(ds, pagos, payday=30, budget=1400000, lang=lang)


def bienvenida_con_pago(lang):
    """La deuda de la bienvenida con un pago anotado antes del plan (pre, hoy) y dos deudas ya escritas: Armá tu plan pregunta «¿A qué deuda fue?»."""
    ds = [deuda('o', 'Todas mis deudas', 'card', 5000000, 1100000, 30, apr=0, onb=True), deuda('a', 'Tarjeta Credomatic', 'card', 3000000, 600000, 20, apr=0),
          deuda('b', 'Préstamo', 'loan', 2000000, 500000, 10, apr=0)]
    e = est(ds, [dict(pago_mes('x1', 'o', HOY, 1050000), pre=1)], payday=30, budget=1100000, lang=lang)
    e['planDone'] = False
    return e


# ---------------------------------------------------------------- medir una fila
# sel: la fila; st: dentro de ella, el texto chico; sa: el monto; sd: en las hojas, la columna derecha entera (el monto y el «✓» debajo, que queda en el
# renglón del texto). Las cajas son las de las LETRAS (Range), no las del elemento.
MEDIR = "(a)=>{" + JS_N + r"""
 const row=document.querySelector(a.sel);if(!row)return null;row.scrollIntoView({block:'center'});
 const sm=row.querySelector(a.st),am=row.querySelector(a.sa);if(!sm||!am)return {falta:{texto:!sm,monto:!am}};
 const cajas=e=>{const r=document.createRange();r.selectNodeContents(e);return [...r.getClientRects()].filter(q=>q.width>0&&q.height>0).map(q=>[q.left,q.top,q.right,q.bottom])};
 const R=e=>{const q=e.getBoundingClientRect();return [q.left,q.top,q.right,q.bottom]};
 const T=cajas(sm),A=cajas(am),q=getComputedStyle(sm),dr=a.sd?row.querySelector(a.sd):null,D=dr?cajas(dr):[];
 const tops=[];T.forEach(c=>{if(!tops.some(t=>Math.abs(t-c[1])<3))tops.push(c[1])});
 const sh=row.closest('#sheet');
 return {texto:n(sm.innerText),monto:n(am.innerText),T,A,D,fila:R(row),caja_texto:R(sm),renglones:tops.length,W:innerWidth,
   cortado:sm.scrollWidth>sm.clientWidth+1||q.textOverflow==='ellipsis'&&sm.scrollWidth>sm.clientWidth,
   se_ve:sm.checkVisibility()&&q.visibility!=='hidden'&&q.display!=='none'&&parseFloat(q.opacity)>0&&T.length>0,
   hoja:sh?R(sh):null,pagina_se_desliza:document.documentElement.scrollWidth>innerWidth+1,nombre:n((row.querySelector('span')||row).innerText).slice(0,60)};
}"""
FILAS = {   # dónde está cada fila de 6bt.2 (lo que ya existía en la v7.114)
    'mes': ('#sheet .mp-row[data-id="{id}"]', '.mp-l small', '.mp-r .amt', '.mp-r'),
    'hasta': ('#sheet .mp-row[data-id="{id}"]', '.mp-l small', '.mp-r .amt', '.mp-r'),
    'deudas': ('#view #splitCard .wz-row[data-id="{id}"]', 'small', 'strong', None),
    'arma': ('#view .wz-rows .wz-row[data-id="{id}"]', 'small', 'strong', None),
    'aque': ('#view .wz-rows .wz-row', 'small', 'strong', None),
}


async def medir(pg, fila, id=None):
    s, st, sa, sd = FILAS[fila]
    return await pg.evaluate(MEDIR, {'sel': s.replace('{id}', id or ''), 'st': st, 'sa': sa, 'sd': sd})


def se_tocan(a, b, h=0.5):
    return a[0] < b[2] - h and b[0] < a[2] - h and a[1] < b[3] - h and b[1] < a[3] - h


def revisar(R, m, espera, pre):
    """Lo que 6bt pide de UNA fila: el texto y las medidas. `pre` = el nombre de la fila en el JSON."""
    R[f'ok_{pre}_esta'] = bool(m) and 'falta' not in m
    if not R[f'ok_{pre}_esta']:
        R[f'info_{pre}'] = m
        return
    R[f'info_{pre}'] = {'dice': m['texto'], 'spec': espera, 'monto': m['monto'], 'nombre': m['nombre'], 'renglones': m['renglones'],
                        'texto_izq_der': [round(min(c[0] for c in m['T']), 1), round(max(c[2] for c in m['T']), 1)] if m['T'] else None,
                        'monto_izq_der': [round(min(c[0] for c in m['A']), 1), round(max(c[2] for c in m['A']), 1)] if m['A'] else None, 'ancho': m['W']}
    R[f'ok_{pre}_texto'] = m['texto'] == espera
    R[f'ok_{pre}_se_ve'] = m['se_ve'] and len(m['A']) > 0
    W = m['W']
    lim_d = min(W, m['hoja'][2] if m['hoja'] else W, m['fila'][2]) + 0.5
    lim_i = max(0, m['hoja'][0] if m['hoja'] else 0, m['fila'][0]) - 0.5
    R[f'ok_{pre}_texto_en_pantalla'] = all(c[0] >= lim_i and c[2] <= lim_d for c in m['T']) and not m['cortado']
    R[f'ok_{pre}_monto_en_pantalla'] = all(c[0] >= lim_i and c[2] <= lim_d for c in m['A'])
    R[f'ok_{pre}_no_tapa_el_monto'] = not any(se_tocan(t, a) for t in m['T'] for a in m['A'] + m['D'])
    R[f'ok_{pre}_dos_renglones_o_menos'] = 1 <= m['renglones'] <= 2
    R[f'ok_{pre}_pagina_no_se_desliza'] = not m['pagina_se_desliza']


# ---------------------------------------------------------------- llegar
async def a_paso5(pg, tope=10):
    """Armá tu plan hasta el paso 5 con toques: «Empezar», «Ya anoté todas», «Siguiente», «Por …». Devuelve 'aque' (la pregunta), 'lista' o None."""
    await pg.evaluate("()=>wizOpen()"); await esperar(pg, 700)
    for _ in range(tope):
        if await pg.locator('#view [data-action=wiz-pre]').count():
            return 'aque'
        if await pg.locator('#view [data-action=wiz-finish]').count():
            return 'lista'
        nx = pg.locator('#view [data-action=wiz-next], #view [data-action=wiz-choose]')
        if not await nx.count():
            return None
        await nx.first.click(); await esperar(pg, 700)
    return None


async def llegar(pg, fila, lang):
    """Abre la lista de `fila`. True si se llegó."""
    if fila == 'mes':
        return bool(await abrir_mes(pg))
    if fila == 'deudas':
        await cerrar_hoja(pg); await ir(pg, 'debts'); await esperar(pg, 500)
        return bool(await pg.locator('#view #splitCard').count())
    if fila == 'arma':
        return await a_paso5(pg) == 'lista'
    if fila == 'hasta':
        si = TXT[lang]['si'] or (await textos_app(pg, 'yp_yes'))[0]
        if not await tarjeta_espera(pg, 1500) or not await clic_tarjeta(pg, si):
            return False
        await esperar(pg, 400)
        return await hoja_abierta(pg)
    raise ValueError(fila)


# ---------------------------------------------------------------- casos
def caso_lista(fila, lang, W):
    """Una lista con las dos filas: la del adelanto (otro mes) y la del pago de hoy."""
    async def f(nueva):
        R = {}
        ctx, pg, errs = await abrir(nueva, tres(lang), HOY, W=W, H=TAM[W][1])
        try:
            R['ok_llega'] = await llegar(pg, fila, lang)
            if not R['ok_llega']:
                return R
            if fila in ('mes', 'hasta'):
                h = await hoja(pg)
                R['info_hoja'] = (h or {}).get('title')
                R['ok_fila_sin_pagar_dice_la_fecha_de_siempre'] = any(r['id'] == 'c' and not r['done'] and '25' in (r['sub'] or '') for r in (h or {}).get('rows', []))
            revisar(R, await medir(pg, fila, 'v'), ESPERA['otro'][lang], 'otro_mes')
            revisar(R, await medir(pg, fila, 'p'), ESPERA['hoy'][lang], 'este_mes')
            R['errores'] = sin_errores(errs)
        finally:
            await ctx.close()
        return R
    return f


def caso_aque(lang, W, forzado):
    async def f(nueva):
        R = {}
        ctx, pg, errs = await abrir(nueva, bienvenida_con_pago(lang), HOY, W=W, H=TAM[W][1])
        try:
            if forzado:    # ESTADO FORZADO (ver arriba): el pago ya cargado pasa a ser un adelanto del 15 nov que cuenta para diciembre; no se guarda
                await pg.evaluate("()=>{const p=S.payments.find(x=>x.id==='x1');p.date='2026-11-15';p.mes='2026-12'}")
            R['ok_sale_la_pregunta'] = await a_paso5(pg) == 'aque'
            if not R['ok_sale_la_pregunta']:
                R['info_pantalla'] = await pg.evaluate("()=>(document.querySelector('#view h1')||{}).innerText")
                return R
            tit = TXT[lang]['aque'] or (await textos_app(pg, 'f_extra_to'))[0]
            R['ok_titulo'] = K_limpio(await pg.locator('#view h1').first.inner_text()) == tit
            R['ok_una_fila'] = await pg.locator('#view .wz-rows .wz-row').count() == 1
            esp = ESPERA['otro' if forzado else 'hoy'][lang]
            revisar(R, await medir(pg, 'aque'), esp, 'pregunta')
            # contestar: el pago pasa a esa deuda; en la lista del paso 5 su fila dice lo mismo (6bt.2 punto 3)
            b = pg.locator('#view [data-action=wiz-pre]').first
            did = await b.get_attribute('data-id')
            await b.click(); await esperar(pg, 800)
            R['ok_llega_a_la_lista'] = bool(await pg.locator('#view [data-action=wiz-finish]').count())
            if R['ok_llega_a_la_lista']:
                revisar(R, await medir(pg, 'arma', did), esp, 'lista_despues')
            R['errores'] = sin_errores(errs)
        finally:
            await ctx.close()
        return R
    return f


def K_limpio(s):
    return ' '.join((s or '').replace(' ', ' ').replace(' ', ' ').split())


def caso_otro_dia(hoy, adelanto, mes, antes, clave, lang, W=390):
    """Otro año (enero) y «set.»: la hoja del mes y Deudas."""
    async def f(nueva):
        R = {}
        ctx, pg, errs = await abrir(nueva, tres(lang, hoy, adelanto, mes, antes, paga_hoy=False), hoy, W=W, H=TAM[W][1])
        try:
            for fila in ('mes', 'deudas'):
                R[f'ok_{fila}_llega'] = await llegar(pg, fila, lang)
                if R[f'ok_{fila}_llega']:
                    revisar(R, await medir(pg, fila, 'v'), ESPERA[clave][lang], fila)
            R['errores'] = sin_errores(errs)
        finally:
            await ctx.close()
        return R
    return f


CASOS = []
for _f in ('mes', 'deudas', 'arma', 'hasta'):
    for _l in ('es', 'en'):
        for _w in (320, 390, 440):
            CASOS.append((f'{_f}_{_l}_{_w}', caso_lista(_f, _l, _w)))
for _l in ('es', 'en'):
    for _w in (320, 390, 440):
        CASOS.append((f'aque_hoy_{_l}_{_w}', caso_aque(_l, _w, False)))
        CASOS.append((f'aque_otro_{_l}_{_w}', caso_aque(_l, _w, True)))
for _l in ('es', 'en'):
    CASOS.append((f'enero_{_l}', caso_otro_dia('2027-01-02', '2026-12-15', '2027-01', ('2026-12-05', '2026-12-10', '2026-12-25'), 'enero', _l)))
CASOS.append(('set_es', caso_otro_dia('2026-10-01', '2026-09-30', '2026-10', ('2026-09-05', '2026-09-10', '2026-09-25'), 'set', 'es')))

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'v1_pagado_mes'))
