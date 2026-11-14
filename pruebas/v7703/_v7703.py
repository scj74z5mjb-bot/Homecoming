"""_v7703.py · lo que comparten las pruebas de la v7.70.3, spec 6t.6 («Ya lo pagué» otra vez: la app pregunta). No es una prueba.

Regla 12: la escribió alguien que NO construye la v7.70.3, solo desde el texto de 6t.6 (y 6t.2 b / 6t.5 punto 5 para yrCubre, yrNextYear y
la gracia de 2 meses), sin ver el código ni la prueba de quien construye. De la app se usa solo lo que ya existía en la v7.70.2 para LLEGAR y
para LEER: la tarjeta «Gastos del año» de Tu plata y sus filas (data-action=yearly-view), la hoja del gasto (#sheet, #sheetBody, los botones
data-action=yearly-paid / yearly-unpaid), #shade, #toast, y el diccionario I18N para textos que 6t.6 dice que ya existen (yv_paid_toast,
yv_row_paid, yv_eb, yv_monthly). La pregunta nueva se busca POR SU TEXTO (el de 6t.6), no por clases ni ids: quien construye las elige.
Los ayudantes de pruebas/v7702/_v7702.py (estado de base, modelo de «Tu mes», lectura) se reusan tal cual.
"""
import copy, datetime, importlib.util, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7702'))
from _v7702 import (base, modelo_mes, leer_todo, textos, revisar_mes, fecha, money, jsround, anual_estado, abrir_gasto,  # noqa: E402,F401
                    hoja_apartar, cerrar_hoja, un_toque_al_fondo, hoja_abierta, tx_app, ir, guardado_js, guardado_todo_js, boton_de_hoja,
                    pregunta, tocar_texto_hoja, correr_casos, solo_este, esperar, anual, pago, deuda, num_de, a_num, leer_mes, pro, en_la_lista_anual, quin_nums)

_s = importlib.util.spec_from_file_location('t03_v7702', os.path.join(AQUI, '..', 'v7702', 't03-anio.py'))
t03 = importlib.util.module_from_spec(_s); _s.loader.exec_module(t03)

