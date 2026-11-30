"""_v7702.py · lo que comparten las pruebas de la v7.70.2 (spec «6t, v7.70.2», 28 oct: los números de «Tu mes» se mueven con lo que ya apartaste
o pagaste). No es una prueba.

Regla 12: estas pruebas las escribió alguien que NO construye la v7.70.2, solo desde el texto de 6t, sin ver el prototipo ni la prueba de quien
construye. De la app se usa solo lo que ya existía en la v7.70.1 para LLEGAR a cada lugar y para LEER:
  · las pestañas (.tabs [data-tab]), #sheet, #shade;
  · «Tu mes» (#payOrder, sus filas .row-btn con .name, <small>, .amt y la clase ok; el total #mnTot), el número de arriba de Tu plata
    (#moneyCard .big), la cajita «Hasta tu día de pago» de Hoy (#untilCard), la tarjeta «Gastos del año» (#yearlyCard, su cajita #yearlyCaj y
    sus filas data-action=yearly-view) y la hoja del gasto (botones data-action=yearly-paid / yearly-unpaid);
  · el diccionario I18N, solo para los textos que 6t dice que ya existen («Apartado ✓», «Por apartar», «Pagado ✓», «Por pagar»…).
Los números esperados salen de modelos escritos AQUÍ desde la regla de 6t (modelo_mes), con el estado crudo que se pone en localStorage.
No se llama a yearlyMonthly, monthParts, yrDone, freeCash ni monthPayments para saber qué esperar.

Reloj fijo: miércoles 28 de octubre de 2026, 10:00 en Costa Rica (el día del ejemplo de 6t.2), salvo donde un caso dice otro.
Día de pago 30: el último día de pago es el 30 de setiembre (corte del ciclo: «2026-09-30»), el siguiente el 30 de octubre.
"""
import asyncio, datetime, json, math, os, re, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'lista6l'))
sys.path.insert(0, os.path.join(AQUI, '..', 'v763'))
from _comun import APP, BASE, CHROME, FUENTE, KEY_POR_DEFECTO, deuda, estado, pago, esperar, cerrar_recorrido, toca_afuera  # noqa: E402,F401
from _v763 import contraste, mismo_color, vigilar  # noqa: E402,F401
from playwright.async_api import async_playwright  # noqa: E402

RELOJ = '2026-10-28T10:00:00-06:00'
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
# V7702_INIT=archivo.js: un guion que se pone antes de cargar cada página. Solo para probar la prueba (una maqueta que hace pasar un caso o
# una mutación que lo tumba); la prueba de verdad corre sin él.
EXTRA_INIT = [open(os.environ['V7702_INIT'], encoding='utf-8').read()] if os.environ.get('V7702_INIT') else []
ANCHOS = [(320, 568), (390, 844), (440, 956)]
MENOS = '\u2212'


# ---------------------------------------------------------------- estados (escritos a mano, con la forma que guarda la app)
DEUDAS3 = [deuda('a', 'Tarjeta BAC', 'card', 310000, 15000, 5, apr=36), deuda('b', 'Préstamo', 'loan', 900000, 40000, 15, apr=20),
           deuda('c', 'Visa', 'card', 150000, 8000, 25, apr=40)]
# Con bola de nieve y ₡100,000 al mes: mínimos 15,000 + 40,000 + 8,000 = 63,000; lo de más (37,000) va a Visa (la de menor saldo): 45,000.


def base(**k):
    """Salario ₡900,000, lo básico ₡400,000, pago al mes ₡100,000 (tres deudas), ahorro al mes ₡20,000 (₡150,000 guardados con una entrada
    del 10 de setiembre, ANTES del corte), un gasto del año (Marchamo, ₡210,000, diciembre, sin pagar: ₡17,500 al mes). Sin pagos de este ciclo.
    Lo que te queda: 900,000 − 400,000 − 100,000 − 20,000 − 17,500 = ₡362,500."""
    e = estado([dict(d) for d in DEUDAS3],
               [pago('p1', 'a', '2026-09-05', 15000, 5000), pago('p0', 'b', '2026-09-15', 45000, 15000)],
               fund={'balance': 150000, 'monthly': 20000, 'log': [{'id': 'f1', 'date': '2026-09-10', 'amount': 150000}]},
               yearly=[{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}], name='Ana', nameAsked=True)
    e['swHint'] = True
    e.update(k)
    return e


def con_ahorro(e, *entradas):
    """Agrega entradas a S.fund.log (fecha, monto); el saldo sube o baja con ellas."""
    e = json.loads(json.dumps(e))
    for i, (f, m) in enumerate(entradas):
        e['fund']['log'].append({'id': f'fx{i}', 'date': f, 'amount': m})
        e['fund']['balance'] = round(e['fund']['balance'] + m, 2)
    return e


