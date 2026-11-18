"""_v764.py · lo que comparten las pruebas de la v7.64 «Pantallas» (spec «6m, v7.64», aprobado por Wilmer el 17 oct, 23:37:13Z). No es una prueba.

Estilo de v763/_v763.py: Playwright, reloj fijo, el estado escrito a mano y puesto en localStorage desde una página del mismo origen que no es
la app; las pantallas se abren con clics y se leen en el DOM ya dibujado (medidas, colores calculados, textos).
Regla 12: quien escribió esto no leyó cómo se construye la v7.64. De la app solo se usa lo que ya existía en la v7.63 para LLEGAR a cada
pantalla (las pestañas .tabs [data-tab], el botón de Ajustes del encabezado, #sheet, #shade, #confirm, data-action de lo que no cambia) y el
diccionario I18N para los textos que el spec dice que «ya existen (sin cambio)». Los textos nuevos y los que cambian se escriben aquí, copiados
del spec («Textos de la v7.64»): la prueba no los toma de la app. Lo nuevo (cajitas, carrusel, filas) se busca por su texto visible o por su forma.
v7.114 · spec 6bq.5b 1: el carrusel de Deudas ya no existe («Tus deudas» es solo la lista); ver leer_lista() más abajo.

Las cuentas (horas, lo que te queda, % del camino, «{pct}% pagado», «Faltan», «Siguiente paso», los días hasta el día de pago, cuántas
entradas y salidas) salen de modelos escritos aquí desde el spec, con el estado crudo (el que se pone en localStorage o el que la app guardó).

Reloj fijo: viernes 2 de octubre de 2026, 10:00 en Costa Rica, salvo donde un caso dice otro.
Anchos: 320×568, 375×667, 390×844 y 440×956 (el iPhone 17 Pro Max de Wilmer).
"""
import asyncio, datetime, json, math, os, re, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'lista6l'))
sys.path.insert(0, os.path.join(AQUI, '..', 'v763'))
from _comun import (APP, BASE, CHROME, FUENTE, KEY_POR_DEFECTO, cerrar_hoja, cerrar_recorrido, deuda, esperar, estado, ir, pago, toca_afuera)  # noqa: E402,F401
from _v763 import (CAJITAS_JS, N_JS, VIS_JS, color_token, contraste, mismo_color, rgb, luminancia)  # noqa: E402,F401
from playwright.async_api import async_playwright  # noqa: E402

RELOJ = '2026-10-02T10:00:00-06:00'
HOY = datetime.date(2026, 10, 2)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
ANCHOS = [(320, 568), (375, 667), (390, 844), (440, 956)]
# V764_INIT=archivo.js: un guion que se pone antes de cargar cada página. Solo para probar las pruebas (una maqueta que hace pasar un caso, o una
# mutación que lo tumba); la suite de verdad corre sin él.
EXTRA_INIT = [open(os.environ['V764_INIT'], encoding='utf-8').read()] if os.environ.get('V764_INIT') else []
IPHONE_SAFARI = ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) '
                 'Version/17.5 Mobile/15E148 Safari/604.1')

