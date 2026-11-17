"""_v766.py · lo que comparten las pruebas de la v7.66 «Tu mes» (spec «6o, v7.66 · Tu mes»). No es una prueba.

Se apoya en v765/_v765.py y v764/_v764.py (Playwright, reloj fijo, el estado escrito a mano y puesto en localStorage desde una página del mismo
origen que no es la app, un JSON por caso, claves «ok_*» que deben ser verdaderas, «ok_control_*» que demuestran que el caso mide algo, «info_*»
que solo se leen, «errores*» vacíos, assert al final).

Ojo (regla 12): estas pruebas las escribió el mismo que construye la v7.66 (no había otro agente a mano en esta sesión para escribirlas).
Para que puedan fallar de verdad:
  - los números esperados salen de los modelos de abajo, escritos desde el spec 6o y las fórmulas del borrador de convenciones (versión 5,
    275765a), con el estado crudo; nunca de la pantalla ni del JS de la app;
  - los textos esperados se copian aquí del spec (6o.7 y la tabla de U6); la prueba no los toma del diccionario de la app;
  - las pantallas se buscan por el texto que se ve (rótulos del spec), no por ids nuevos;
  - cada prueba se vio fallar con la v7.65 (015aad1) y con sus mutantes (mutantes.py, K6 del borrador).
"""
import datetime, json, math, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v765'))
sys.path.insert(0, os.path.join(AQUI, '..', 'v764'))
from _v765 import limpio, diccionario, RENGLONES_JS  # noqa: E402,F401
from _v764 import (correr_casos, solo_este, js, t, a_pestana, abrir_ajustes, texto_hoja, titulo_hoja, tocar_marcado, tocar_texto, cargar_ejemplo,  # noqa: E402,F401
                   EST, EST_PAGOS, estado, deuda, pago, esperar, cerrar_hoja, ir, ANCHOS, RELOJ, CAJITA_JS, estado_app, abierta, confirmacion_abierta,
                   marcar, numero, BASE, APP, KEY_POR_DEFECTO, cerrar_recorrido)