# ---------------------------------------------------------------- el ejemplo de 6t.6
MARCHAMO = {'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}         # sin pagar: ₡17,500 al mes, siempre
RITEVE = {'id': 'rv', 'name': 'Riteve', 'amount': 14500, 'month': 9}              # round(14,500 ÷ 12) = ₡1,208
RIT_PASO = dict(RITEVE, paid='2026-10-28')            # marcado el 28 oct 2026 con «El que pasó» (no guarda next): cubre 2026
RIT_PROX = dict(RITEVE, paid='2026-10-28', next=1)    # con «El próximo»: cubre 2027
LINEA_ES = 'Ya anotaste el de set. 2026 el 28 de octubre de 2026. ¿Es otro pago?'
SI_ES, NO_ES = 'Sí, es otro', 'No, es el mismo'
# Puesta al día (12 nov) · spec 6bh.5, v7.109 (K005, «el inglés de 6t.4 y 6t.6, menos traducido», Wilmer 6 nov 18:31:49Z: «si a los 9»): «`yv_again_q`
# «You already marked {month} {year} as paid on {date}. Is this a new payment?» · `yv_again_yes` «Yes, it's new» · `yv_again_no` «No, same one»».
# El español no cambia. Antes (6t.6): «You already logged the Sep 2026 one on … Is this another payment?», «Yes, it's another one», «No, it's the same one».
LINEA_EN = 'You already marked Sep 2026 as paid on October 28, 2026. Is this a new payment?'
SI_EN, NO_EN = "Yes, it's new", "No, same one"


def reloj(d):
    return d + 'T10:00:00-06:00'


def est_con(*ys, **k):
    """base() de v7702 (salario ₡900,000, lo básico ₡400,000, tres deudas, ₡100,000 al mes, ahorro ₡20,000 al mes, día de pago 30) con
    Marchamo y los gastos del año que se den."""
    return base(yearly=[dict(MARCHAMO)] + [copy.deepcopy(y) for y in ys], **k)


def cubre(y):
    """6t.5 punto 5, escrito aquí (no se llama a yrCubre): k = (mes(f) − M + 12) % 12; ciclo(f) = año(f) + (mes(f) > M ? 1 : 0);
    cubre = ciclo(f) − (1 ≤ k ≤ 2 y sin next ? 1 : 0)."""
    if not y.get('paid'):
        return None
    f = datetime.date.fromisoformat(y['paid'][:10]); M = int(y['month'])
    k = (f.month - M + 12) % 12
    return f.year + (1 if f.month > M else 0) - (1 if 1 <= k <= 2 and not y.get('next') else 0)


def anio_siguiente(y, hoy):
    """yrNextYear (6t.5 punto 5): el año del próximo mes de cobro, este año si mes(hoy) ≤ M."""
    return hoy.year if hoy.month <= int(y['month']) else hoy.year + 1


def en_gracia(y, hoy):
    return 1 <= (hoy.month - int(y['month']) + 12) % 12 <= 2


def modelo_pregunta(y, hoy):
    """6t.6 «Cuándo»: un gasto de cada año, no «Pagado ✓» (anual_estado None), fuera de la gracia y con cubre = Y − 1."""
    return (not y.get('once') and anual_estado(y, hoy) is None and not en_gracia(y, hoy) and cubre(y) is not None
            and cubre(y) == anio_siguiente(y, hoy) - 1)


# ---------------------------------------------------------------- leer la hoja
NORM = r"""const N=s=>String(s||'').replace(/[  ]/g,' ').replace(/[‘’]/g,"'").replace(/\s+/g,' ').trim();"""

HOJA_JS = r"""()=>{""" + NORM + r"""const sh=document.getElementById('sheet'),B=document.getElementById('sheetBody');
  if(!sh||!sh.classList.contains('open')||!B)return null;
  const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'&&+q.opacity>0};
  const css=e=>{const q=getComputedStyle(e);return {bg:q.backgroundColor,color:q.color,border:q.borderTopColor}};
  return {texto:N(B.textContent),visible:N(B.innerText),
    botones:[...B.querySelectorAll('button,[role=button]')].filter(vis).map(b=>({texto:N(b.textContent),action:b.getAttribute('data-action'),css:css(b)})),
    imgs:[...B.querySelectorAll('img')].filter(vis).map(i=>i.getAttribute('src')||''),
    ya_lo_pague:!!B.querySelector('[data-action=yearly-paid]'),todavia_no:!!B.querySelector('[data-action=yearly-unpaid]')}}"""


async def hoja(pg):
    return await pg.evaluate(HOJA_JS)


def norm(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ').replace('’', "'").replace('‘', "'")).strip()


def es_otra(h, linea=LINEA_ES, si=SI_ES, no=NO_ES):
    """¿La hoja abierta es la pregunta de 6t.6? Su línea (exacta, dentro del texto de la hoja) y los dos botones (texto exacto)."""
    if not h:
        return False
    bt = [b['texto'] for b in h['botones']]
    return linea in h['texto'] and si in bt and no in bt


def algo_de_otra(h):
    """¿Hay algo de la pregunta de 6t.6 en la hoja (en cualquiera de los dos idiomas)? Para los casos en que NO debe salir."""
    if not h:
        return False
    t = h['texto']
    return any(x in t for x in ('Ya anotaste', '¿Es otro pago?', 'already logged', 'Is this another payment', 'already marked', 'Is this a new payment',   # 6bh.5: el inglés nuevo (y el de antes)
                                SI_ES, NO_ES, SI_EN, NO_EN, "Yes, it's another one", "No, it's the same one"))


def es_cual(h):
    """La hoja «¿De cuál {mes} es este pago?» de 6t.2 b (la de la gracia)."""
    return bool(h) and '¿De cuál' in h['texto'] and 'es este pago?' in h['texto']


async def guardado(pg):
    return await pg.evaluate(guardado_todo_js())


async def vaciar_aviso(pg):
    await pg.evaluate("()=>{const e=document.getElementById('toast');if(e){e.textContent='';e.classList.remove('on')}}")


async def aviso(pg):
    return await pg.evaluate("()=>{const e=document.getElementById('toast');return e?String(e.textContent).replace(/\\s+/g,' ').trim():null}")


async def tocar_ya_lo_pague(pg, yid):
    """Con la hoja del gasto abierta, toca «Ya lo pagué» (data-action=yearly-paid). False si la hoja no lo ofrece."""
    b = pg.locator(f'#sheet [data-action=yearly-paid][data-id="{yid}"]')
    if not await b.count():
        return False
    await b.click(); await esperar(pg, 500)
    return True


async def tocar_boton(pg, texto):
    """Toca el botón de la hoja cuyo texto (normalizado) es exactamente `texto`. True si lo encontró."""
    ok = await pg.evaluate("""(T)=>{""" + NORM + """const B=document.getElementById('sheetBody');if(!B)return false;
      const c=[...B.querySelectorAll('button,[role=button]')].filter(b=>N(b.textContent)===T&&b.getBoundingClientRect().width>0);
      if(!c.length)return false;c[0].setAttribute('data-v7703','1');return true}""", texto)
    if ok:
        await pg.click('[data-v7703="1"]')
        await pg.evaluate("()=>document.querySelectorAll('[data-v7703]').forEach(e=>e.removeAttribute('data-v7703'))")
        await esperar(pg, 500)
    return ok


async def fondo_suave(pg):
    """El fondo de un botón «suave» de hoy (class="btn wide soft", el de «Todavía no lo pagué»), medido con un botón de prueba puesto un
    momento en la hoja abierta y quitado enseguida."""
    return await pg.evaluate("""()=>{const B=document.getElementById('sheetBody');if(!B)return null;const b=document.createElement('button');
      b.className='btn wide soft';b.textContent='x';B.appendChild(b);const c=getComputedStyle(b).backgroundColor;b.remove();return c}""")


async def revisar_cuenta(R, k, pg, est, hoy, TX):
    """Lo que dice la cuenta con el estado `est` (el modelo de v7702, desde 6t.2 y 6t.5 punto 5): «Tu mes», lo que te queda, arriba, Hoy,
    la cajita «Gastos del año» y la lista. Termina en Tu plata sin hoja abierta."""
    await cerrar_hoja(pg)
    t03.HOY = hoy
    L = await leer_todo(pg)
    M = modelo_mes(est, hoy)
    revisar_mes(R, k, L, M, TX)
    await t03.revisar_filas_anio(R, k, pg, L, est, TX)
    R[f'info_{k}_cajita_gastos_del_anio'] = (L.get('anual') or {}).get('caj')
    return M, L


async def un_toque(pg):
    """UN toque al fondo (un_toque_al_fondo de v7702), solo si hay una hoja abierta: sin hoja, el fondo no se puede tocar y no hace falta."""
    if await hoja_abierta(pg):
        await un_toque_al_fondo(pg)


# ================================================================ 6t.7 · una deuda que termina este mes con menos de su parte (t07 a t17)
# Escrito desde el texto de 6t.7 (con «Revisión 3», sus puntos 1 a 6) y 6t.5 puntos 1 y 2, sin ver el código ni la prueba de quien construye.
# Los estados y los números esperados son los de Revisión 3 (/mnt/project-files/revision/v770-revision-6t7-2026-10-28.md y sus sondas
# v770-pruebas/6t/r3/sonda_6t7.py y sonda_6t7_b.py, con sus salidas v0 = v7.70.2 y v2/v3 = la regla puesta a mano); cada caso dice de dónde
# sale cada número. El modelo (modelo_67) es el de v7702 (modelo_mes) más la regla de 6t.7, escrito aquí: no llama a monthParts ni a
# monthPayments para saber qué esperar (solo para info_ y para controles del escenario).
import math as _math

RELOJ67 = '2026-10-02T10:00:00-06:00'      # el de Revisión 3 (las sondas usan v764/_v764.RELOJ, 2 oct 2026, 10:00 de Costa Rica)
HOY67 = datetime.date(2026, 10, 2)
NOV2 = '2026-11-02T10:00:00-06:00'         # «el mes siguiente» de Revisión 3 (d)
OCT1 = '2026-10-01'
# Las partes del plan de octubre en X29 (bola de nieve, ₡100,000 al mes): Visa, saldo de inicio ₡1,000 (₡0 + el capital de su pago) más el
# interés estimado 1,000 × 40 % ÷ 12 = 33.33 → ₡1,033 (spec 6t.7 «Hoy»: «el plan le pone a Visa su saldo más un interés estimado (₡1,033)»);
# Préstamo, su cuota ₡40,000; Tarjeta BAC, lo que queda: 100,000 − 40,000 − 1,033 = ₡58,967 (los números de X29 en v765/t65-p26.py).
PARTES_X29 = {'a': 58967, 'b': 40000, 'c': 1033}
Q_A = 450000                                # «Por quincena», la primera: ₡450,000 (Revisión 3, quincena_visa10_prestamo20)


def x29(**k):
    """X29 (v765/t65-p26.py, «visa_en_0_pagada_corta»; Revisión 3, base_x29): base() de v7702 (= v764 EST con swHint) con Visa en ₡0 y tres
    pagos del 1 de octubre: Tarjeta BAC ₡58,967, Préstamo ₡40,000, Visa ₡1,000 (sin interés anotado). Lo pagado: ₡99,967 de ₡100,000."""
    e = base(**k)
    for d in e['debts']:
        if d['id'] == 'c':
            d['balance'] = 0
    e['payments'] += [pago('q1', 'a', OCT1, 58967), pago('q2', 'b', OCT1, 40000), pago('q3', 'c', OCT1, 1000)]
    return e


def sin_pago(e, *ids):
    e = copy.deepcopy(e)
    e['payments'] = [p for p in e['payments'] if p['id'] not in ids]
    return e


def con_deuda(e, did, **k):
    e = copy.deepcopy(e)
    for d in e['debts']:
        if d['id'] == did:
            d.update(k)
    return e


def con_quincena(e, a=Q_A):
    """El PRO con «Por quincena» (la forma de Revisión 3, con_pro, y de v7702/t12 i)."""
    e = copy.deepcopy(e)
    e['pro'] = {'on': True, 'g': [], 'q': {'on': True, 'a': a}}
    return e


def _filas_deudas(P, D, todas):
    """6t.1 para «Tus deudas» con deudas con saldo (la misma rama de modelo_mes de v7702), con el D que se le dé (D' de 6t.5 y 6t.7)."""
    if P == 0:
        return [('mn_o_debts', 'mp_to_pay', -D, False)]
    if todas:
        return [('mn_o_debts', 'mn_o_debts_done', -D, True)]
    if P >= D:
        return [('mn_o_debts', '*', -D, None)]
    p = jsround(min(P, D))
    return [('mn_o_debts', 'yv_row_paid', -p, True), ('mn_o_debts', 'mp_to_pay', -(D - p), False)]


def modelo_67(est, hoy, partes, todas_pagadas=False, umbral='0.005'):
    """modelo_mes de v7702 (6t.1, 6t.2, 6t.5 con la marca all: 1) más 6t.7: una deuda que está en ₡0 con pagos regulares (sin «extra») de este
    mes cuenta como marcada «Sí, era todo», sin guardar nada: resto = round(parte − lo pagado este mes), y solo si es ₡1 o más (Revisión 3,
    punto 1); D' = D − Σ restos (los de la marca y los de 6t.7). Una deuda quitada no está en est['debts'] y no resta (6t.7 punto 5).
    «En ₡0» es saldo ≤ ₡0.005 (umbral '0.005', lo aprobado) o saldo < ₡1 (umbral '1', 6t.7 punto 6, la pregunta a Wilmer).
    partes: {id: su parte del plan del mes}, escrita a mano en cada caso. todas_pagadas: debtsDone (6t.5 punto 1), lo sabe el caso."""
    M = modelo_mes(est, hoy, todas_pagadas=todas_pagadas, partes=partes)
    hoy_s = hoy.isoformat(); mes1 = hoy_s[:8] + '01'
    terminada = (lambda b: b <= .005) if umbral == '0.005' else (lambda b: b < 1)
    r67 = {}
    for d in est['debts']:
        mias = [p for p in est['payments'] if p['debt'] == d['id'] and not p.get('extra') and mes1 <= p['date'] <= hoy_s]
        if not mias or not terminada(d['balance']) or d['id'] in M['restos']:
            continue
        r = jsround(partes[d['id']] - sum(p['total'] for p in mias))
        if r >= 1:
            r67[d['id']] = r
    M = dict(M)
    M['restos67'] = r67
    if r67 and M['live']:
        extra = sum(r67.values())
        M['D'] -= extra; M['deuda'] -= extra; M['queda'] += extra
        F = [f for f in M['filas'] if f[0] != 'mn_o_debts']
        i = next(i for i, f in enumerate(M['filas']) if f[0] == 'mn_o_debts')
        M['filas'] = F[:i] + _filas_deudas(M['P'], M['D'], todas_pagadas) + F[i:]
    return M


# ---------------------------------------------------------------- leer lo que ve la persona
async def leer_recibo(pg):
    """La hoja «Por día» (la cajita #mnDay de Tu plata; sin el PRO): sus filas [etiqueta, monto]. Es lo que queda del «recibo» (6t.1: el recibo
    de «Hasta que te paguen» ya no existe desde la v7.57; Revisión 3 dice «Hoy, el recibo y "Por día"»). None si no está."""
    await cerrar_hoja(pg)
    await ir(pg, 'savings')
    if not await pg.locator('#mnDay').count():
        return None
    await pg.locator('#mnDay').scroll_into_view_if_needed(); await pg.click('#mnDay'); await esperar(pg, 500)
    filas = await pg.evaluate(r"""()=>{const N=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
      return [...document.querySelectorAll('#sheet.open .runway')].map(r=>[N((r.querySelector('span')||{}).textContent),N((r.querySelector('strong')||{}).textContent)])}""")
    await cerrar_hoja(pg)
    return filas


def revisar_recibo(R, k, filas, M, TX):
    """La primera fila de «Por día» es «Lo que te queda» con el número del modelo; la segunda, ese número ÷ los días del período, para abajo."""
    R[f'info_{k}_recibo'] = filas
    ok = bool(filas) and len(filas) >= 2 and filas[0] == [TX['mn_left_eb'], money(M['queda'], M['cur'])]
    if ok:
        n = re.search(r'(\d+)', filas[1][0])
        ok = bool(n) and a_num(filas[1][1]) == _math.floor(M['queda'] / int(n.group(1)))
    R[f'ok_{k}_recibo_igual'] = ok


async def leer_pagos(pg):
    """«Pagos de este mes» (Hoy → data-action=month): cada fila {id, texto, monto, hecha}. Cierra la hoja al final."""
    await cerrar_hoja(pg)
    await ir(pg, 'today')
    ok = await pg.evaluate("()=>{const b=document.querySelector('#view [data-action=month]');if(!b)return false;b.click();return true}")
    await esperar(pg, 500)
    if not ok:
        return None
    filas = await pg.evaluate(r"""()=>{const N=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
      return [...document.querySelectorAll('#sheet.open #payList .mp-row')].map(r=>({id:r.dataset.id,texto:N(r.innerText),monto:N((r.querySelector('.mp-r .amt')||{}).textContent),
        chica:N((r.querySelector('.mp-r small')||{}).textContent),hecha:r.classList.contains('done')}))}""")
    await cerrar_hoja(pg)
    return filas


async def leer_quincena(pg):
    """Con el PRO y «Por quincena»: las cajitas «Primera» y «Segunda» de Tu plata (#pfQ1, #pfQ2) y la hoja que abren («Entra», «Sale»,
    «Queda» de cada mitad, por su texto en el diccionario: pp_in, pp_out, pp_rest)."""
    await cerrar_hoja(pg)
    await ir(pg, 'savings')
    caj = await quin_nums(pg)   # v7.95 · spec 6an: las dos quincenas, de la hoja de la quincena (antes #pfQ1 y #pfQ2)
    hoja_ = None
    if await pg.locator('#pfQNow').count():   # v7.95 · spec 6an: la cajita de hoy abre la hoja con las dos cajas
        await pg.locator('#pfQNow').scroll_into_view_if_needed(); await pg.click('#pfQNow'); await esperar(pg, 500)
        lab = {k: await tx_app(pg, k) for k in ('pp_in', 'pp_out', 'pp_rest')}
        hoja_ = await pg.evaluate(r"""(L)=>{const N=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
          return [1,2].map(k=>{const b=document.getElementById('pfQB'+k);if(!b)return null;const o={};
            for(const r of b.querySelectorAll('.runway')){const s=N((r.querySelector('span')||{}).textContent),v=N((r.querySelector('strong')||{}).textContent);
              for(const [x,l] of Object.entries(L))if(s===l)o[x]=v;}return o})}""", lab)
        await cerrar_hoja(pg)
    return caj, hoja_


TERMINAS_RE = re.compile(r'Terminás todo en unos (\d+) meses')
MAS_RE = re.compile(r'Lo de más va a ([^.]+)\.')


async def leer_plan(pg):
    """Deudas, «Tu plan»: el número de «Terminás todo en unos {n} meses.» y a quién va «Lo de más va a {nombre}.» (español)."""
    await cerrar_hoja(pg)
    await ir(pg, 'debts')
    t = await pg.evaluate("()=>String(document.getElementById('view').innerText).replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ')")
    m, a = TERMINAS_RE.search(t), MAS_RE.search(t)
    return {'meses': int(m.group(1)) if m else None, 'mas_a': a.group(1).strip() if a else None}


async def revisar_67(R, k, pg, est, hoy, partes, todas=False, umbral='0.005', recibo=True):
    """«Tu mes», lo que te queda, el número de arriba, Hoy (revisar_mes de v7702) y la hoja «Por día» contra modelo_67. Devuelve (M, L)."""
    await cerrar_hoja(pg)
    TX = await textos(pg)
    L = await leer_todo(pg)
    M = modelo_67(est, hoy, partes, todas, umbral)
    revisar_mes(R, k, L, M, TX)
    if recibo:
        revisar_recibo(R, k, await leer_recibo(pg), M, TX)
    return M, L


def filas_deudas_vistas(L, TX):
    """Las filas «Tus deudas» de «Tu mes» como se ven: [(línea, monto, ok)]."""
    return [(f['linea'], f['monto'], f['ok']) for f in ((L or {}).get('mes') or {}).get('filas', []) if f['titulo'] == TX['mn_o_debts']]


# ---------------------------------------------------------------- «Ya pagué» con la hoja de verdad
_PAGAR_LEE = r"""()=>{const N=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();const sh=document.getElementById('sheet');
  if(!sh||!sh.classList.contains('open'))return null;const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'};
  const pc=document.querySelector('#sheet [data-action=pay-confirm]');
  return {texto:N(sh.innerText),botones:[...sh.querySelectorAll('button,[role=button]')].filter(vis).map(b=>N(b.textContent)),form:!!pc&&vis(pc)}}"""


async def pagar67(pg, did, monto, interes=None):
    """«Ya pagué» de la deuda `did`, como una persona: desde la tarjeta de Hoy si es la que sigue; si no, desde «Pagos de este mes» (elige la
    fila y toca «Ya pagué»). Escribe el total; con `interes`, abre «Cambiar intereses o fecha» y escribe «Intereses incluidos» (el banco no
    cobró interés: así la deuda queda en el saldo exacto, como en Revisión 3). Toca «Anotar el pago». Devuelve lo que dice la hoja después
    (None si se cerró) o {'error': …}."""
    await cerrar_hoja(pg)
    await ir(pg, 'today')
    directo = await pg.evaluate("(id)=>{const b=document.querySelector('#view .focus-card [data-action=pay][data-id=\"'+id+'\"]');if(!b)return false;b.click();return true}", did)
    ok = directo or await pg.evaluate("()=>{const b=document.querySelector('#view [data-action=month]');if(!b)return false;b.click();return true}")
    await esperar(pg, 500)
    if ok and not directo:
        await pg.evaluate("(id)=>{const b=document.querySelector('#sheet [data-action=mp-pick][data-id=\"'+id+'\"]');if(b)b.click()}", did)
        await esperar(pg, 350)
        ok = await pg.evaluate("(id)=>{const b=document.querySelector('#sheet [data-action=pay][data-id=\"'+id+'\"]');if(!b)return false;b.click();return true}", did)
    if not ok:
        return {'error': 'sin botón de pago'}
    await esperar(pg, 500)
    if not await pg.locator('#pTotal').count():
        return {'error': 'sin hoja de pago'}
    await pg.fill('#pTotal', str(monto))
    await esperar(pg, 150)
    if interes is not None:
        if not await pg.locator('#pInt').is_visible():
            await pg.click('#sheet details.yp-more > summary'); await esperar(pg, 300)
        if not await pg.locator('#pInt').count():
            return {'error': 'sin campo de intereses'}
        await pg.fill('#pInt', str(interes)); await esperar(pg, 150)
    await pg.evaluate("()=>{const e=document.getElementById('toast');if(e)e.textContent=''}")
    await pg.click('#sheet [data-action=pay-confirm]')
    await esperar(pg, 900)
    return await pg.evaluate(_PAGAR_LEE)


def pregunta_pagaste(h):
    """¿La hoja abierta es «¿Pagaste todo lo de {nombre} este mes?» (6t.4, texto aprobado)?"""
    return bool(h) and 'error' not in h and '¿Pagaste todo' in (h.get('texto') or '')


async def tocar_en_hoja(pg, texto):
    """Toca el botón de la hoja que contiene `texto` (el más chico). True si lo encontró."""
    ok = await pg.evaluate("""(T)=>{const N=s=>String(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();const sh=document.getElementById('sheet');if(!sh)return false;
      const c=[...sh.querySelectorAll('button,[role=button]')].filter(b=>N(b.textContent).includes(T)&&b.getBoundingClientRect().width>0);
      const m=c.filter(b=>!c.some(o=>o!==b&&b.contains(o)));if(!m.length)return false;m[0].setAttribute('data-v7703c','1');return true}""", texto)
    if ok:
        await pg.click('[data-v7703c="1"]')
        await pg.evaluate("()=>document.querySelectorAll('[data-v7703c]').forEach(e=>e.removeAttribute('data-v7703c'))")
        await esperar(pg, 900)
    return ok


def lo_guardado(g):
    """Lo que importa de lo guardado para «vuelve exacto»: las deudas, los pagos, el ahorro, los gastos del año y el pago al mes."""
    g = g or {}
    return {k: g.get(k) for k in ('debts', 'payments', 'fund', 'yearly', 'budget', 'method', 'salary', 'essentials', 'payday')}