def con_pagos(e, *pagos):
    """Agrega pagos (deuda, fecha, total[, extra]) y baja el saldo de la deuda por el total (lo que se paga de capital no importa aquí:
    6t mira solo el total de los pagos sin «extra»)."""
    e = json.loads(json.dumps(e))
    for i, p in enumerate(pagos):
        did, f, tot = p[:3]
        x = pago(f'px{i}', did, f, tot, 0)
        if len(p) > 3 and p[3]:
            x['extra'] = True
        e['payments'].append(x)
        for d in e['debts']:
            if d['id'] == did:
                d['balance'] = max(0, round(d['balance'] - tot, 2))
    return e


def pro(e):
    """El PRO encendido (la forma que pone loadDemo en la v7.70: {on:true, g:[], q:{on:false,a:0}})."""
    e = json.loads(json.dumps(e))
    e['pro'] = {'on': True, 'g': [], 'q': {'on': False, 'a': 0}}
    return e


# ---------------------------------------------------------------- el modelo (desde el texto de 6t, no desde el código)
def jsround(x):
    return math.floor(x + 0.5)


def money(n, cur='₡'):
    """Como escribe un monto la app (sin cambio en 6t): la moneda («₡» o «$») y el entero redondeado con comas, en los dos idiomas."""
    return cur + f'{jsround(n):,}'


def a_num(s):
    """«−₡12,000» → −12000; «₡362,500» → 362500; «−$50» → −50; '' → None."""
    s = (s or '').replace('\u00a0', ' ').strip()
    m = re.search(r'([−-]?)\s*[₡$]\s*([\d,]+)', s)
    if not m:
        return None
    v = int(m.group(2).replace(',', ''))
    return -v if m.group(1) else v


def iso(d):
    return d.isoformat()


def ultimo_dia_pago(hoy, payday):
    """El último día de pago (el día del mes, o el último día si el mes es más corto), hoy incluido."""
    def mk(y, m):
        while m < 1:
            m += 12; y -= 1
        while m > 12:
            m -= 12; y += 1
        ult = (datetime.date(y + (m == 12), m % 12 + 1, 1) - datetime.timedelta(days=1)).day
        return datetime.date(y, m, min(payday, ult))
    p = max(1, min(31, int(payday or 1)))
    d = mk(hoy.year, hoy.month)
    if d > hoy:
        d = mk(hoy.year, hoy.month - 1)
    return d


def anual_estado(y, hoy):
    """6t.2 y 6t.5 punto 5 (con la gracia de 6t.2 b, G = 2, y el dato y.next). Devuelve:
      'resta0'  → no resta este mes (una sola vez pagado, o uno de cada año con cubre(y) = Y): la lista dice «Pagado ✓» sin «al mes», la hoja ₡0;
      'gracia'  → resta round(monto/12) pero la lista y la hoja dicen «Pagado ✓» (la lista con «al mes»): cubre(y) = Y − 1 y hoy en los 2 meses
                  después de ese cobro (kHoy entre 1 y 2), sin importar cuándo se anotó el pago (spec 0eb7d84, 6t.2 b);
      None      → resta y la lista dice el mes (la hoja, «Ya lo pagué»).
    k = (mes(f) − M + 12) % 12; ciclo(f) = año(f) + (mes(f) > M ? 1 : 0); cubre = ciclo(f) − (1 ≤ k ≤ 2 y sin next ? 1 : 0);
    Y = el año del próximo mes de cobro (este año si hoy.mes ≤ M; si no, el siguiente)."""
    if not y.get('paid'):
        return None
    if y.get('once'):
        return 'resta0'
    M = int(y['month'])
    f = datetime.date.fromisoformat(y['paid'][:10])
    k = (f.month - M + 12) % 12
    ciclo = f.year + (1 if f.month > M else 0)
    cubre = ciclo - (1 if 1 <= k <= 2 and not y.get('next') else 0)
    Y = hoy.year if hoy.month <= M else hoy.year + 1
    if cubre == Y:
        return 'resta0'
    k_hoy = (hoy.month - M + 12) % 12
    if cubre == Y - 1 and 1 <= k_hoy <= 2:
        return 'gracia'
    return None


def anual_pagado(y, hoy):
    """¿Deja de restar este mes? (6t.2: yearlyMonthly = Σ (resta 0 ? 0 : round(monto/12)))."""
    return anual_estado(y, hoy) == 'resta0'


def anual_al_mes(est, hoy):
    """6t.2: Σ (pagado en este ciclo ? 0 : round(monto/12))."""
    return sum(0 if anual_pagado(y, hoy) else jsround(y['amount'] / 12) for y in est.get('yearly', []))