# ---------------------------------------------------------------- textos del spec («Textos de la v7.64»), tal cual
TX = {
    'es': {'set_more_sub': 'Ejemplos, archivos y recorrido', 'mp_left': 'Faltan {amount}', 'f2_list': 'Ver todas en lista', 'f2_one': 'Ver de a una',
           'e3_pct': '{pct}% pagado', 'days_n': '{n} días', 'days_one': '1 día', 'until_day': 'hasta el {payday}', 'mp_to_pay': 'Por pagar',
           'mn_paid_nm': 'Pagadas {n} de {m}', 'sav_next_eb': 'Siguiente paso', 'tot_center_h': '{hours} h de trabajo',
           'tot_center_pct': '{pct} de lo que debés', 'ct_today3_b': 'Es un cálculo: lo que te queda hasta tu día de pago.',
           'mp_pick_row': 'Elegir {name} para anotar el pago', 'mp_open_debt': 'Abrir {name}'},
    'en': {'set_more_sub': 'Samples, files and tour', 'mp_left': '{amount} to go', 'f2_list': 'See all as a list', 'f2_one': 'See one at a time',
           'e3_pct': '{pct}% paid', 'days_n': '{n} days', 'days_one': '1 day', 'until_day': 'until the {payday}', 'mp_to_pay': 'To pay',
           'mn_paid_nm': 'Paid {n} of {m}', 'sav_next_eb': 'Next step', 'tot_center_h': '{hours} h of work',
           'tot_center_pct': '{pct} of what you owe', 'ct_today3_b': 'It is an estimate: what you have left until your payday.',
           'mp_pick_row': 'Choose {name} to record the payment', 'mp_open_debt': 'Open {name}'},
}


def tx(lang, k, **v):
    s = TX[lang][k]
    for a, b in v.items():
        s = s.replace('{' + a + '}', str(b))
    return s


# ---------------------------------------------------------------- modelos (escritos desde el spec, no desde el código)
def money(n, cur='₡'):
    """Como se escribe un monto en la app: símbolo y entero con comas (₡362,500), en los dos idiomas. Medio colón sube (Math.round)."""
    r = math.floor(n + 0.5)
    return cur + f'{r:,}' if r >= 0 else cur + f'{r:,}'


def horas_txt(n):
    return f'{math.floor(n + 0.5):,}'


def dia_txt(d, lang):
    """El día del mes como lo dice «el {day}»: «30» en español, «30th» en inglés."""
    if lang == 'es':
        return str(d)
    suf = 'th' if 10 <= d % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(d % 10, 'th')
    return f'{d}{suf}'


def vivas(est):
    return [d for d in est['debts'] if d['balance'] > .005]


def horas_hoy(est):
    """Horas de Hoy (6l D2 y D9, que el spec dice que no cambian, 8f 3): deuda ÷ (salario ÷ horas). Con alguna deuda con saldo y tasa mayor que 0,
    sin las compras a cuotas; si no, todo."""
    hr = est['salary'] / est.get('hours', 173)
    hot = any(d['balance'] > .005 and d.get('apr', 0) > 0 for d in est['debts'])
    td = sum(d['balance'] for d in est['debts'] if not (hot and d['type'] == 'cuotas'))
    return td / hr


def horas_de(monto, est):
    return monto / (est['salary'] / est.get('hours', 173))


def ultimo_dia(y, m):
    return (datetime.date(y + (m == 12), m % 12 + 1, 1) - datetime.timedelta(days=1)).day


def dia_de_pago(y, m, P):
    return datetime.date(y, m, min(P, ultimo_dia(y, m)))


def proximo_pago(hoy, P):
    """El próximo día de pago: el de este mes si todavía no llegó; si es hoy o ya pasó, el del mes siguiente (el día de pago abre el período nuevo).
    Un día que el mes no tiene (31 en un mes de 30, 30 en febrero) es el último del mes."""
    P = max(1, min(31, int(P)))
    este = dia_de_pago(hoy.year, hoy.month, P)
    if este > hoy:
        return este
    y, m = (hoy.year + 1, 1) if hoy.month == 12 else (hoy.year, hoy.month + 1)
    return dia_de_pago(y, m, P)


def dias_hasta_pago(hoy, P):
    """Revisión 2: desde hoy hasta el próximo día de pago, con mínimo 1."""
    return max(1, (proximo_pago(hoy, P) - hoy).days)


def gastos_anio_mes(est):
    return sum(0 if (y.get('once') and y.get('paid')) else math.floor(y['amount'] / 12 + 0.5) for y in est.get('yearly', []))