# ---------------------------------------------------------------- textos del spec 6o.7 y de U6, tal cual
TX = {
    'es': {'day_eb': 'Por día', 'day_sub': 'repartido en todo el mes', 'day_about': 'unos {amount}', 'day_days': 'Entre {n} días, de un pago al siguiente',
           'day_per': '{amount} por día', 'day_round': 'Redondeado',
           'day_close': 'Es un reparto parejo, no lo que tenés hoy. Si un día gastás más, a los otros les toca menos.',
           'ct_mn1_b': 'Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por día. Tu ahorro de emergencia está en Progreso.',   # v7.66.1 · spec 6p.6; v7.83.1 · spec 6z.3: «está en Progreso.»
           'ct_mn1n_b': 'Anotá lo básico y te decimos cuánto te queda del mes y por día. Tu ahorro de emergencia está en Progreso.',   # v7.66.1 · spec 6p.6; v7.83.1 · spec 6z.3: «está en Progreso.»
           'ing_month': 'Cada mes', 'ing_agui': 'Aguinaldo', 'ing_agui_when': 'llega en diciembre', 'ing_quin': 'Si te pagan por quincena, sumá las dos.',
           'ing_sug_h': 'Con tu aguinaldo, te sugiero', 'ing_sug_fund': 'A tu ahorro', 'ing_sug_debt': 'A {name}', 'ing_sug_you': 'Para vos',
           'f_salary': 'Lo que te llega al mes', 'f_payday': 'Día de pago', 'agui_amount': 'Monto del aguinaldo', 'r_change': 'Cambiar', 'save': 'Guardar',
           'eb_until': 'Hasta tu día de pago', 'mn_left_eb': 'Lo que te queda', 'brk_income': 'Te llega al mes', 'set_leave_q': '¿Salir sin guardar?',
           'f_hours_w': 'Horas que trabajás a la semana'},
    'en': {'day_eb': 'Per day', 'day_sub': 'spread over the whole month', 'day_about': 'about {amount}', 'day_days': 'Over {n} days, payday to payday',
           'day_per': '{amount} a day', 'day_round': 'Rounded',
           'day_close': 'This is an even split, not what you have today. If you spend more one day, the others get less.',
           'ct_mn1_b': 'It is what is left of the month for what is not in your essentials, and how much that is per day. Your emergency savings are in Progress.',   # v7.83.1 · spec 6z.3 (tarjeta de Wilmer 31 oct 01:49:09Z): «está en Progreso.»
           'ct_mn1n_b': 'Add your essentials and we will tell you what is left of the month and per day. Your emergency savings are in Progress.',   # v7.66.1 · spec 6p.6; v7.83.1 · spec 6z.3: «está en Progreso.»
           'ing_month': 'Each month', 'ing_agui': 'Aguinaldo', 'ing_agui_when': 'arrives in December', 'ing_quin': 'If you are paid twice a month, add both.',
           'ing_sug_h': 'With your aguinaldo, I suggest', 'ing_sug_fund': 'To your savings', 'ing_sug_debt': 'To {name}', 'ing_sug_you': 'For you',
           'f_salary': 'Money in each month', 'f_payday': 'Payday', 'agui_amount': 'Aguinaldo amount', 'r_change': 'Change', 'save': 'Save',
           'eb_until': 'Until payday', 'mn_left_eb': 'What you have left', 'brk_income': 'Monthly income', 'set_leave_q': 'Leave without saving?',
           'f_hours_w': 'Hours you work a week'},
}
# U6, tabla «Textos» (sin ob_h_note_d1 ni ob_h_note_dn: C29). «No sé» / «I don't know» con espacio duro (U+00A0).
NB = ' '
U6 = {
    'es': {'ob_h_q': '¿Cómo es tu semana de trabajo?', 'ob_h_lead': 'Tocá la que más se parezca a la tuya. Con eso medimos tu deuda en horas de tu vida.',
           'ob_h_c20': '5 días de 4 horas', 'ob_h_c40': '5 días de 8 horas', 'ob_h_c48': '6 días de 8 horas', 'ob_h_c60': '6 días de 10 horas',
           'ob_h_other': 'Otro número', 'ob_h_note': 'Un número aproximado sirve. Si trabajás por día, sumá todos tus días: 6 días de 9 horas son 54.',
           'ob_h_pick': f'Tocá la que más se parezca, o «No{NB}sé».', 'ob_h_label': 'Horas a la semana', 'ob_h_skip': f'No{NB}sé',
           'ob_h_err': f'Poné un número entre 1 y 112, o tocá «No{NB}sé».',
           'ob_reveal_hint_h': 'Arrancamos con un solo total, una tasa de 20% al año y 40 horas a la semana. En Deudas podés separar cada deuda con su tasa real, y en Ajustes, lo básico y tus horas.',
           'f_hours_w': 'Horas que trabajás a la semana',
           'ob_warn_pay': 'Pagás más de lo que te llega. Si está bien, tocá «Siguiente» otra vez.',
           'ob_warn_low': 'Con lo que te llega, salen {hourly} por hora de trabajo. Si está bien, tocá otra vez el mismo botón.',
           'tip11': 'Un mes de trabajo de 40 horas por semana tiene unas 173 horas. La app usa las tuyas para medir tu deuda.'},
    'en': {'ob_h_q': 'What is your work week like?', 'ob_h_lead': 'Tap the one that looks most like yours. We use this to measure your debt in hours of your life.',
           'ob_h_c20': '5 days of 4 hours', 'ob_h_c40': '5 days of 8 hours', 'ob_h_c48': '6 days of 8 hours', 'ob_h_c60': '6 days of 10 hours',
           'ob_h_other': 'Another number', 'ob_h_note': 'A rough number works. If you work by the day, add up all your days: 6 days of 9 hours make 54.',
           'ob_h_pick': f'Tap the one that fits best, or “I{NB}don\'t{NB}know”.', 'ob_h_label': 'Hours a week', 'ob_h_skip': f'I{NB}don\'t{NB}know',
           'ob_h_err': f'Enter a number between 1 and 112, or tap “I{NB}don\'t{NB}know”.',
           'ob_reveal_hint_h': 'We start with one total, a 20% yearly rate and 40 hours a week. In Debts you can split each debt with its real rate, and in Settings, your essentials and your hours.',
           'f_hours_w': 'Hours you work a week',
           'ob_warn_pay': 'You pay more than what reaches you. If it is right, tap “Next” again.',
           'ob_warn_low': 'With what reaches you, that comes to {hourly} per hour of work. If it is right, tap the same button again.',
           'tip11': 'A month of 40-hour weeks has about 173 hours of work. The app uses yours to measure your debt.'},
}
# 6o.7 «Se borran»
BORRADAS = ['mn_week', 'mn_o_rest', 'sal_hint', 'agui_plan', 'agui_sub', 'agui_t', 'f_hours']


def tx(lang, k, **v):
    s = TX[lang][k] if k in TX[lang] else U6[lang][k]
    for a, b in v.items():
        s = s.replace('{' + a + '}', str(b))
    return s