def modelo_mes(est, hoy, todas_pagadas=None, partes=None, cobros=None):
    """Las filas de «Tu mes» como las pide 6t.1 (y 6l R para lo que no cambia) y lo que te queda.
    Devuelve {'filas': [(clave_titulo, clave_linea|None|'*', monto|None, ok|None)], 'queda': n, 'yr': n, 'fm': n, 'A': x, 'D': n, 'P': n}.
    clave_linea '*' = cualquier línea (6t: «con su línea de hoy»); None = sin línea. monto: lo que se resta (negativo) o lo que llega (positivo);
    Las parejas «a medias» (6t.1 después de Revisión 1): la primera −round(a) (o −round(p)) y la segunda lo que falta, −(fm − round(a)).
    P (6t.1, F2 «Mes»): con deudas con saldo, los pagos sin «extra» del mes de calendario (del día 1 a hoy), también los de deudas quitadas,
    redondeados a la unidad; sin deudas con saldo, como hoy (monthParts().paid: desde el último día de pago).
    todas_pagadas: si «debtsDone» (todas las filas del mes pagadas y lo pagado ≥ el pago al mes); el caso lo sabe por cómo armó los pagos.
    partes: {id de deuda: su parte del plan del mes}, para las deudas vivas con un pago «Sí, era todo» (all: 1) de este mes (6t.5 puntos 1 y 2):
    resto = máx(0, round(parte − lo pagado este mes sin «extra»)); D' = D − Σ resto; con deudas con saldo, 6t.1 y lo que te queda usan D'.
    El caso escribe cada parte a mano (de la regla de bola de nieve, con deudas al 0 %); sin la parte de una deuda marcada, el modelo se niega.
    Sin partes tampoco modela un pago de más (6ak.1): si lo pagado este mes a las deudas vivas pasa del pago al mes, se niega (ValueError).
    cobros: {id de deuda: (su parte del plan del mes, c)} para las deudas vivas con pagos de este mes sin la marca (v7.109 · spec 6bh.3, K064, «Pago a
    medias», texto final): «Faltan = máx(0, parte − lo pagado al colón (la regla de siempre), c − lo pagado hacia arriba, …)» y «Si con la regla de
    siempre da menos, la fila pide lo que falta hacia arriba, y esa fila cuenta así en T». c = lo que cobra el banco este mes (la póliza y el mínimo,
    sin pasar de lo que se debe). D sube en lo que esa fila pide de más. El caso escribe parte y c a mano. Solo puede cambiar algo si lo pagado a la
    deuda tiene céntimos que se redondean hacia arriba (≥ 0.50) o su mínimo tiene céntimos: ahí, sin cobros, el modelo se niega (ValueError)."""
    corte = iso(ultimo_dia_pago(hoy, est['payday']))
    hoy_s = iso(hoy)
    inc, ess = jsround(est['salary']), jsround(est['essentials'])
    live = any(d['balance'] > .005 for d in est['debts'])
    D = jsround(est['budget'])
    D0 = D
    mes1 = hoy_s[:8] + '01'
    P = jsround(sum(p['total'] for p in est['payments'] if not p.get('extra') and mes1 <= p['date'] <= hoy_s))
    P_ciclo = jsround(sum(p['total'] for p in est['payments'] if not p.get('extra') and corte <= p['date'] <= hoy_s))
    fm = jsround(est['fund'].get('monthly') or 0)
    A = sum(x['amount'] for x in est['fund'].get('log', []) if x['amount'] > 0 and x['date'] >= corte)
    yr = anual_al_mes(est, hoy)
    restos = {}
    for d in est['debts']:
        if d['balance'] <= .005:
            continue
        mias = [p for p in est['payments'] if p['debt'] == d['id'] and not p.get('extra') and mes1 <= p['date'] <= hoy_s]
        if any(p.get('all') == 1 for p in mias):
            if not partes or d['id'] not in partes:
                raise ValueError('falta la parte de ' + d['id'])
            restos[d['id']] = max(0, jsround(partes[d['id']] - sum(p['total'] for p in mias)))
    # v7.94 · spec 6ak.1: sin `partes` el modelo no sabe la parte de cada deuda, solo que las de las deudas vivas suman a lo más el pago al mes (D0). Si lo
    # pagado este mes (sin «extra») a las deudas vivas pasa de D0, alguna pagó más que su parte y D sube en lo que se pasó (6ak.1): el modelo no puede
    # decir cuánto, y modelar la regla vieja de 6y.1 daría un «Lo que te queda» que la app ya no da. Se niega, como con la marca.
    if not partes:
        pagado_vivas = {d['id']: jsround(sum(p['total'] for p in est['payments'] if p['debt'] == d['id'] and not p.get('extra') and mes1 <= p['date'] <= hoy_s))
                        for d in est['debts'] if d['balance'] > .005}
        if sum(pagado_vivas.values()) > D0:
            raise ValueError('falta partes: las deudas vivas pagaron ' + str(pagado_vivas) + ' este mes, más que el pago al mes (' + str(D0) +
                             '); alguna pagó más que su parte (6ak.1) y el modelo no sabe cuánto: pasá partes={id de deuda: su parte}')
    # v7.94 · spec 6ak.1 reemplaza 6y.1: la parte de deudas es Σ máx(plan, lo pagado a esa deuda este mes) − rest; lo pagado de más a una deuda con parte
    # conocida (partes) sube D en lo que se pasó. Antes (6y.1): D = D0 − Σ rest («una fila pagada de más cuenta su parte»).
    de_mas = 0
    for d in est['debts']:
        if partes and d['id'] in partes:   # también la que terminó este mes (saldo en ₡0): sin marca pesa máx(parte, pagado)
            pagado = jsround(sum(p['total'] for p in est['payments'] if p['debt'] == d['id'] and not p.get('extra') and mes1 <= p['date'] <= hoy_s))
            de_mas += max(0, pagado - partes[d['id']])
    # v7.109 · spec 6bh.3 (K064), pago a medias: la fila pendiente pide máx(parte − pagado al colón, c − pagado hacia arriba); T sube en la diferencia
    sube = 0
    for d in est['debts']:
        if d['balance'] <= .005 or d['id'] in restos:
            continue
        T = sum(p['total'] for p in est['payments'] if p['debt'] == d['id'] and not p.get('extra') and mes1 <= p['date'] <= hoy_s)
        if T <= 0:
            continue
        if cobros and d['id'] in cobros:
            parte, c = cobros[d['id']]
            antes = max(0, parte - jsround(T))
            sube += max(antes, math.ceil(c - T - 1e-9)) - antes
        elif (T - math.floor(T) >= .5 - 1e-9) or abs(d['min'] - round(d['min'])) > .001:
            raise ValueError('falta cobros de ' + d['id'] + ': lo pagado (' + str(T) + ') o el mínimo tienen céntimos y 6bh.3 (K064) puede pedir ₡1 más')
    if live:
        D = D0 - sum(restos.values()) + de_mas + sube
    deuda_parte = D if live else P_ciclo
    F = [('brk_income', None, inc, False), ('mn_o_ess', None, -ess, False)]
    # Tus deudas
    if deuda_parte > 0:
        if live:
            if P == 0:
                F.append(('mn_o_debts', 'mp_to_pay', -D, False))
            elif todas_pagadas:
                F.append(('mn_o_debts', 'mn_o_debts_done', -D, True))
            elif P >= D:
                F.append(('mn_o_debts', '*', -D, None))
            else:
                p = jsround(min(P, D))
                F.append(('mn_o_debts', 'yv_row_paid', -p, True))
                F.append(('mn_o_debts', 'mp_to_pay', -(D - p), False))
        else:   # sin deudas con saldo (6l R6 a): lo pagado en el ciclo; v7.82.1 · spec 6y.1 (K003 A): el ✓ sale siempre (antes solo si llegaba al pago al mes, si no «mn_o_debts_s»)
            F.append(('mn_o_debts', 'mn_o_debts_done', -P_ciclo, True))
    # Ahorro de emergencia
    a = min(A, fm)
    if fm == 0:   # como hoy, sin monto: «Por apartar, lo que puedas» con A = 0, «Apartado ✓» con A > 0
        F.append(('mn_o_fund', 'mn_o_fund_any_s', None, False) if A == 0 else ('mn_o_fund', 'mn_o_fund_done', None, True))
    elif A == 0 or jsround(a) == 0:   # F3: menos de medio colón o dólar cuenta como nada
        F.append(('mn_o_fund', 'mn_o_fund_to', -fm, False))
    elif A < fm - .5:
        F.append(('mn_o_fund', 'mn_o_fund_done', -jsround(a), True))
        F.append(('mn_o_fund', 'mn_o_fund_to', -(fm - jsround(a)), False))
    else:
        F.append(('mn_o_fund', 'mn_o_fund_done', -fm, True))
    if yr > 0:
        F.append(('mn_o_year', None, -yr, False))
    return {'filas': F, 'queda': inc - ess - deuda_parte - fm - yr, 'yr': yr, 'fm': fm, 'A': A, 'D': D, 'P': P, 'P_ciclo': P_ciclo, 'live': live,
            'corte': corte, 'cur': est.get('cur') or '₡', 'inc': inc, 'ess': ess, 'deuda': deuda_parte, 'D0': D0, 'restos': restos}