def lo_que_te_queda(est, pagado_periodo=0):
    """«Lo que te queda» (6l R regla 10): lo que te llega − lo básico − la parte de deudas − el ahorro al mes − los gastos del año ÷ 12, cada parte
    redondeada. La parte de deudas: el pago al mes si hay deudas con saldo; si no, lo pagado en el período (pagado_periodo)."""
    r = lambda x: math.floor(x + 0.5)
    deudas = r(est['budget']) if vivas(est) else r(pagado_periodo)
    return r(est['salary']) - r(est['essentials']) - deudas - r(est['fund'].get('monthly', 0)) - gastos_anio_mes(est)


def capital(p):
    return max(0, p['total'] - p.get('interest', 0) - p.get('ins', 0))


def pct_camino(est):
    """«Cuánto del camino llevás»: capital pagado ÷ (lo que debés hoy + capital pagado), en %."""
    pag = sum(capital(p) for p in est['payments'])
    ini = sum(d['balance'] for d in est['debts']) + pag
    return pag / ini * 100 if ini > 0 else 0


def pct_camino_entero(est):
    """v7.113 · spec 6bl.2: el número entero que dicen Hoy, Progreso y la hoja. Hacia abajo, en céntimos enteros; sin deuda de partida 0; con alguna deuda con
    saldo de más de ₡0.005 nunca más de 99; sin ninguna, 100."""
    pag = sum(round(capital(p) * 100) for p in est['payments'])
    ini = pag + sum(round(d['balance'] * 100) for d in est['debts'])
    if ini <= 0:
        return 0
    if any(round(d['balance'] * 100) >= 1 for d in est['debts']):
        return min(99, pag * 100 // ini)
    return 100


def pct_pagado(d, est):
    """Revisión 1: capital pagado de los pagos anotados de esa deuda ÷ (eso + saldo). Devuelve el valor sin redondear."""
    pag = sum(capital(p) for p in est['payments'] if p['debt'] == d['id'])
    return pag / (pag + d['balance']) * 100 if pag + d['balance'] > 0 else 0


def siguiente_escalon(est):
    """«Siguiente paso» (Revisión 3): el escalón del ahorro que sigue (una semana de lo básico × 12 ÷ 52, uno, dos y tres meses de lo básico),
    redondeado hacia arriba. None si ya están todos."""
    e, f = est['essentials'], est['fund']['balance']
    for x in (e * 12 / 52, e, e * 2, e * 3):
        if f < x - .005:
            return math.ceil(x)
    return None


def entradas_salidas(est):
    """Revisión 3: cuántas entradas y salidas anotadas hay (sin «Lo que ya tenías»)."""
    return len(est['fund'].get('log', []))


# ---------------------------------------------------------------- estados
def EST(**k):
    """Tres deudas con intereses (vencen el 5, el 15 y el 25), dos pagos de septiembre, ahorro de ₡150,000 con una entrada, un gasto del año.
    Plan hecho, sin recorrido, con nombre (sin la tarjeta del nombre). Lo que da:
      horas de Hoy: 1,360,000 ÷ (900,000 ÷ 173) = 261,4 → 261 · lo que te queda: 900,000 − 400,000 − 100,000 − 20,000 − 17,500 = ₡362,500
      % del camino: 40,000 ÷ 1,400,000 = 2,9 → 3 % · Tarjeta BAC 10,000 ÷ 320,000 = 3,1 % · Préstamo 30,000 ÷ 930,000 = 3,2 % · Visa 0 %
      días hasta el día de pago (30): 28 · siguiente escalón: ₡400,000 · entradas y salidas: 1"""
    e = estado([deuda('a', 'Tarjeta BAC', 'card', 310000, 15000, 5, apr=36), deuda('b', 'Préstamo', 'loan', 900000, 40000, 15, apr=20),
                deuda('c', 'Visa', 'card', 150000, 8000, 25, apr=40)],
               [pago('p1', 'a', '2026-09-05', 15000, 5000), pago('p0', 'b', '2026-09-15', 45000, 15000)],
               fund={'balance': 150000, 'monthly': 20000, 'log': [{'id': 'f1', 'date': '2026-09-10', 'amount': 150000}]},
               yearly=[{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}], name='Ana', nameAsked=True)
    e.update(k)
    return e


def EST_PAGOS(**k):
    """EST con pagos de este mes: Tarjeta BAC pagada entera el 1 (₡15,000), Préstamo pagado a medias el 1 (₡25,000 de ₡40,000) y Visa sin pagar.
    Con bola de nieve, lo de más (100,000 − 63,000 = 37,000) va a Visa, la más pequeña: Visa pide 45,000; al Préstamo le faltan 15,000."""
    e = EST(**k)
    e['payments'] = e['payments'] + [pago('q1', 'a', '2026-10-01', 15000, 9000), pago('q2', 'b', '2026-10-01', 25000, 15000)]
    return e


# ---------------------------------------------------------------- JS que comparten
JS = N_JS + VIS_JS + r"""
const lo=s=>n(String(s||'').replace(/›/g,'')).toLocaleLowerCase('es');
const fueraDeVista=e=>!!e.closest('#tour,#tourLayer,#sheet,#confirm,nav,.tabs,header,#toast,#shade');
const R=e=>{const r=e.getBoundingClientRect();return [Math.round(r.left*10)/10,Math.round(r.top*10)/10,Math.round(r.right*10)/10,Math.round(r.bottom*10)/10]};
const casa=(e,T,modo)=>{const s=lo(e.textContent);return modo==='igual'?s===T:modo==='empieza'?s.startsWith(T):s.includes(T)};
const busca=(root,txt,modo)=>{const T=lo(txt),out=[];if(!root)return out;const enView=root.id==='view';
  for(const e of root.querySelectorAll('*')){if(e.closest('script,style,template'))continue;if(enView&&fueraDeVista(e))continue;if(!vis(e))continue;if(!casa(e,T,modo))continue;
    if([...e.children].some(c=>vis(c)&&casa(c,T,modo)))continue;out.push(e)}return out};
const view=()=>document.getElementById('view');
const hojaAbierta=()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')};
const raiz=()=>hojaAbierta()?document.getElementById('sheet'):view();
const contenedor=()=>{let C=view();for(let i=0;i<4;i++){const k=[...C.children].filter(vis);if(k.length===1&&k[0].children.length)C=k[0];else break}return C};
const bloque=e=>{const C=contenedor();let x=e;while(x&&x.parentElement&&x.parentElement!==C)x=x.parentElement;return x&&x.parentElement===C?x:null};
const conFondo=x=>{const q=getComputedStyle(x),bg=q.backgroundColor;return bg!=='rgba(0, 0, 0, 0)'&&bg!=='transparent'};
const conBorde=x=>{const q=getComputedStyle(x);return ['Top','Right','Bottom','Left'].filter(s=>parseFloat(q['border'+s+'Width'])>0&&q['border'+s+'Style']!=='none').length>=3};
// una «tarjeta»: el antepasado (sin salir de #view) con fondo o borde por los lados, esquinas redondas de 6 px o más y al menos 60 % del ancho de la pantalla
const tarjetaDe=e=>{for(let x=e;x&&x!==document.body;x=x.parentElement){if(x.id==='view'||x.id==='sheet')return null;const q=getComputedStyle(x);
  if((conFondo(x)||conBorde(x))&&parseFloat(q.borderTopLeftRadius)>=6&&x.getBoundingClientRect().width>=0.6*innerWidth)return x}return null};
const botonDe=e=>e.closest('button,[role=button],a[href]');
const tamLetra=e=>parseFloat(getComputedStyle(e).fontSize);
const desbordaPagina=()=>document.documentElement.scrollWidth>innerWidth+0.5||document.body.scrollWidth>innerWidth+0.5;
"""


def js(cuerpo):
    """Una función JS (arg) => {...} con las ayudas de arriba."""
    return "(arg)=>{" + JS + cuerpo + "}"


# ---------------------------------------------------------------- abrir y moverse
async def con_estado(pg, est):
    """Escribe el estado desde una página del mismo origen que no es la app y abre la app (carga nueva)."""
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(est)])
    await pg.goto(APP); await esperar(pg, 1000)
    await cerrar_recorrido(pg)