def plano(s):
    """Un texto como lo devuelve texto_hoja: espacios duros como espacios."""
    return (s or '').replace(' ', ' ').replace(' ', ' ')


# ---------------------------------------------------------------- modelos (desde el spec 6o y el borrador; no desde el código)
def rnd(x):
    """Math.round de JS: medio sube (también en negativos: −2,5 → −2). Sin sumar 0,5 al número: cerca de 2^53, x + 0,5 ya se redondea solo
    (8,999,999,999,999,999 + 0,5 da 9e15) y el modelo se equivocaba donde JS no (caso «enorme» de t66-dia)."""
    f = math.floor(x)
    return int(f) + 1 if x - f >= 0.5 else int(f)


def money(n, cur='₡'):
    r = rnd(n)
    return cur + f'{r:,}'


def ultimo(y, m):
    return (datetime.date(y + (m == 12), m % 12 + 1, 1) - datetime.timedelta(days=1)).day


def periodo(hoy, P):
    """El período (spec 6o, «Lo que no cambia»; borrador §0): del último día de pago, incluido, al siguiente. Un día que el mes no tiene pasa al
    último del mes. Devuelve (último, siguiente, días)."""
    P = max(1, min(31, int(P or 1)))
    mk = lambda y, m: datetime.date(y + (m - 1) // 12, (m - 1) % 12 + 1, min(P, ultimo(y + (m - 1) // 12, (m - 1) % 12 + 1)))
    last = mk(hoy.year, hoy.month)
    if last > hoy:
        last = mk(hoy.year, hoy.month - 1)
    nxt = mk(last.year, last.month + 1)
    return last, nxt, (nxt - last).days


def pagado_periodo(est, hoy):
    """Lo pagado desde el último día de pago (sin deudas con saldo). v7.109 · spec 6bh.2 (K065, «T»): «lo pagado desde el último día de pago (`paid`,
    sin deudas con saldo): pagos con fecha del mes de hoy, aunque sea después de hoy»; «un pago con fecha de un mes que todavía no empieza no cuenta
    en el mes de hoy en ninguna pantalla». Antes: solo hasta hoy."""
    last, _, _ = periodo(hoy, est['payday'])
    a, b, ym = last.isoformat(), hoy.isoformat(), hoy.isoformat()[:7]
    return rnd(sum(p['total'] for p in est['payments'] if not p.get('extra') and a <= p['date'] and (p['date'] <= b or p['date'][:7] == ym)))


def libre(est, hoy, filas=None):
    """«Lo que te queda» (6l R): cada parte redondeada; la de deudas es el pago al mes con deudas con saldo, o lo pagado en el período sin ellas.
    v7.82.1 · spec 6y.1 (K003 A): con deudas con saldo, la parte de deudas es la suma de las filas de «Pagos de este mes» (Σ plan redondeada,
    menos lo no pagado de las filas con «all»). `filas` = (Σ plan, Σ rest) leídas de esas filas en la página; esa regla la prueba v7821/k003
    contra un modelo propio. Sin `filas`, el pago al mes (la regla de antes de la v7.82.1)."""
    vivas = any(d['balance'] > .005 for d in est['debts'])
    deudas = ((rnd(filas[0]) - filas[1]) if filas is not None else rnd(est['budget'])) if vivas else pagado_periodo(est, hoy)
    yr = sum(0 if (y.get('once') and y.get('paid')) else rnd(y['amount'] / 12) for y in est.get('yearly', []))
    return rnd(est['salary']) - rnd(est['essentials']) - deudas - rnd(est['fund'].get('monthly', 0)) - yr


def por_dia(est, hoy, filas=None):
    """6o.1 a (N1) y c (C4): (lo que te queda, días del período, la división de la hoja, la cajita). Con aritmética entera (exacta)."""
    free = libre(est, hoy, filas)
    _, _, d = periodo(hoy, est['payday'])
    st = 100 if est.get('cur', '₡') == '₡' else 1
    if free <= 0:
        return free, d, 0, 0
    return free, d, free // d, (free // d) // st * st


def sugerencia(ag, ess, ahorro_hoy, saldo_meta, falta=None):
    """6o.2 c, C15 (orden «primero»): (ahorro, deuda, para vos), con A = round(aguinaldo). saldo_meta None: sin deuda.
    falta (6bn.7, «restando»): lo que le queda a la deuda después de su fila del mes; None: sin tope (como antes de la v7.114)."""
    A = rnd(ag)
    ah = rnd(min(max(0, 3 * ess - ahorro_hoy), rnd(A * 0.5)))
    resto = A - ah
    de = min(rnd(saldo_meta), rnd(resto * 0.7), *([] if falta is None else [falta])) if saldo_meta is not None else 0
    return ah, de, resto - de


def horas_mes(h):
    """U6 cálculo 4 (C26): S.hours = round(h × 52 ÷ 12), con h ya redondeado."""
    return rnd(rnd(h) * 52 / 12)


def horas_semana(hm):
    """U6, Ajustes: lo que se muestra, round(S.hours × 12 ÷ 52)."""
    return rnd(hm * 12 / 52)


def dia_txt(d, lang):
    if lang == 'es':
        return str(d)
    suf = 'th' if 10 <= d % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(d % 10, 'th')
    return f'{d}{suf}'


# ---------------------------------------------------------------- abrir rápido (el mismo camino que con_estado, con menos espera)
async def poner(pg, est, espera=450):
    """Escribe el estado desde una página del mismo origen que no es la app y abre la app; espera a que #view tenga algo."""
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(est)])
    await pg.goto(APP)
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, espera)
    await cerrar_recorrido(pg)