# ---------------------------------------------------------------- abrir
def hacer_nueva(b):
    async def nueva(W=390, H=844, est=None, tema=None, reloj=RELOJ):
        lang = (est or {}).get('lang', 'es')
        tm = tema or (est or {}).get('theme') or 'light'
        o = dict(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
                 locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', service_workers='block',
                 reduced_motion='reduce', color_scheme=tm if tm in ('light', 'dark') else 'light')
        ctx = await b.new_context(**o)
        ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(60000)
        for x in EXTRA_INIT:
            await ctx.add_init_script(x)
        pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
        await pg.clock.set_fixed_time(reloj)
        if est is not None:
            await poner(pg, est)
        return ctx, pg, errs
    return nueva


async def poner(pg, est):
    """Escribe el estado desde una página del mismo origen que no es la app (así la app no lo pisa) y abre la app."""
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(est)])
    await pg.goto(APP)
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)
    await cerrar_recorrido(pg)


async def ir(pg, tab):
    await pg.click(f'.tabs [data-tab={tab}]')
    await esperar(pg, 600)


async def hoja_abierta(pg):
    return await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')}")


async def cerrar_hoja(pg):
    for _ in range(4):
        if not await hoja_abierta(pg):
            break
        await toca_afuera(pg, position={'x': 100, 'y': 8}); await esperar(pg, 450)


async def un_toque_al_fondo(pg):
    """Toca el fondo (#shade) UNA sola vez, como quien cierra la hoja de arriba (cerrar_hoja toca hasta cuatro veces y tapa una pila de más)."""
    await toca_afuera(pg, position={'x': 100, 'y': 8}); await esperar(pg, 500)