async def t(pg, k, **v):
    """Un texto que ya existe en el diccionario (sin cambio en la v7.64), en el idioma de la página, con sus {…} puestos."""
    s = await pg.evaluate("(k)=>{try{return I18N[(S&&S.lang)||'es'][k]}catch(e){return null}}", k)
    if s is None:
        return None
    for a, b in v.items():
        s = s.replace('{' + a + '}', str(b))
    return re.sub(r'<[^>]+>', '', s).replace(' ', ' ').replace(' ', ' ')


async def lang(pg):
    return await pg.evaluate("()=>{try{return S.lang}catch(e){return 'es'}}")


async def estado_app(pg):
    """El estado que la app guardó (solo de apoyo: para el modelo y para saber si algo se anotó)."""
    return await pg.evaluate("(k)=>{try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}}", KEY_POR_DEFECTO)


async def a_pestana(pg, tab):
    await cerrar_hoja(pg)
    await ir(pg, tab)
    await pg.evaluate("()=>window.scrollTo(0,0)"); await esperar(pg, 250)


async def abrir_ajustes(pg):
    await cerrar_hoja(pg)
    await pg.click('header [data-action=settings]'); await esperar(pg, 650)


async def abierta(pg):
    return await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')}")


async def confirmacion_abierta(pg):
    """La pregunta de confirmación (#confirm, la de «ask» de la v7.63) está abierta."""
    return await pg.evaluate("()=>{const c=document.getElementById('confirm');return !!c&&c.classList.contains('open')}")