# la cajita de Tu plata o de Hoy por su rótulo (cajitaDe de _v764, en #view)
async def cajita(pg, rotulo):
    return await pg.evaluate(js(CAJITA_JS + "return cajitaDe(arg)"), rotulo)


async def tocar_cajita_txt(pg, rotulo, espera=600):
    return await tocar_marcado(pg, CAJITA_JS + "const els=busca(view(),arg,'empieza');for(const e of els){const x=botonDe(e);if(x)return x}return null", rotulo, espera)


async def ancho_tarjeta(pg, rotulo):
    """El ancho de la tarjeta que tiene ese rótulo (por ejemplo «Tu mes»): para saber si una cajita va «sola y ancha»."""
    return await pg.evaluate(js("const L=busca(view(),arg,'empieza');for(const e of L){const c=tarjetaDe(e);if(c)return c.getBoundingClientRect().width}return null"), rotulo)


def fecha(s):
    return datetime.date.fromisoformat(s)


def reloj_de(d):
    return f'{d.isoformat()}T10:00:00-06:00'


# ---------------------------------------------------------------- las cajitas de una hoja abierta, por su rótulo
# La cajita: el antepasado más cercano del rótulo (dentro de #sheet) con fondo o borde y esquinas de 6 px o más, más angosto que la hoja.
HOJA_CAJ_JS = r"""
const hoja=()=>document.getElementById('sheet');
const cajaDe=(e)=>{const H=hoja().getBoundingClientRect().width;for(let x=e;x&&x!==hoja();x=x.parentElement){const q=getComputedStyle(x);
  if((conFondo(x)||conBorde(x))&&parseFloat(q.borderTopLeftRadius)>=6&&x.getBoundingClientRect().width<H-8)return x}return null};
const hojaCaj=(L)=>{for(const e of busca(hoja(),L,'empieza')){const c=cajaDe(e);if(c){const r=c.getBoundingClientRect();return {texto:n(c.innerText),rect:R(c),
  boton:!!c.closest('button')||c.tagName==='BUTTON'}}}return null};
"""


async def caj_hoja(pg, rotulos):
    """{rótulo: {texto, rect, boton} o None} para las cajitas de la hoja abierta."""
    return await pg.evaluate(js(HOJA_CAJ_JS + "const o={};for(const L of arg)o[L]=hojaCaj(L);return o"), list(rotulos))


async def fila_hoja(pg, rotulos):
    """{rótulo: {texto, rect, boton} o None} para las filas (#sheet .runway) de la hoja abierta: la que empieza por el rótulo. v7.101 · spec 6ba.9 1 d: «Lo que te llega» pasa de cajitas a filas (rótulo a la izquierda, su línea chica debajo y el número a la derecha); `texto` es el texto de la fila ya sin espacios dobles, como el de caj_hoja."""
    return await pg.evaluate(js("""const o={};for(const L of arg){o[L]=null;for(const e of hoja().querySelectorAll('.runway')){if(vis(e)&&lo(e.textContent).startsWith(lo(L))){o[L]={texto:n(e.innerText),rect:R(e),boton:!!e.closest('button')||e.tagName==='BUTTON'};break}}}return o"""
                                 .replace('hoja()', "document.getElementById('sheet')")), list(rotulos))


async def boton_hoja(pg, texto):
    """El rect del botón de la hoja que dice exactamente texto (o None)."""
    return await pg.evaluate(js("const s=document.getElementById('sheet');for(const b of s.querySelectorAll('button')){if(vis(b)&&lo(b.textContent)===lo(arg))return R(b)}return null"), texto)