async def tx_app(pg, k, **v):
    """Un texto que 6t dice que ya existe, del diccionario de la app, en el idioma de la página, con los espacios duros como espacios."""
    s = await pg.evaluate("(k)=>{try{return I18N[(S&&S.lang)||'es'][k]}catch(e){return null}}", k)
    if s is None:
        return None
    for a, b in v.items():
        s = s.replace('{' + a + '}', str(b))
    return re.sub(r'\s+', ' ', s.replace('\u00a0', ' ').replace('\u202f', ' ')).strip()


# ---------------------------------------------------------------- leer
MES_JS = r"""()=>{const N=s=>String(s||'').replace(/[\u00a0\u202f]/g,' ').replace(/\s+/g,' ').trim();
  const P=document.getElementById('payOrder');if(!P)return null;
  const R=e=>{const r=e.getBoundingClientRect();return [Math.round(r.left*10)/10,Math.round(r.top*10)/10,Math.round(r.right*10)/10,Math.round(r.bottom*10)/10]};
  const textoR=e=>{if(!e)return [];const rg=document.createRange(),out=[];const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let n;
    while(n=w.nextNode()){if(!n.textContent.trim())continue;rg.selectNodeContents(n);for(const q of rg.getClientRects()){if(q.width<0.5)continue;out.push([q.left,q.top,q.right,q.bottom])}}return out};
  const signo=a=>{if(!a)return null;const w=document.createTreeWalker(a,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const i=n.textContent.indexOf('\u2212');if(i>=0){const rg=document.createRange();rg.setStart(n,i);rg.setEnd(n,i+1);const q=rg.getBoundingClientRect();return [q.left,q.top,q.right,q.bottom]}}return null};
  const css=e=>{if(!e)return null;const q=getComputedStyle(e);return {color:q.color,bg:q.backgroundColor,op:q.opacity,fw:q.fontWeight,deco:q.textDecorationLine}};
  const fondo=e=>{for(let x=e;x;x=x.parentElement){const b=getComputedStyle(x).backgroundColor;if(b&&b!=='rgba(0, 0, 0, 0)'&&b!=='transparent')return b}return getComputedStyle(document.body).backgroundColor};
  const filas=[...P.querySelectorAll('.row-btn')].map(b=>{const nm=b.querySelector('.name'),sm=nm&&nm.querySelector('small'),a=b.querySelector('.amt');
    let t='';if(nm)for(const c of nm.childNodes){if(c.nodeType===3)t+=c.textContent;else if(c.tagName!=='SMALL')t+=c.textContent}
    const nw=a&&a.querySelector('.nw');
    return {titulo:N(t),linea:sm?N(sm.textContent):null,monto:N(a&&a.textContent),nw:nw?N(nw.textContent):null,nw_rects:nw?nw.getClientRects().length:0,ok:b.classList.contains('ok'),clase:b.className,
      abre:{action:b.getAttribute('data-action'),tab:b.getAttribute('data-tab'),scroll:b.getAttribute('data-scroll'),f:b.getAttribute('data-f'),sheet:b.getAttribute('data-sheet')},
      barras:[...b.querySelectorAll('.pfbar')].map(x=>({c:(x.getAttribute('style')||'').replace(/.*--c:\s*var\((--[\w-]+)\).*/,'$1'),r:R(x)})),
      r:R(b),r_monto:a?R(a):null,r_texto:textoR(nm),signo:signo(a),css_titulo:css(nm),css_linea:css(sm),css_monto:css(a),css_fila:css(b),fondo:fondo(b)}});
  const barras=[...P.querySelectorAll('.pfbar')].map(x=>({c:(x.getAttribute('style')||'').replace(/.*--c:\s*var\((--[\w-]+)\).*/,'$1'),r:R(x),en_fila:!!x.closest('.row-btn'),w:(x.querySelector('i')||{style:{}}).style.width||null}));
  const T=P.querySelector('#mnTot');
  return {filas,barras,total:T?{nombre:N((T.querySelector('.name')||{}).textContent),monto:N((T.querySelector('.amt')||{}).textContent),r_monto:R(T.querySelector('.amt')||T)}:null,
    ancho:innerWidth,scroll:Math.max(document.documentElement.scrollWidth,document.body.scrollWidth),r:R(P)}}"""


async def leer_mes(pg):
    return await pg.evaluate(MES_JS)


async def num_de(pg, sel):
    return await pg.evaluate("(s)=>{const e=document.querySelector(s);return e?String(e.textContent).replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim():null}", sel)


async def quin_nums(pg):
    """v7.95 · spec 6an: antes '#pfQ1 .num' y '#pfQ2 .num'; ahora afuera hay una sola cajita (#pfQNow) y las dos quincenas están en la hoja (shQuin). Abre la hoja,
    lee el «Queda» de cada caja (#pfQB1, #pfQB2; el mismo q1' y q2' de las cajitas de antes, con el mismo formato) y la cierra. Sin cajita de hoy: [None, None]."""
    return await pg.evaluate("""()=>{if(!document.getElementById('pfQNow'))return [null,null];const abrio=!sheetOpen();if(abrio)shQuin();
      const r=[1,2].map(k=>{const b=document.getElementById('pfQB'+k);const st=b?[...b.querySelectorAll('.runway strong')]:[];
        return st.length?String(st[st.length-1].textContent).replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim():null});
      if(abrio)closeSheet(true);return r}""")