async def texto_hoja(pg):
    return await pg.evaluate("()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return '';const b=document.getElementById('sheetBody')||s;return b.innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim()}")


async def titulo_hoja(pg):
    return await pg.evaluate("()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;const h=s.querySelector('h3,h2,h1');return h?h.textContent.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim():null}")


async def marcar(pg, cuerpo, arg=None, marca='v764'):
    """Corre `cuerpo` (JS que devuelve un elemento o null) y le pone data-<marca>="1" para tocarlo con un clic de verdad. Devuelve el locator o None."""
    await pg.evaluate("(m)=>document.querySelectorAll('[data-'+m+']').forEach(e=>e.removeAttribute('data-'+m))", marca)
    ok = await pg.evaluate("(arg)=>{" + JS + "const el=(()=>{" + cuerpo + "})();if(!el)return false;el.setAttribute('data-" + marca + "','1');return true}", arg)
    return pg.locator(f'[data-{marca}="1"]').first if ok else None


async def tocar_marcado(pg, cuerpo, arg=None, espera=700):
    loc = await marcar(pg, cuerpo, arg)
    if loc is None:
        return False
    await loc.scroll_into_view_if_needed(); await loc.click(); await esperar(pg, espera)
    return True


async def tocar_texto(pg, txt, modo='igual', donde='raiz', espera=700):
    """Toca el botón (o lo tocable) que tiene un texto visible: el primero que se ve, en la hoja abierta o en la pantalla."""
    return await tocar_marcado(pg, "const r=arg[2]==='view'?view():arg[2]==='doc'?document.body:raiz();const L=busca(r,arg[0],arg[1]);for(const e of L){const b=botonDe(e)||e;if(vis(b))return b}return null",
                               [txt, modo, donde], espera)