async def abrir_ingreso_desde_tu_mes(pg, lang='es'):
    """Tu plata › «Tu mes» › la fila «Te llega al mes» (lo que ya existía en la v7.65)."""
    await a_pestana(pg, 'savings')
    return await tocar_texto(pg, tx(lang, 'brk_income'), 'empieza', 'view', 800)


async def campos_hoja(pg):
    """Los campos visibles de la hoja: [{rotulo, valor, id, lista}] (el rótulo es el <label for> del campo, aunque sea solo para el lector).
    v8 · spec 6v8.23: el día de pago es una lista (<select>, mismo id); cuenta como campo y se llena con llenar_campo()."""
    return await pg.evaluate("""()=>{const s=document.getElementById('sheet');return [...s.querySelectorAll('input,select')].filter(i=>i.offsetParent!==null||i.getClientRects().length).map(i=>{
      const l=i.id?s.querySelector('label[for="'+i.id+'"]'):null;return {rotulo:l?l.textContent.replace(/[\\u00a0\\u202f]/g,' ').trim():null,valor:i.value,id:i.id,lista:i.tagName==='SELECT'}})}""")


async def llenar_campo(pg, c, valor):
    """Escribe en un campo de campos_hoja(); si es la lista del día (6v8.23), elige la opción, como el dedo en la rueda."""
    if c.get('lista'):
        await pg.select_option('#' + c['id'], str(valor))
    else:
        await pg.fill('#' + c['id'], valor)


# ---------------------------------------------------------------- la bienvenida hasta la pregunta de horas (con lo que ya existía: #onbIn y onb-next)
async def hasta_horas(pg, debt='1000000', pay='50000', sal='650000', ingles=False, nombre=None):
    """Bienvenida → (English) → Empezar → nombre (Saltar o escribirlo) → deuda → pago → lo que te llega. Queda en la pantalla que sigue (en la v7.66, la de horas)."""
    if ingles:
        await pg.click('#langPill'); await esperar(pg, 400)
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    if await pg.locator('#onbName').count():
        if nombre:
            await pg.fill('#onbName', nombre); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')")
        else:
            await pg.click('[data-action=onb-skip]')
        await esperar(pg, 350)
    for v in (debt, pay, sal):
        await pg.fill('#onbIn', v); await pg.select_option('#onbDay', '15') if await pg.locator('#onbDay').count() else None; await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)


async def vista(pg):
    # v8 · «Tus horas» en dos páginas (spec 6v8.1 fila 29): en la página uno, la frase y la nota de la página dos van escondidas; se suman aquí
    return plano(await pg.evaluate("()=>{const v=document.getElementById('view'),b=v.querySelector('section.th:not(.th-dos) .th-bloque');return v.innerText+(b?'\\n'+b.textContent:'')}"))


V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces, «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes


async def boton(pg, texto, modo='igual'):
    """Toca el botón de la pantalla que dice el texto (lo que se ve)."""
    return await tocar_texto(pg, texto, modo, 'view', 450)


def lr_round(vals):
    """Reparto por resto mayor (6e7 E): enteros que suman round(total)."""
    tot = rnd(sum(vals)); r = [math.floor(x + 1e-9) for x in vals]; left = tot - sum(r)
    for i in sorted(range(len(vals)), key=lambda i: -(vals[i] - r[i])):
        if left > 0:
            r[i] += 1; left -= 1
    return r


def horas_pagos(est):
    """Horas de cada pago (6e7 E y R6-09): acumulado de capital en orden de fecha, piso de la división, la diferencia con el anterior."""
    hr = est['salary'] / est['hours'] if est['hours'] > 0 else 0
    out, c, prev = {}, 0, 0
    if hr <= 0:
        return out
    for i, p in sorted(enumerate(est['payments']), key=lambda x: (x[1]['date'], x[0])):
        c += max(0, p['total'] - p.get('interest', 0) - p.get('ins', 0))
        f = math.floor(c / hr + 1e-9); out[p['id']] = f - prev; prev = f
    return out


# v7.82.1 · spec 6y.1 (K003 A): las filas de «Pagos de este mes» de la página, (Σ plan, Σ rest de las filas con «all»)
FILAS_JS = "()=>{const MP=monthPayments();return [MP.reduce((a,x)=>a+(+x.plan||0),0),MP.reduce((a,x)=>a+(x.all?x.rest:0),0)]}"


async def filas_mes(pg):
    return tuple(await pg.evaluate(FILAS_JS))