async def en_la_lista_anual(pg):
    """v7.82 · spec 6w.7 y 6e8: la hoja de arriba es la lista de los gastos del año (abierta con #yrSee), no la hoja de un gasto."""
    return await pg.evaluate("""()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return false;
      return !!s.querySelector('.yr-rows')&&!s.querySelector('[data-action=yearly-paid],[data-action=yearly-unpaid]')}""")


async def abrir_lista_anual(pg):
    """Abre la lista «Gastos del año» (shYrList, #sheet .yr-rows).
    v8 · spec 6v8.1 fila 35 (v8/js/52-tu-plata.js): con gastos del año, #yearlyCard sale de la pantalla (.tp-fuera) y la lista
    se abre desde su fila de Tu plata (.row-btn[data-scroll=yearlyCard]); con la tarjeta a la vista, desde #yrSee, como en la v7."""
    fuera = await pg.evaluate("()=>{const y=document.getElementById('yearlyCard');return !!(y&&y.classList.contains('tp-fuera'))}")
    loc = pg.locator('.row-btn[data-scroll="yearlyCard"]:visible' if fuera else '#yrSee').first
    await loc.scroll_into_view_if_needed()
    await loc.click()


async def anual(pg):
    """La tarjeta «Gastos del año»: la cajita «Apartá al mes» y las filas (nombre, línea chica, monto, lo de debajo del monto).
    v7.82 · spec 6w.7: las filas ya no están en la tarjeta sino en la lista que abre «Ver los {n} gastos del año ›» (#yrSee);
    se abre, se leen ahí y se cierra con un toque (vuelve a Tu plata)."""
    A = await _anual(pg, '#yearlyCard')
    if A is not None and not A['filas'] and await pg.locator('#yrSee').count() and not await hoja_abierta(pg):
        await abrir_lista_anual(pg); await esperar(pg, 500)
        L = await _anual(pg, '#sheet .yr-rows')
        A['filas'] = (L or {}).get('filas') or []
        # K235 (Revisión 3, K206): la cajita «Apartá al mes» que la persona ve es la copia de la hoja (agregarEnHoja, .tp-yr), no #yearlyCaj, que está escondida
        A['lista_abierta'] = True
        A['caj_hoja'] = await pg.evaluate(r"""()=>{const e=document.querySelector('#sheet .tp-yr .num');return e?String(e.textContent||'').replace(/[\u00a0\u202f]/g,' ').replace(/\s+/g,' ').trim():null}""")
        await un_toque_al_fondo(pg)
    return A


async def _anual(pg, sel):
    return await pg.evaluate(r"""(sel)=>{const N=s=>String(s||'').replace(/[\u00a0\u202f]/g,' ').replace(/\s+/g,' ').trim();const C=document.querySelector(sel);if(!C)return null;
      const cj=document.querySelector('#yearlyCaj .num');
      const R=e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]};
      return {caj:cj?N(cj.textContent):null,filas:[...C.querySelectorAll('[data-action=yearly-view]')].map(b=>{const nm=b.querySelector('.name'),sm=nm&&nm.querySelector('small'),a=b.querySelector('.amt'),as=a&&a.querySelector('small');
        let t='';if(nm)for(const c of nm.childNodes){if(c.nodeType===3)t+=c.textContent;else if(c.tagName!=='SMALL')t+=c.textContent}
        let m='';if(a)for(const c of a.childNodes){if(c.nodeType===3)m+=c.textContent;else if(c.tagName!=='SMALL')m+=c.textContent}
        return {id:b.getAttribute('data-id'),nombre:N(t),linea:sm?N(sm.textContent):null,monto:N(m),debajo:as?N(as.textContent):'',amt_entero:N(a&&a.textContent),r:R(b),r_amt:a?R(a):null}})}}""", sel)


async def leer_todo(pg):
    """Hoy (la cajita «Hasta tu día de pago»), Tu plata (número de arriba, «Tu mes», «Gastos del año»). Termina en Tu plata."""
    await ir(pg, 'today')
    hoy = await num_de(pg, '#untilCard .num')
    await ir(pg, 'savings')
    return {'hoy': hoy, 'arriba': await num_de(pg, '#moneyCard .big'), 'mes': await leer_mes(pg), 'anual': await anual(pg)}


# ---------------------------------------------------------------- comparar con el modelo
async def textos(pg):
    ks = ['brk_income', 'mn_o_ess', 'mn_o_debts', 'mn_o_debts_done', 'mn_o_debts_s', 'mp_to_pay', 'yv_row_paid', 'mn_o_fund', 'mn_o_fund_done',
          'mn_o_fund_to', 'mn_o_fund_any_s', 'mn_o_year', 'mn_left_eb', 'yv_once']
    return {k: await tx_app(pg, k) for k in ks}