# v7.114 · spec 6bq.5b 1 (M1, Wilmer 11 nov 04:47:55Z): «Tus deudas» muestra solo la lista; se quitan el carrusel, su barrita con «% pagado» y el botón
# «Ver todas en lista» / «Ver de a una». Antes (6m.4 c y d) arrancaba en carrusel y a la lista se llegaba con ese botón. Lo usan q10, q11, q24, q26 y q27.
LISTA_JS = r"""
const [titulo,lista,una,nombres]=arg;const hd=busca(view(),titulo,'igual')[0];
// spec 6v8.1 fila 31 («El camino a casa»): el bloque «Tus deudas» y su título salen; las filas de cada deuda son las paradas del camino, dentro de
// «Tu plan» (#planCard .rc-ruta, con #dList y la parada de las compras a cuotas). Sin el título, la pieza es el camino; sin camino, como antes
const rc=hd?null:view().querySelector('#planCard .rc-ruta');const blk=hd?bloque(hd):(rc&&vis(rc)?rc:null);if(!blk)return {titulo:false};
const sc=[...view().querySelectorAll('*')].filter(x=>!fueraDeVista(x)&&vis(x)&&/(auto|scroll)/.test(getComputedStyle(x).overflowX)&&x.scrollWidth>x.clientWidth+1&&nombres.some(nm=>x.textContent.includes(nm))).length;
const filas={};for(const nm of nombres){const L=busca(view(),nm,'empieza').filter(e=>blk.contains(e));const e=L.find(x=>botonDe(x))||L[0];if(e){const b=botonDe(e)||e;filas[nm]={rect:R(b),texto:n(b.textContent),boton:!!botonDe(e)}}}
return {titulo:true,camino:!!rc&&blk===rc,ver_todas:busca(view(),lista,'empieza').length,de_a_una:busca(view(),una,'empieza').length,se_desliza_de_lado:sc,filas}"""


async def leer_lista(pg, lang, nombres):
    """Lo que Deudas muestra bajo «Tus deudas», sin tocar nada. `lista` es verdadero si es la lista de 6bq.5b 1: cada nombre de `nombres` es una fila que se
    puede tocar, una debajo de la otra y con el mismo borde izquierdo; no hay «Ver todas en lista» ni «Ver de a una»; y nada con esos nombres se desliza de lado
    (no hay carrusel). Con la v7.113 es falso: arranca en carrusel, con «Ver todas en lista»."""
    nombres = list(nombres)
    d = await pg.evaluate(js(LISTA_JS), [await t(pg, 'your_debts'), tx(lang, 'f2_list'), tx(lang, 'f2_one'), nombres])
    f = d.get('filas') or {}
    cajas = [f[nm]['rect'] for nm in nombres if nm in f]
    d['lista'] = (bool(d.get('titulo')) and d['ver_todas'] == 0 and d['de_a_una'] == 0 and d['se_desliza_de_lado'] == 0 and len(cajas) == len(nombres) > 0
                  and all(f[nm]['boton'] for nm in nombres) and len(set(c[1] for c in cajas)) == len(cajas) and len(set(c[0] for c in cajas)) == 1)
    return d


async def deudas_en_lista(pg, lang, nombres):
    """Va a Deudas y lee la lista (leer_lista)."""
    await a_pestana(pg, 'debts')
    return await leer_lista(pg, lang, nombres)