def revisar_mes(R, k, L, M, TX):
    """Compara lo leído (L = leer_todo) con el modelo M. Pone ok_{k}_* en R."""
    mes = L['mes'] or {'filas': [], 'total': None}
    F = mes['filas']
    vistas = [(f['titulo'], f['linea'] or None, f['monto'], f['ok']) for f in F]
    R[f'info_{k}_filas'] = [' · '.join(str(x) for x in v) for v in vistas]
    esperadas = M['filas']
    bien = len(F) == len(esperadas)
    if bien:
        for f, (kt, kl, monto, ok) in zip(F, esperadas):
            if f['titulo'] != TX[kt]:
                bien = False
            if kl == '*':
                pass
            elif kl is None:
                if f['linea']:
                    bien = False
            elif f['linea'] != TX[kl]:
                bien = False
            if monto is None:
                if f['monto']:
                    bien = False
            elif a_num(f['monto']) != monto:
                bien = False
            if ok is not None and f['ok'] != ok:
                bien = False
    R[f'ok_{k}_filas_como_6t'] = bien
    if not bien:
        R[f'info_{k}_esperadas'] = [' · '.join([TX.get(a, a), '*' if b == '*' else (TX.get(b, '') if b else ''), str(c), str(d)]) for a, b, c, d in esperadas]
    # las parejas a medias: los dos montos que se ven suman exacto fm (o D) y la primera es round(a) (o round(p))
    for kt, tot_, clave in (('mn_o_fund', M['fm'], 'ahorro'), ('mn_o_debts', M['D'], 'deudas')):
        esp = [m for (t_, _, m, _) in esperadas if t_ == kt]
        if len(esp) == 2:
            vis = [a_num(f['monto']) for f in F if f['titulo'] == TX[kt]]
            R[f'ok_{k}_{clave}_pareja_suma_exacta'] = len(vis) == 2 and None not in vis and -(vis[0] + vis[1]) == tot_
            R[f'ok_{k}_{clave}_pareja_primera_redondeada'] = len(vis) == 2 and vis[0] == esp[0]
    # el «−» pegado (6l T6): cada salida es «−₡…» sin espacio, en un solo renglón
    sal = [f for f in F if f['monto'] and f['titulo'] != TX['brk_income']]
    R[f'ok_{k}_menos_pegado'] = all(f['nw'] is not None and re.fullmatch(MENOS + r'[₡$]\d{1,3}(,\d{3})*', f['nw'] or '') and f['nw_rects'] == 1 for f in sal)
    # la suma: «Te llega al mes» menos las filas = el total que se ve = el modelo
    tot = a_num((mes.get('total') or {}).get('monto'))
    llega = next((a_num(f['monto']) for f in F if f['titulo'] == TX['brk_income']), None)
    resta = sum(a_num(f['monto']) or 0 for f in sal)
    R[f'info_{k}_cuenta'] = {'llega': llega, 'filas_restan': resta, 'total_visto': tot, 'modelo': M['queda'], 'yr': M['yr'], 'fm': M['fm'], 'A': M['A'], 'D': M['D'], 'P': M['P']}
    R[f'ok_{k}_filas_suman_lo_que_te_queda'] = llega is not None and tot is not None and llega + resta == tot
    R[f'ok_{k}_lo_que_te_queda'] = tot == abs(M['queda']) and (mes.get('total') or {}).get('nombre') == TX['mn_left_eb']
    R[f'ok_{k}_arriba_igual'] = L['arriba'] == money(M['queda'], M['cur'])
    R[f'ok_{k}_hoy_igual'] = L['hoy'] == money(M['queda'], M['cur'])
    an = L['anual'] or {}
    if an.get('caj') is not None or M['yr']:
        R[f'ok_{k}_cajita_gastos_del_anio'] = an.get('caj') == money(M['yr'], M['cur'])
        if an.get('lista_abierta'):   # K235: la copia en la hoja «Gastos del año» dice la misma cifra que la cuenta
            R[f'ok_{k}_cajita_hoja_anual'] = an.get('caj_hoja') == money(M['yr'], M['cur'])
    return R


# ---------------------------------------------------------------- el corredor
def resultado(R):
    malos = [k for k, v in R.items() if k.startswith('ok_') and not v]
    if 'excepcion' in R:
        malos.append('excepcion')
    errs = [x for k, v in R.items() if k.startswith('errores') for x in (v or [])]
    if errs:
        malos.append('errores de consola')
    return malos


async def correr_casos(casos, quien):
    fallan = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        nueva = hacer_nueva(b)
        for nombre, fn in casos:
            if SOLO and nombre not in SOLO and nombre.split('-')[0] not in SOLO:
                continue
            t0 = asyncio.get_event_loop().time()
            try:
                R = await fn(nueva)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v7702' in l][-4:]}
            malos = resultado(R)
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:20]) + (f' (y {len(malos) - 20} más)' if len(malos) > 20 else '')
            R['_segundos'] = round(asyncio.get_event_loop().time() - t0, 1)
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': os.environ.get('FONTCONFIG_FILE', 'la del contenedor'), **R}, ensure_ascii=False, indent=1))
            sys.stdout.flush()
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': quien, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, quien + ' falla: ' + ', '.join(fallan)


def solo_este(nombre, fn):
    asyncio.run(correr_casos([(nombre, fn)], nombre))


def fecha(reloj):
    return datetime.date.fromisoformat(reloj[:10])


def guardado_js(yid):
    """JS que lee el gasto del año `yid` como quedó guardado (solo para info_)."""
    return "()=>{try{const s=JSON.parse(localStorage.getItem(%s));return (s.yearly||[]).find(y=>y.id===%s)||null}catch(e){return null}}" % (json.dumps(KEY_POR_DEFECTO), json.dumps(yid))


async def hoja_apartar(pg):
    """La fila «Apartá al mes» (yv_monthly) de la hoja del gasto del año abierta: su número, o None si no está.
    v7.101 · spec 6ba.9 1 c: «Sus datos» del gasto del año son filas (#yvRows .runway: rótulo a la izquierda y valor en <strong>), ya no cajitas (.eyebrow + .num)."""
    lab = await tx_app(pg, 'yv_monthly')
    return await pg.evaluate("""(lab)=>{const N=s=>String(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();const sh=document.getElementById('sheet');
      if(!sh||!sh.classList.contains('open'))return null;for(const e of sh.querySelectorAll('#yvRows .runway')){if(N(e.firstElementChild.textContent)===lab){const n=e.querySelector('strong');return n?N(n.textContent):''}}return null}""", lab)


async def abrir_gasto(pg, yid):
    """Abre la hoja del gasto del año desde su fila (Tu plata › «Ver los {n} gastos del año ›», desde la v7.82)."""
    # v7.82 · spec 6w.7: las filas de los gastos del año están en su pantalla, detrás de «Ver los {n} gastos del año ›» (#yrSee)
    if not await pg.locator('#yrSee').count():
        await ir(pg, 'savings')
    await abrir_lista_anual(pg); await pg.wait_for_timeout(500)
    await pg.locator(f'#sheet [data-action=yearly-view][data-id="{yid}"]').scroll_into_view_if_needed()
    await pg.click(f'#sheet [data-action=yearly-view][data-id="{yid}"]')
    await pg.wait_for_timeout(500)
    return await hoja_abierta(pg)


PREGUNTA_JS = r"""()=>{const N=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();const sh=document.getElementById('sheet');
  if(!sh||!sh.classList.contains('open'))return null;const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'&&+q.opacity>0};
  const clic=[...sh.querySelectorAll('button,[role=button],[role=radio],label,input[type=radio]')].filter(vis);
  const ops=clic.filter(b=>/El que pasó|El próximo/.test(N(b.textContent))).filter(b=>![...b.querySelectorAll('button,[role=radio],[role=button]')].some(c=>/El que pasó|El próximo/.test(N(c.textContent))));
  return {texto:N(sh.innerText),opciones:ops.map(b=>({texto:N(b.textContent),marcada:N(b.textContent).includes('✓')||b.getAttribute('aria-pressed')==='true'||b.getAttribute('aria-checked')==='true'||(b.querySelector('input')||{}).checked===true})),
    botones:clic.filter(b=>b.tagName==='BUTTON').map(b=>N(b.textContent))}}"""


async def boton_de_hoja(pg, yid):
    """Con la hoja del gasto abierta: 'ya_lo_pague' si ofrece «Ya lo pagué», 'todavia_no' si ofrece «Todavía no lo pagué», None si ninguno."""
    return await pg.evaluate("""(id)=>{const q=a=>document.querySelector('#sheet [data-action='+a+'][data-id="'+id+'"]');
      return q('yearly-paid')?'ya_lo_pague':q('yearly-unpaid')?'todavia_no':null}""", yid)


async def pregunta(pg):
    """Lo que dice la hoja abierta: su texto, las opciones de 6t.2 b A («El que pasó», «El próximo») y los botones."""
    return await pg.evaluate(PREGUNTA_JS)


async def tocar_texto_hoja(pg, texto):
    """Toca, dentro de la hoja, lo más chico que se puede tocar y contiene `texto`. True si lo encontró."""
    ok = await pg.evaluate("""(T)=>{const N=s=>String(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();const sh=document.getElementById('sheet');if(!sh)return false;
      const c=[...sh.querySelectorAll('button,[role=button],[role=radio],label')].filter(b=>N(b.textContent).includes(T)&&b.getBoundingClientRect().width>0);
      const m=c.filter(b=>!c.some(o=>o!==b&&b.contains(o)));if(!m.length)return false;m[0].setAttribute('data-v7702','1');return true}""", texto)
    if ok:
        await pg.click('[data-v7702="1"]')
        await pg.evaluate("()=>document.querySelectorAll('[data-v7702]').forEach(e=>e.removeAttribute('data-v7702'))")
        await pg.wait_for_timeout(450)
    return ok


def guardado_todo_js():
    return "()=>{try{return JSON.parse(localStorage.getItem(%s))}catch(e){return null}}" % json.dumps(KEY_POR_DEFECTO)