async def cargar_ejemplo(pg, k):
    """«Datos de ejemplo» de Ajustes › Más (lo que ya existía): toca el ejemplo y, si pregunta, «Cargar el ejemplo». Vuelve a Hoy."""
    await abrir_ajustes(pg)
    await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=ayuda] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla ayuda (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open [data-action=more]'); await esperar(pg, 650)
    await pg.click(f'#sheet [data-action=demo-load][data-k="{k}"]'); await esperar(pg, 600)
    yes = pg.locator('[data-action=confirm-yes]')
    if await yes.count() and await yes.first.is_visible():
        await yes.first.click(); await esperar(pg, 700)
    await cerrar_hoja(pg)
    await pg.evaluate("()=>{try{S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.toured=true;save(true);}catch(e){}}")
    await a_pestana(pg, 'today')


# ---------------------------------------------------------------- el corredor
def vigilar(pg, errs):
    def con(m):
        u = m.location.get('url', '')
        if m.type == 'error' and not u.endswith('/favicon.ico') and not ('/api/sync' in u and 'status of 404' in m.text):
            errs.append('console: ' + m.text + ' ' + u)
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', con)


def hacer_nueva(b):
    async def nueva(W=390, H=844, est=None, locale=None, init=(), tema=None, reloj=RELOJ, reducir=True, ua=None, touch=False, **kw):
        if locale is None:
            locale = 'en-US' if est and est.get('lang') == 'en' else 'es-CR'
        o = dict(viewport={'width': W, 'height': H}, locale=locale, service_workers='block', timezone_id='America/Costa_Rica',
                 reduced_motion='reduce' if reducir else 'no-preference')
        if tema or (est and est.get('theme') in ('light', 'dark')):
            o['color_scheme'] = tema or est.get('theme')
        if ua:
            o['user_agent'] = ua
        if touch:
            o['has_touch'] = True
        o.update(kw)
        ctx = await b.new_context(**o)
        ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(60000)
        for s in list(init) + EXTRA_INIT:
            await ctx.add_init_script(s)
        pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
        if reloj:
            await pg.clock.install(time=reloj)
        await pg.goto(APP); await esperar(pg, 600)
        if est is not None:
            await con_estado(pg, est)
        return ctx, pg, errs
    return nueva


def resultado(R):
    malos = [k for k, v in R.items() if k.startswith('ok_') and not v]
    if 'excepcion' in R:
        malos.append('excepcion')
    errs = [x for k, v in R.items() if k.startswith('errores') for x in (v or [])]
    if errs:
        malos.append('errores de consola')
    return malos


async def correr_casos(casos, quien):
    """casos = [(nombre, fn)]. Corre cada uno (o los de SOLO=), imprime un JSON por caso y termina con assert."""
    fallan = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        nueva = hacer_nueva(b)
        for nombre, fn in casos:
            if SOLO and nombre not in SOLO:
                continue
            try:
                R = await fn(nueva)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v764' in l or 'v765' in l or 'v766' in l][-4:]}   # v7.66: la traza también muestra las líneas de las pruebas de la v7.65 y la v7.66
            malos = resultado(R)
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:14]) + (f' (y {len(malos) - 14} más)' if len(malos) > 14 else '')
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': os.environ.get('FONTCONFIG_FILE', 'la del contenedor'), **R}, ensure_ascii=False, indent=1))
            sys.stdout.flush()
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': quien, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, quien + ' falla: ' + ', '.join(fallan)


def solo_este(nombre, fn):
    asyncio.run(correr_casos([(nombre, fn)], nombre))


# ---------------------------------------------------------------- las cajitas de Hoy (6m.1 f), buscadas por su rótulo
# La cajita de un rótulo: el elemento visible más hondo cuyo texto empieza con el rótulo (sin mayúsculas: el CSS puede cambiarlas, 6m.7) y el
# botón que lo contiene (6m.2: «toda la cajita es un botón»). Si el rótulo no está dentro de un botón, se informa el rótulo solo (es_boton: false).
# Se prefiere el botón que trae algo más que el rótulo (un número o un texto debajo) y que tiene fondo o borde.
CAJITA_JS = r"""
const cajitaDe=(L)=>{const els=busca(view(),L,'empieza');let best=null;
  for(const e of els){const b=botonDe(e);const caja=b||e;const resto=lo(caja.textContent).replace(lo(L),'').trim();
    const puntos=(b?2:0)+(resto.length?1:0)+(conFondo(caja)||conBorde(caja)?1:0);if(!best||puntos>best.p)best={e,b,p:puntos}}
  if(!best)return null;const {e,b}=best;const caja=b||e;const r=caja.getBoundingClientRect();
  const txt=n(caja.innerText||'');const tc=n(caja.textContent||'');
  const sinRot=n(tc.replace(new RegExp('^\\s*'+L.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'i'),''));
  const chev=[];const w=document.createTreeWalker(caja,NodeFilter.SHOW_TEXT);let tn;while(tn=w.nextNode()){const s=tn.textContent;let i=s.indexOf('›');while(i>=0){const rg=document.createRange();rg.setStart(tn,i);rg.setEnd(tn,i+1);const q=rg.getBoundingClientRect();if(q.width>0)chev.push([Math.round(q.left),Math.round(q.top),Math.round(q.right),Math.round(q.bottom)]);i=s.indexOf('›',i+1)}}
  const er=e.getBoundingClientRect();const otros=[...caja.querySelectorAll('*')].filter(x=>vis(x)&&!x.children.length&&n(x.textContent)&&!e.contains(x)&&!x.contains(e)&&n(x.textContent)!=='›');
  const num=otros.map(x=>({t:n(x.textContent),fs:tamLetra(x),top:x.getBoundingClientRect().top})).filter(x=>/\d/.test(x.t)).sort((a,b)=>b.fs-a.fs)[0]||null;
  return {texto:txt.slice(0,120),texto_sin_rotulo:sinRot.slice(0,120),es_boton:!!b,rect:R(caja),fondo:getComputedStyle(caja).backgroundColor,
    borde:conBorde(caja)?getComputedStyle(caja).borderTopColor:null,radio:parseFloat(getComputedStyle(caja).borderTopLeftRadius),
    botones_dentro:b?b.querySelectorAll('button,a[href],[role=button]').length:0,enlace_ver:/(^|\s)(ver|see)\s/i.test(sinRot),
    rotulo_arriba:otros.every(x=>x.getBoundingClientRect().top>=er.top-1),rotulo_rect:R(e),letra_rotulo:tamLetra(e),
    numero:num?num.t:null,letra_numero:num?num.fs:null,numero_debajo:num?num.top>=er.bottom-1:null,
    flechitas:chev,flecha_arriba_derecha:chev.length===1&&chev[0][1]<=er.bottom+2&&chev[0][2]>=r.right-30,
    letras_chicas:[...caja.querySelectorAll('*')].filter(x=>vis(x)&&!x.children.length&&n(x.textContent)&&tamLetra(x)<13.5).map(x=>n(x.textContent).slice(0,20)+' '+tamLetra(x))}};
"""


async def cajitas_hoy(pg):
    """Las cuatro cajitas de Hoy por su rótulo (eb_hours, eb_until, eb_fund, eb_way): {clave: info o None}."""
    rot = {k: await t(pg, k) for k in ('eb_hours', 'eb_until', 'eb_fund', 'eb_way', 'hoy_first')}   # v7.82 · 6w.7: la cuarta es «Se va primero» (hoy_first); eb_way queda para el caso sin deuda con fecha
    out = await pg.evaluate(js(CAJITA_JS + "const o={};for(const [k,L] of Object.entries(arg))o[k]=cajitaDe(L);return o"), rot)
    return out


def numero(s):
    """El primer número de un texto, sin comas: '₡362,500' → 362500; '261 h' → 261; None si no hay."""
    m = re.search(r'-?\d[\d,]*(\.\d+)?', s or '')
    return float(m.group(0).replace(',', '')) if m else None


async def tocar_cajita(pg, k):
    L = await t(pg, k)
    return await tocar_marcado(pg, CAJITA_JS + "const L=arg;const els=busca(view(),L,'empieza');let b=null;for(const e of els){const x=botonDe(e);if(x){b=x;break}}return b||els[0]||null", L)
