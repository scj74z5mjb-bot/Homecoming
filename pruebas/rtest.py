# rtest.py · spec 6l R: «Tu plata» con «Tu mes» (A con tres cosas de D; Wilmer, 3 oct: «la a entonces, a ver qué tal nos va») (usa assert).
# Escrita SOLO desde el spec (docs/HOMECOMING-v7-SPEC.md, 6l R) por un agente que no construye (regla 12). El material de
# docs/investigacion/2026-10-03/presupuesto-a/ se usó de apoyo para los números de ejemplo, no como fuente de verdad.
# v2 (3 oct): arreglos de la crítica independiente (CRITICA.md): r01 sin distinguir mayúsculas y abriendo cada botón; r02 ningún botón de
# Tu plata abre el recibo; signos «−»; r06 sin centrar la fila; raya medida entre la última fila y el total; R6 con deudas mezcladas (r20)
# y con lo pagado entre los mínimos y el plan (r21); «por semana» que cambia ₡1; renglones de la fila del ahorro contra 475c08b;
# recorrido sin el número de arriba y, a 390 × 844, con las filas y el total adentro; claves pre_ para lo que solo prepara; esperas por condición.
#
# Casos (cada uno tiene que fallar con 475c08b por el valor que busca; ver LEEME.md):
#   r01  la lista se llama «Tu mes», sin bajada; fuera del recorrido «tu mes» (sin distinguir mayúsculas) sale una sola vez: 4 pestañas y lo que abre
#        cada botón de Tu plata y cada puerta de Hoy (recibo incluido)
#   r02  sin «Ver de dónde sale ›» en Tu plata y ningún botón de Tu plata abre el recibo; Hoy lo conserva y abre el recibo (v7.64: la cajita «Hasta tu día de pago» es la puerta y lleva a «Tu mes»)
#   r03  orden de las filas: Te llega al mes, Lo básico, Tus deudas, Apartá tu ahorro, Gastos del año; el total al final; sin signos «−»
#   r04  «Te llega al mes» abre la hoja del ingreso encima de Tu plata; guardar cambia la fila, el número y el total (v7.64: la hoja trae también el aguinaldo, #agui)
#   r05  la fila del ahorro: «{monto}» arriba y «al mes» abajo, en 10 combinaciones (ES/EN, 390/320, ₡500 a ₡1,234,567, $50), sin más renglones que en 475c08b
#        (uno más en inglés a 320 con $50 o ₡500)
#   r06  tocar la fila del ahorro (abajo de la pantalla) baja a la tarjeta del ahorro: la página se mueve, sin hoja, en Tu plata
#   r07  «Tus deudas · Por pagar» (desde la v7.65.1, 6n.4 a; antes «Al mes, en total»): el pago al mes (= Deudas › Tu plan); abre «Pagos de este mes» encima de Tu plata (también con una deuda); cerrar y atrás
#   r08  R6 a: sin deudas con saldo y sin pagos desde el último día de pago: sin fila de deudas; lo que te queda = 561,292 en todas partes
#   r09  R6 a: el último pago (₡50,000 hoy) es menor que el plan: fila ₡50,000 sin ✓, total 511,292, recibo −₡50,000; abre «Historial de pagos»
#   r10  R6 a: lo pagado desde el día de pago llega al plan: «Pagadas este mes ✓» con ₡520,000; y con ₡600,000 (más que el plan): ✓ y «No alcanza por ₡38,708»
#   r11  R6 a: pagada el 28 de setiembre, hoy 3 de octubre: «Tus pagos de este mes» ₡50,000 e historial; los pagos «extra» no cuentan; el 25 de octubre, 0
#   r12  el total al final: «Lo que te queda» / «No alcanza por», texto plano que no se toca, raya más gruesa arriba (donde esté); sin «…por semana.» (R8)
#   r13  la cuenta cuadra: «Te llega al mes» − filas = total = número de arriba = Hoy = recibo, con «por día» y la cajita «Por día» (v7.66; antes «por semana») (11 escenarios)
#   r14  céntimos de punta a punta (salario 452,317.48, mínimo 55,500.50, por la bienvenida): ₡96,816 en Tu plata, Hoy, el recibo y el paso 3 de Armá tu plan
#   r15  aguinaldo 0 en los 7 ejemplos (v7.64: en la hoja del ingreso); el 15 de noviembre Hoy pide «Tu aguinaldo» con el ejemplo
#   r16  el consejo del día va debajo del ahorro (v7.64: ya no está en Tu plata; va al final de Hoy, 6m.1 j)
#   r17  recorrido, paso 2: «Tu mes» y «Lo que te llega, menos lo que sale, es lo que te queda.»; ilumina la lista (no el número de arriba);
#        a 390 × 844 las 5 filas y el total dentro del marco (390, 360, 320 × 568; ES y EN)
#   r18  inglés: «Your month» una vez; «Money in each month» en la fila, el recibo de Hoy y la hoja del ingreso; sin «Take-home pay» ni «When you get paid»
#   r19  320 px (día y noche, ES y EN): nada se sale de la lista ni de la pantalla, ninguna palabra partida, «emergencia» entera
#   r20  R6 a solo «sin deudas con saldo»: con una deuda en ₡0 y dos con saldo, «Tus deudas» en dos filas (v7.70.2, 6t.1: «Pagado ✓» ₡50,000 y «Por pagar» ₡470,000; antes «Pagadas 1 de 3», 6n.4 a) y 41,292 en todas partes
#   r21  R6 a: «Pagadas este mes ✓» solo si lo pagado llega al pago al mes: ₡470,000 (más que los mínimos, menos que el plan) va sin ✓; 91,292
# Controles (lo que NO cambia con 6l R; pasan con 475c08b y tienen que seguir pasando):
#   rc1 lista (lo básico, gastos del año, número de arriba) y el recibo de Hoy con los mismos nombres  rc2 ahorro («Agregué» y «Apartado ✓»)
#   rc3 deudas con saldo (resta el pago al mes)  rc4 cuenta de hoy sin céntimos  rc5 aguinaldo (octubre no lo pide; el plan sale al anotarlo, v7.64: en la hoja del ingreso)
#   rc6 el consejo del día sigue en Hoy (v7.64: antes en Tu plata)  rc7 recorrido paso 1 («Lo que te queda»)  rc8 inglés de lo que no cambia  rc9 320 px sin desbordes en Hoy y Tu plata
#
# Uso:   CHROME=/ruta/chrome python rtest.py [carpeta-de-la-app]      (o APP=carpeta; sin nada: ../app)
#        SOLO=r09 python rtest.py     un solo caso (varios: SOLO=r09,r10; o un prefijo: SOLO=rc)
# Convención: claves «ok_*» deben ser verdaderas (lo que pide 6l R); «pre_*» también, pero solo dicen que la prueba pudo PREPARAR el caso
# (si una es falsa, el caso dice «NO SE PUDO PREPARAR»: no es una falla de 6l R, hay que mirar la prueba); «info_*» y lo demás solo se imprimen;
# «errores» deben estar vacíos.
# Reloj fijo: 3 de octubre de 2026, 10:00 de Costa Rica (zona America/Costa_Rica), salvo donde el caso dice otra fecha.
# Cómo se prepara: el estado se escribe a mano en este archivo (BASE = el ejemplo «base» de la app con aguinaldo 0) y se pone en localStorage
# desde una página del mismo origen que no es la app; la app se abre dos veces (la primera da los logros y sus avisos, que tapan clics).
# A veces, para PREPARAR, se usan funciones internas (S.tips, save(true), loadDemo en r15). Para LEER: la pantalla (DOM); S solo de apoyo.
# Esperas: después de cada toque, la prueba espera a que la página quede quieta (quieto()), no un tiempo fijo.
# Los números esperados salen de un modelo escrito aquí desde el spec (partes()), no de la app.
import asyncio, calendar, copy, datetime, functools, json, math, os, random, re, sys, threading, time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
from _pant781 import toca_afuera  # v7.81 · spec 6v.2 d: una pantalla completa no tiene afuera; se cierra con «‹ Atrás»
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTE = (sys.argv[1] if len(sys.argv) > 1 else os.environ.get('APP')) or os.path.join(AQUI, '..', 'app')
CHROME = os.environ.get('CHROME') or ('/opt/pw-browsers/chromium-1194/chrome-linux/chrome' if os.path.exists('/opt/pw-browsers/chromium-1194/chrome-linux/chrome') else None)
SOLO = os.environ.get('SOLO')
KEY = 'homecoming.v7.proto'
HOY = '2026-10-03T10:00:00-06:00'
HOY_D = datetime.date(2026, 10, 3)


def servir(carpeta):
    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    for _ in range(80):   # puerto al azar entre 20000 y 60000
        try:
            srv = ThreadingHTTPServer(('127.0.0.1', random.randint(20000, 60000)), functools.partial(H, directory=carpeta))
            break
        except OSError:
            continue
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


if FUENTE.startswith('http'):
    APP = FUENTE
    BASE_URL = FUENTE.rsplit('/', 1)[0] if FUENTE.endswith('.html') else FUENTE.rstrip('/')
else:
    _c = os.path.dirname(os.path.abspath(FUENTE)) if FUENTE.endswith('.html') else os.path.abspath(FUENTE)
    _S = servir(_c)
    BASE_URL = f'http://127.0.0.1:{_S.server_address[1]}'
    APP = BASE_URL + '/index.html'


# ---------- estados escritos a mano ----------
TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}
_BASE = {
    'lang': 'es', 'theme': 'auto', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True,
    'salary': 1450000, 'hours': 173, 'essentials': 800000, 'payday': 24, 'budget': 520000, 'method': 'snowball', 'planDone': True,
    'debts': [{'id': 'd1', 'name': 'Tarjeta BAC', 'type': 'card', 'balance': 620000, 'apr': 36, 'min': 55500, 'due': 5, 'ins': 0},
              {'id': 'd2', 'name': 'Préstamo del banco', 'type': 'loan', 'balance': 6400000, 'apr': 18, 'min': 165000, 'due': 15, 'ins': 0},
              {'id': 'd3', 'name': 'Carro', 'type': 'loan', 'balance': 9200000, 'apr': 11.5, 'min': 215000, 'due': 20, 'ins': 18000}],
    'fund': {'balance': 1800000, 'monthly': 60000, 'log': [{'id': 'f1', 'date': '2026-07-24', 'amount': 60000}, {'id': 'f2', 'date': '2026-08-24', 'amount': 60000},
                                                          {'id': 'f3', 'date': '2026-09-02', 'amount': -35000}, {'id': 'f4', 'date': '2026-09-24', 'amount': 60000}]},
    'yearly': [{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}, {'id': 'y2', 'name': 'Riteve', 'amount': 14500, 'month': 3},
               {'id': 'y3', 'name': 'Regalos de diciembre', 'amount': 120000, 'month': 12}],
    'aguinaldo': 0,
    'payments': [{'id': 'p1', 'debt': 'd2', 'date': '2026-08-15', 'total': 165000, 'interest': 98024, 'ins': 0},
                 {'id': 'p2', 'debt': 'd3', 'date': '2026-08-20', 'total': 215000, 'interest': 89200, 'ins': 18000},
                 {'id': 'p3', 'debt': 'd1', 'date': '2026-08-05', 'total': 140000, 'interest': 25569, 'ins': 0},
                 {'id': 'p4', 'debt': 'd2', 'date': '2026-09-15', 'total': 165000, 'interest': 97020, 'ins': 0},
                 {'id': 'p6', 'debt': 'd1', 'date': '2026-09-05', 'total': 140000, 'interest': 22136, 'ins': 0}],
    'toured': True, 'tips': TIPS}


def BASE(**k):
    e = copy.deepcopy(_BASE)
    for a, v in k.items():
        e[a] = v
    return e


def SIN_SALDO(pagos=(), **k):
    """el ejemplo base con las 3 deudas ya en ₡0 (R6): los pagos de agosto y setiembre (antes del 24) siguen, más los que diga el caso"""
    e = BASE(**k)
    for d in e['debts']:
        d['balance'] = 0
    e['payments'] += [dict({'interest': 0, 'ins': 0}, **p) for p in pagos]
    return e


def UNA_DEUDA():
    e = BASE(budget=215000, payments=[])
    e['debts'] = [d for d in e['debts'] if d['id'] == 'd3']
    return e


def DOLARES(**k):
    e = BASE(cur='$', salary=2500, essentials=1200, budget=600, yearly=[], payments=[], **k)
    e['debts'] = [{'id': 'u1', 'name': 'Card', 'type': 'card', 'balance': 5000, 'apr': 30, 'min': 150, 'due': 5, 'ins': 0},
                  {'id': 'u2', 'name': 'Loan', 'type': 'loan', 'balance': 8000, 'apr': 18, 'min': 200, 'due': 15, 'ins': 0}]
    e['fund'] = {'balance': 600, 'monthly': k.get('fondo', 50), 'log': []}
    e.pop('fondo', None)
    return e


def CUOTAS():
    e = BASE(salary=750000, essentials=430000, payday=30, budget=195000, payments=[],
             yearly=[{'id': 'y1', 'name': 'Útiles escolares', 'amount': 60000, 'month': 2}])
    e['fund'] = {'balance': 20000, 'monthly': 10000, 'log': []}
    e['debts'] = [{'id': 'k1', 'name': 'Tarjeta de crédito', 'type': 'card', 'balance': 1200000, 'apr': 36, 'min': 60000, 'due': 15, 'ins': 0},
                  {'id': 'k2', 'name': 'Celular', 'type': 'cuotas', 'balance': 560000, 'apr': 0, 'min': 40000, 'due': 5, 'ins': 0},
                  {'id': 'k3', 'name': 'Refri', 'type': 'cuotas', 'balance': 420000, 'apr': 0, 'min': 35000, 'due': 5, 'ins': 0},
                  {'id': 'k4', 'name': 'Zapatos', 'type': 'cuotas', 'balance': 75000, 'apr': 0, 'min': 15000, 'due': 28, 'ins': 0},
                  {'id': 'k5', 'name': 'Lentes', 'type': 'cuotas', 'balance': 200000, 'apr': 0, 'min': 25000, 'due': 20, 'ins': 0}]
    return e


def con_fondo(e, monthly):
    e = copy.deepcopy(e); e['fund']['monthly'] = monthly; return e


# ---------- el modelo (spec 6l R, «La cuenta cuadra siempre»), escrito aquí ----------
def jsround(x):   # Math.round de JS (money()): ,5 hacia arriba; round() de Python redondea al par
    return math.floor(x + 0.5)


def ultimo_dia_pago(hoy, dia):
    def mk(y, m):
        y += (m - 1) // 12; m = (m - 1) % 12 + 1
        return datetime.date(y, m, min(dia, calendar.monthrange(y, m)[1]))
    u = mk(hoy.year, hoy.month)
    return u if u <= hoy else mk(hoy.year, hoy.month - 1)


def dias_del_periodo(hoy, dia):
    u = ultimo_dia_pago(hoy, dia)
    y, m = (u.year + 1, 1) if u.month == 12 else (u.year, u.month + 1)
    return (datetime.date(y, m, min(dia, calendar.monthrange(y, m)[1])) - u).days


def partes(e, hoy=HOY_D):
    """las cinco partes, cada una redondeada como money(); la de deudas sigue R6 (a)"""
    inc, ess = jsround(e['salary']), jsround(e['essentials'])
    if any(d['balance'] > .005 for d in e['debts']):
        deu = jsround(e['budget'])
    else:
        u = ultimo_dia_pago(hoy, e['payday']).isoformat()
        deu = jsround(sum(p['total'] for p in e['payments'] if not p.get('extra') and u <= p['date'] <= hoy.isoformat()))
    fon = jsround(e['fund'].get('monthly') or 0)
    yr = sum(0 if (y.get('once') and y.get('paid')) else jsround(y['amount'] / 12) for y in e['yearly'])
    return {'ingreso': inc, 'basico': ess, 'deudas': deu, 'ahorro': fon, 'anio': yr, 'total': inc - ess - deu - fon - yr}


# ---------- lo que la prueba lee de la pantalla (se carga en cada página; no toca la app) ----------
RT_JS = r"""
window.__rt=(()=>{
const N=s=>String(s==null?'':s).replace(/[   ]/g,' ').replace(/\s+/g,' ').trim();
const MRE=/([−\-–]\s*)?([₡$])\s*(-?)(\d[\d,]*(?:\.\d+)?)/;
const dinero=s=>{const m=N(s).match(MRE);if(!m)return null;const v=Number(m[4].replace(/,/g,''));return (m[1]||m[3])?-v:v;};
const TIT=/^(tu mes|your month)$/i;
const nodos=r=>{if(!r)return '';const o=[];const w=document.createTreeWalker(r,NodeFilter.SHOW_TEXT);for(let n=w.nextNode();n;n=w.nextNode()){const x=N(n.nodeValue);if(x)o.push(x);}return o.join('\n');};
const vis=e=>!!e&&e.getClientRects().length>0&&getComputedStyle(e).visibility!=='hidden';
const caja=e=>{if(!e)return null;const q=e.getBoundingClientRect();return [q.left,q.top,q.right,q.bottom];};
/* la lista: la tarjeta de Tu plata cuyo título es «Tu mes» / «Your month»; si no hay, la de hoy (#payOrder) */
const lista=()=>{const v=document.getElementById('view');if(!v)return null;for(const c of v.querySelectorAll('section,.card')){const e=c.querySelector('.eyebrow,h2,h3');if(e&&TIT.test(N(e.textContent)))return c;}return document.getElementById('payOrder');};
const titulo=L=>{const e=L&&L.querySelector('.eyebrow,h2,h3');return e?N(e.textContent):null;};
const etiqueta=b=>{const n=b.querySelector('.name')||b;for(const ch of n.childNodes){if(ch.nodeType===1&&(/^(SMALL|SVG)$/i.test(ch.tagName)||ch.classList.contains('amt')||ch.classList.contains('chev')))continue;const s=N(ch.textContent);if(s)return s;}return '';};
const filas=(L=lista())=>L?[...L.querySelectorAll('button,[role=button],a[href]')].filter(b=>vis(b)&&!b.parentElement.closest('button')).map(b=>{const a=b.querySelector('.amt');const sm=b.querySelector('small');
  let m=a?dinero(a.textContent):null;if(m==null&&!a){const lab=etiqueta(b);const rest=N(b.textContent).replace(lab,'');const all=[...rest.matchAll(new RegExp(MRE.source,'g'))];m=all.length?dinero(all[all.length-1][0]):null;}
  return {el:b,label:etiqueta(b),sub:sm?N(sm.textContent):'',amt:a?N(a.textContent):'',monto:m==null?null:Math.abs(m) /* spec 6l T6 · las salidas llevan «−»: el monto de la fila se lee sin signo */,texto:N(b.textContent),caja:caja(b)};}):[];
const TRE=/^(Lo que te queda|No alcanza por|What you have left|Short by)\s*:?\s*[−\-]?\s*[₡$]\s*-?\d[\d,]*\s*›?$/i;
const total=(L=lista())=>{if(!L)return null;const c=[...L.querySelectorAll('*')].filter(e=>TRE.test(N(e.textContent)));const d=c.filter(e=>!c.some(o=>o!==e&&e.contains(o)));const e=d[d.length-1];if(!e)return null;
  const t=N(e.textContent),neg=/^(No alcanza|Short by)/i.test(t),v=dinero(t);return {el:e,texto:t,valor:v==null?null:(neg?-Math.abs(v):Math.abs(v)),caja:caja(e)};};
const tarjeta=re=>{const v=document.getElementById('view');if(!v)return null;for(const c of v.querySelectorAll('section,.card')){const e=c.querySelector('.eyebrow,h2');if(e&&re.test(N(e.textContent)))return c;}return null;};
const tarjetaArriba=()=>document.getElementById('moneyCard')||tarjeta(/^(Lo que te queda|No alcanza por|What you have left|Short by)$/i);
const numArriba=()=>{const c=tarjetaArriba();return c?c.querySelector('.big'):null;};
const arriba=()=>{const c=tarjetaArriba();if(!c)return null;const b=c.querySelector('.big');if(!b)return null;const eb=N((c.querySelector('.eyebrow')||{}).textContent);const v=dinero(b.textContent);return v==null?null:(/no alcanza|short by/i.test(eb)?-Math.abs(v):Math.abs(v));};
const hoy=()=>{const c=document.getElementById('untilCard');if(!c)return null;const d=c.querySelector('.dato')||c;const t=N(d.textContent),v=dinero(t);return v==null?null:(/no alcanza|short by/i.test(t)?-Math.abs(v):Math.abs(v));};
const abierta=()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open');};
const hoja=()=>{const b=document.getElementById('sheetBody');const eb=N(b&&(b.querySelector('.eyebrow')||{}).textContent);
  return {abierta:abierta(),h3:N(b&&(b.querySelector('h3')||{}).textContent),eyebrow:eb,recibo:abierta()&&(!!(b&&b.querySelector('.receipt'))||/^(Hasta que te paguen|Until payday)$/i.test(eb)),texto:N(b&&b.textContent),nodos:nodos(b)};};
const recibo=()=>{if(!abierta())return null;const sb=document.getElementById('sheetBody'),r=sb.querySelector('.receipt');if(!r)return null;const h=N((sb.querySelector('h3')||{}).textContent);
  const fs=[...r.querySelectorAll('.rc-row')].map(x=>({lab:N((x.querySelector('span')||{}).textContent),val:dinero((x.querySelector('strong')||{}).textContent)}));
  const tt=r.querySelector('.tot'),tl=tt?N((tt.querySelector('span')||{}).textContent):'',tv=tt?dinero((tt.querySelector('strong')||{}).textContent):null;
  const neg=s=>/no alcanza|short by/i.test(s);const ti=dinero(h);
  return {eyebrow:N((sb.querySelector('.eyebrow')||{}).textContent),h3:h,titulo:ti==null?null:(neg(h)?-Math.abs(ti):Math.abs(ti)),filas:fs,totalLab:tl,total:tv==null?null:(neg(tl)?-Math.abs(tv):Math.abs(tv)),
    resta:fs.length?fs.reduce((a,x,i)=>a+(i===0?x.val:-Math.abs(x.val||0)),0):null};};
const pestana=()=>{const o=document.querySelector('.tabs .tab.on,.tabs [aria-current=page],.tabs [aria-selected=true]');return o?o.dataset.tab:null;};
/* los botones de la pestaña abierta, en orden: 'todos' (todo lo que se toca, salvo «¿Cómo funciona esta pantalla?») o 'puertas' (las de door() y lo que termina en ›) */
const AYUDA=/^(¿Cómo funciona esta pantalla\?|How does this screen work\?)/i;
const botones=cual=>{const v=document.getElementById('view');if(!v)return [];return [...v.querySelectorAll('button,[role=button],a[href],summary')].filter(b=>vis(b)&&!b.disabled&&!(b.parentElement&&b.parentElement.closest('button'))
  &&b.dataset.action!=='tour'&&!AYUDA.test(N(b.textContent))&&(cual!=='puertas'||b.classList.contains('door')||/›$/.test(N(b.textContent))));};
/* renglones de texto de un elemento (cada línea cuenta una vez) */
const renglones=el=>{const cs=[];const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);for(let n=w.nextNode();n;n=w.nextNode()){if(!n.nodeValue.trim())continue;const g=document.createRange();g.selectNodeContents(n);for(const q of g.getClientRects()){if(q.width>0&&q.height>0){const c=(q.top+q.bottom)/2;if(!cs.some(x=>Math.abs(x-c)<4))cs.push(c);}}}return cs.length;};
/* renglones de la etiqueta de una fila: el nodo de texto que dice la etiqueta, donde esté */
const renglonesEtiqueta=(el,re)=>{const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);for(let n=w.nextNode();n;n=w.nextNode()){if(!re.test(N(n.nodeValue)))continue;const g=document.createRange();g.selectNodeContents(n);const cs=[];
  [...g.getClientRects()].filter(q=>q.width>0&&q.height>0).forEach(q=>{const c=(q.top+q.bottom)/2;if(!cs.some(x=>Math.abs(x-c)<4))cs.push(c);});return cs.length;}return null;};
/* renglones de una fila: la columna del monto (el monto, «al mes» / «a month» o «lo que puedas» / «what you can») y la otra (etiqueta y subtítulo); la fila tiene los de la más alta */
const renglonesFila=el=>{const map=[];let t='';const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);for(let n=w.nextNode();n;n=w.nextNode()){for(let i=0;i<n.nodeValue.length;i++)map.push([n,i]);t+=n.nodeValue;}
  const der=new Set(),marca=m=>{if(m)for(let i=m.index;i<m.index+m[0].length;i++)der.add(i);};const mm=t.match(/−?[₡$]\s*\d[\d,]*(\.\d+)?/);marca(mm); /* spec 6l T6 · el «−» es del monto */
  const am=t.match(/\b(al|a)[\s ]+(mes|month)\b/);if(am&&mm&&am.index>mm.index)marca(am);marca(t.match(/lo que puedas|what you can/i));
  const cI=[],cD=[];for(let i=0;i<t.length;i++){if(/[\s ›]/.test(t[i]))continue;const g=document.createRange();g.setStart(map[i][0],map[i][1]);g.setEnd(map[i][0],map[i][1]+1);const q=[...g.getClientRects()].filter(r=>r.width>0&&r.height>0)[0];if(!q)continue;
    const c=(q.top+q.bottom)/2,L=der.has(i)?cD:cI;if(!L.some(x=>Math.abs(x-c)<4))L.push(c);}
  return {etiqueta_y_subtitulo:cI.length,monto:cD.length,renglones:Math.max(cI.length,cD.length)};};
/* palabras partidas en dos renglones dentro de root */
const partidas=root=>{const out=[];if(!root)return out;const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);for(let n=w.nextNode();n;n=w.nextNode()){const s=n.nodeValue,re=/[^\s ]+/g;let m;
  while((m=re.exec(s))){const g=document.createRange();g.setStart(n,m.index);g.setEnd(n,m.index+m[0].length);const cs=[];[...g.getClientRects()].filter(q=>q.width>0&&q.height>0).forEach(q=>{const c=(q.top+q.bottom)/2;if(!cs.some(x=>Math.abs(x-c)<4))cs.push(c);});if(cs.length>1)out.push(m[0]);}}return out;};
/* el monto y «al mes» / «a month» en un elemento: ¿en qué renglón queda cada uno? */
const montoAlMes=el=>{const ns=[],map=[];let t='';const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);for(let n=w.nextNode();n;n=w.nextNode()){for(let i=0;i<n.nodeValue.length;i++)map.push([n,i]);t+=n.nodeValue;}
  const mm=t.match(/[₡$]\s*\d[\d,]*/),am=t.match(/\b(al|a)[\s ]+(mes|month)\b/);if(!mm||!am||am.index<mm.index)return {texto:N(t),monto:!!mm,alMes:!!am};
  const ct=(a,b)=>{const s=[];for(let i=a;i<b;i++){if(/[\s ]/.test(t[i]))continue;const g=document.createRange();g.setStart(map[i][0],map[i][1]);g.setEnd(map[i][0],map[i][1]+1);const q=[...g.getClientRects()].filter(r=>r.width>0)[0];if(q){const c=(q.top+q.bottom)/2;if(!s.some(x=>Math.abs(x-c)<4))s.push(c);}}return s;};
  const tm=ct(mm.index,mm.index+mm[0].length),ta=ct(am.index,am.index+am[0].length);
  return {texto:N(t),monto:true,alMes:true,renglonesMonto:tm.length,renglonesAlMes:ta.length,alMesAbajo:tm.length===1&&ta.length===1&&ta[0]>tm[0]+4};};
/* signos «−» delante (o detrás) de un monto, en las filas y el total de la lista */
const signos=(L=lista())=>{const T=total(L),xs=filas(L).map(f=>f.texto).concat(T?[T.texto]:[]);return xs.filter(s=>/[−–\-]\s*[₡$]|[₡$]\s*[−–\-]\s*\d/.test(s));};
/* las rayas de la lista: bordes visibles, <hr>, barritas de hasta 6 px y ::before/::after; [y, grueso]. Devuelve la más gruesa entre la última fila y
   el texto del total, y la más gruesa entre dos filas seguidas (mida donde mida la app la raya: en el total, en lo que lo envuelve o en la fila de arriba) */
const alfa=c=>{if(!c||c==='transparent')return 0;const m=c.match(/rgba?\(([^)]+)\)/);if(!m)return 1;const p=m[1].split(/[\s,\/]+/).filter(Boolean);return p.length>=4?parseFloat(p[3]):1;};
const rayas=(L=lista())=>{if(!L)return null;const T=total(L),fs=filas(L);if(!T||!fs.length)return null;const Lw=L.getBoundingClientRect().width,ls=[];
  const lado=(cs,s)=>{const w=parseFloat(cs['border'+s+'Width'])||0;return w>0&&!/none|hidden/.test(cs['border'+s+'Style'])&&alfa(cs['border'+s+'Color'])>0?w:0;};
  for(const e of [L,...L.querySelectorAll('*')]){const r=e.getBoundingClientRect();if(!(r.width>0))continue;const cs=getComputedStyle(e);
    const a=lado(cs,'Top'),b=lado(cs,'Bottom');if(a)ls.push([r.top+a/2,a]);if(b)ls.push([r.bottom-b/2,b]);
    if(e.tagName==='HR')ls.push([(r.top+r.bottom)/2,Math.max(r.height,a+b)]);
    else if(r.height>0&&r.height<=6&&r.width>=0.4*Lw&&alfa(cs.backgroundColor)>0)ls.push([(r.top+r.bottom)/2,r.height]);
    for(const ps of ['::before','::after']){const p=getComputedStyle(e,ps);if(!p.content||p.content==='none'||p.content==='normal'||p.display==='none')continue;
      const h=parseFloat(p.height)||0,w=Math.max(h>0&&h<=6&&alfa(p.backgroundColor)>0?h:0,lado(p,'Top'),lado(p,'Bottom'));if(w)ls.push([ps==='::before'?r.top:r.bottom,w]);}}
  const g=document.createRange();g.selectNodeContents(T.el);const tq=[...g.getClientRects()].filter(q=>q.width>0&&q.height>0);const tt=tq.length?Math.min(...tq.map(q=>q.top)):T.caja[1];
  const mid=fs.map(f=>(f.caja[1]+f.caja[3])/2),en=(a,b)=>Math.max(0,...ls.filter(x=>x[0]>=a-0.5&&x[0]<=b+0.5).map(x=>x[1]));
  let fil=0;for(let i=0;i+1<mid.length;i++)fil=Math.max(fil,en(mid[i],mid[i+1]));
  return {total:en(mid[mid.length-1],tt),filas:fil};};
const marco=()=>{const a=document.querySelector('.tour-c0'),z=document.querySelector('.tour-c3');if(a&&z&&a.getClientRects().length){const p=a.getBoundingClientRect(),q=z.getBoundingClientRect();return [p.left,p.top,q.right,q.bottom];}
  const h=document.getElementById('tourHole');if(!h)return null;const r=h.getBoundingClientRect();return [r.left-3,r.top-3,r.right+3,r.bottom+3];};
const marcar=(el,k,centrar=true)=>{document.querySelectorAll('[data-rt="'+k+'"]').forEach(e=>e.removeAttribute('data-rt'));if(!el)return false;el.setAttribute('data-rt',k);if(centrar)el.scrollIntoView({block:'center',behavior:'instant'});return true;};
/* para esperar a que la página quede quieta: lo que se mueve (página, hoja, recorrido, pestaña, animaciones con fin) */
const foto=()=>{const s=document.getElementById('sheet'),t=document.getElementById('tour'),v=document.getElementById('view'),sb=document.getElementById('sheetBody');const r=e=>{if(!e||!e.getClientRects().length)return null;const q=e.getBoundingClientRect();return [Math.round(q.top),Math.round(q.left),Math.round(q.height)];};
  let a=0;try{a=document.getAnimations().filter(x=>{if(x.playState!=='running')return false;const ti=x.effect&&x.effect.getComputedTiming();return !!ti&&isFinite(ti.endTime);}).length;}catch(e){}
  const m=marco();return JSON.stringify([Math.round(scrollY),s&&s.className,r(sb),r(t),m&&m.map(Math.round),r(v),v&&getComputedStyle(v).opacity,a,pestana(),N((document.getElementById('tourT')||{}).textContent)]);};
return {N,nodos,dinero,lista,titulo,filas,total,tarjeta,tarjetaArriba,numArriba,arriba,hoy,hoja,abierta,recibo,pestana,botones,renglones,renglonesEtiqueta,renglonesFila,partidas,montoAlMes,signos,rayas,marco,marcar,caja,vis,foto};})();
"""

# v7.65 · spec 6n.4 d (L32 2c): la fila del ahorro se llama «Ahorro de emergencia» / «Emergency savings» (antes «Apartá tu ahorro de emergencia»)
ROWS_ES = ['Te llega al mes', 'Lo básico', 'Tus deudas', 'Ahorro de emergencia', 'Gastos del año']
FONDO_RE = r'^(Ahorro de emergencia|Emergency savings)$'
DEUDAS_RE = r'^(Tus deudas|Your debts)$'
INGRESO_RE = r'^(Te llega al mes|Money in each month|Monthly income)$'
# las filas del recibo de Hoy (6l R: «No entra: nombres nuevos en el recibo»; en inglés solo cambia la primera)
RECIBO_ES = ['Te llega al mes', 'Lo básico (tu cálculo)', 'Pago a deudas', 'Ahorro', 'Gastos del año (una parte cada mes)']
RECIBO_EN = ['Money in each month', 'Essentials (your estimate)', 'Debt payments', 'Savings', 'Yearly costs (a share each month)']
PRE = []   # lo que no se pudo preparar en el caso que corre (lo llena nueva())


# ---------- ayudas ----------
async def esperar(pg, ms=450):
    await pg.wait_for_timeout(ms)


async def quieto(pg, min_ms=200, max_ms=4000):
    """espera a que la página deje de moverse: la misma foto (página, hoja, recorrido, pestaña, animaciones con fin) 4 veces seguidas, cada 70 ms.
       min_ms: lo mínimo (para que lo que empieza con un setTimeout ya haya empezado). max_ms: después de eso sigue igual (no es falla)."""
    await pg.wait_for_timeout(min_ms)
    fin = time.monotonic() + (max_ms - min_ms) / 1000
    ant, igual = None, 0
    while time.monotonic() < fin:
        f = await pg.evaluate("__rt.foto()")
        igual = igual + 1 if f == ant else 0
        ant = f
        if igual >= 4:
            return True
        await pg.wait_for_timeout(70)
    return False


def vigilar(pg, errs):
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)


async def ir(pg, tab):
    await pg.click(f'.tabs [data-tab={tab}]'); await quieto(pg, 250, 3000)


async def cerrar_hoja(pg):
    """como una persona: toca lo oscuro de arriba hasta que no quede hoja (una hoja puede volver a la de atrás)"""
    for _ in range(6):
        if not await pg.evaluate("__rt.abierta()"):
            return
        await toca_afuera(pg, position={'x': 150, 'y': 8}); await quieto(pg, 200, 3000)


async def cargado(pg, e):
    """el estado que la prueba escribió es el que la app abrió (apoyo: S)"""
    return await pg.evaluate("([s,b,n])=>typeof S==='object'&&S.salary===s&&S.essentials===b&&S.debts.length===n", [e['salary'], e['essentials'], len(e['debts'])])


async def tocar(pg, js_el, k='x', espera=700, centrar=True):
    """marca el elemento que devuelve js_el (expresión JS), lo centra en la pantalla (si centrar) y lo toca con un clic de verdad; después espera a que
       la página quede quieta (como mínimo un tercio de «espera», como mucho 4 veces «espera» o 3 s). False si no está o no se puede tocar."""
    ok = await pg.evaluate(f"(()=>{{const el=({js_el});return __rt.marcar(el||null,'{k}',{'true' if centrar else 'false'});}})()")
    if not ok:
        return False
    await quieto(pg, 60, 1500)
    try:
        await pg.click(f'[data-rt="{k}"]', timeout=4000)
    except Exception:
        return False
    await quieto(pg, max(150, espera // 3), max(3000, espera * 4))
    return True


def fila_js(regex):
    return f"__rt.filas().map(f=>f.el)[__rt.filas().findIndex(f=>new RegExp({json.dumps(regex)},'i').test(f.label))]"


async def fila(pg, regex):
    return await pg.evaluate(f"(()=>{{const f=__rt.filas().find(f=>new RegExp({json.dumps(regex)},'i').test(f.label));return f?{{label:f.label,sub:f.sub,amt:f.amt,monto:f.monto,texto:f.texto}}:null}})()")


async def leer_lista(pg):
    """la lista de Tu plata: filas (etiqueta, subtítulo, monto) y el total; ingreso − filas"""
    return await pg.evaluate("""(()=>{const L=__rt.lista();const fs=__rt.filas(L).map(f=>({label:f.label,sub:f.sub,monto:f.monto,texto:f.texto}));const T=__rt.total(L);
      const ing=fs.find(f=>/^(Te llega al mes|Money in each month|Monthly income)$/i.test(f.label));
      const resta=ing&&ing.monto!=null?fs.filter(f=>f!==ing).reduce((a,f)=>a-(f.monto==null?0:Math.abs(f.monto)),ing.monto):null;
      return {titulo:__rt.titulo(L),filas:fs,ingreso:ing?ing.monto:null,resta,total:T?T.valor:null,totalTexto:T?T.texto:null,arriba:__rt.arriba(),signos:__rt.signos(L)};})()""")


async def leer_hoy_y_recibo(pg):
    """Hoy: el número de «Hasta que te paguen»; después abre el recibo con su enlace y lo lee (con su «por día»)"""
    await ir(pg, 'today')
    h = await pg.evaluate("__rt.hoy()")
    rec = None
    if await tocar(pg, "document.querySelector('#view [data-action=until]')", 'until'):
        rec = await pg.evaluate("(()=>{const r=__rt.recibo();if(r){const m=__rt.hoja().texto.match(/(unos|about) ([₡$][\\d,]+) (por día|a day)/);r.por_dia=m?__rt.dinero(m[2]):null;}return r})()")
    await cerrar_hoja(pg)
    return h, rec


async def leer_todo(pg):
    await ir(pg, 'savings')
    L = await leer_lista(pg)
    # v7.66 · spec 6o.1 (C7): «Por semana» se fue; en su lugar la cajita «Por día» de Tu mes (#mnDay), «unos ₡X»
    sem = await pg.evaluate("(()=>{const c=document.querySelector('#view #mnDay .num');const m=c?__rt.N(c.textContent).match(/(unos |about )?([₡$][\\d,]+)/):null;return m?__rt.dinero(m[2]):null})()")   # v7.70, 6q.8 1 A: la cajita va sin «unos"
    h, rec = await leer_hoy_y_recibo(pg)
    await ir(pg, 'savings')
    return {'lista': L, 'hoy': h, 'recibo': rec, 'por_dia': (rec or {}).get('por_dia'), 'por_semana': sem}


def cuadra(t, esperado):
    """todas las partes de la pantalla dan el total del modelo"""
    L, rec = t['lista'], t['recibo'] or {}
    vals = {'lista_resta': L['resta'], 'lista_total': L['total'], 'arriba': L['arriba'], 'hoy': t['hoy']}   # spec 6l T6 opción A: el recibo de Hoy se quitó (antes recibo_titulo, recibo_total, recibo_resta)
    malos = {k: v for k, v in vals.items() if v != esperado}
    return not malos, malos


async def limpiar(pg):
    """después de tocar un botón: cierra la hoja; si quedó el recorrido o Armá tu plan encima, los cierra con sus propios botones"""
    await cerrar_hoja(pg)
    for sel in ('#tourSkip', '[data-action=wiz-exit]'):
        loc = pg.locator(sel)
        if await loc.count() and await loc.first.is_visible():
            try:
                await loc.first.click(timeout=3000); await quieto(pg, 200, 3000)
            except Exception:
                pass
    await cerrar_hoja(pg)


async def recorrer(pg, tb, cual):
    """toca, uno por uno, cada botón de la pestaña tb (cual: 'todos' o 'puertas'; nunca «¿Cómo funciona esta pantalla?») y anota qué abre:
       la hoja (título, eyebrow, si es el recibo y su texto), la pestaña en que queda y, si quedó otra cosa encima, su texto"""
    await ir(pg, tb)
    n = await pg.evaluate(f"__rt.botones('{cual}').length")
    out = []
    for i in range(n):
        await ir(pg, tb)
        lab = await pg.evaluate(f"(()=>{{const b=__rt.botones('{cual}')[{i}];return b?__rt.N(b.textContent).slice(0,60):null}})()")
        if lab is None:
            continue
        r = {'boton': lab, 'tocado': await tocar(pg, f"__rt.botones('{cual}')[{i}]", 'rb')}
        r['pestana'] = await pg.evaluate("__rt.pestana()")
        if await pg.evaluate("__rt.abierta()"):
            h = await pg.evaluate("__rt.hoja()")
            r.update({'h3': h['h3'], 'eyebrow': h['eyebrow'], 'recibo': h['recibo'], 'nodos': h['nodos']})
        else:
            r['encima'] = await pg.evaluate("(()=>{const w=[...document.querySelectorAll('.wiz,#tour')].find(__rt.vis);return w?__rt.nodos(w):null})()")
        out.append(r)
        await limpiar(pg)
    return out


# ---------- R1: «Tu mes» ----------
async def r01(nueva):
    """(R1 a) La lista se llama «Tu mes», sin bajada, y reemplaza «Cuando te pagan, en este orden». «Tu mes» nombra un solo lugar, la lista de Tu plata:
       ni pestaña, ni hoja, ni enlace «Ver tu mes ›». Fuera del recorrido, «tu mes» (sin distinguir mayúsculas, palabra entera) sale UNA vez:
       se cuenta en las 4 pestañas, en lo que abre cada botón de Tu plata y en lo que abre cada puerta de Hoy (el recibo incluido)."""
    e = BASE(); ctx, pg, errs = await nueva(estado=e); R = {}
    await ir(pg, 'savings')
    R['lista'] = await pg.evaluate("""(()=>{const L=__rt.lista();if(!L)return null;const e=L.querySelector('.eyebrow,h2,h3');let s=e?e.nextElementSibling:null;
      /* v8 · spec 6v8.1 fila 35, punto 4 a (voto de Wil, 14 nov): el rótulo de la columna («% de lo que te llega») va en el MISMO renglón del título, a la derecha;
         no es bajada. Se salta solo si su borde de arriba está a 2 px o menos del del título; si baja a otro renglón, cuenta como bajada y falla. */
      let rotDy=null;if(s&&s.matches('.tp-rot')&&e){rotDy=Math.round(s.getBoundingClientRect().top-e.getBoundingClientRect().top-(parseFloat(getComputedStyle(e).paddingTop)||0));if(Math.abs(rotDy)<=2)s=s.nextElementSibling;}
      return {rotDy,titulo:__rt.titulo(L),siguiente:s?(s.tagName+' '+__rt.N(s.textContent).slice(0,50)):null,sigEsFila:!!s&&(s.matches('button,[role=button],a[href]')||(!s.matches('p')&&!!s.querySelector('button,[role=button]')))}})()""")
    R['ok_titulo_tu_mes'] = bool(R['lista']) and R['lista']['titulo'] == 'Tu mes'
    R['ok_sin_bajada'] = bool(R['lista']) and R['lista']['sigEsFila']
    textos = {}
    for tb in ('today', 'debts', 'savings', 'progress'):
        await ir(pg, tb); textos['pestaña ' + tb] = await pg.evaluate("__rt.nodos(document.getElementById('view'))")
    abre = {'savings': await recorrer(pg, 'savings', 'todos'), 'today': await recorrer(pg, 'today', 'puertas')}
    for tb, rs in abre.items():
        for r in rs:
            txt = r.get('nodos') or r.get('encima')
            if txt:
                textos[f'{tb} › «{r["boton"]}» → {r.get("h3") or "encima"}'] = txt
    cuenta = {k: len(re.findall(r'(?<!\w)tu mes(?!\w)', v or '', re.I)) for k, v in textos.items()}
    R['info_botones_tocados'] = {tb: [r['boton'] for r in rs] for tb, rs in abre.items()}
    R['tu_mes_por_lugar'] = {k: v for k, v in cuenta.items() if v}
    R['ok_un_solo_tu_mes'] = sum(cuenta.values()) == 1 and cuenta.get('pestaña savings') == 1
    R['ok_sin_cuando_te_pagan_en_este_orden'] = not any('Cuando te pagan, en este orden' in (v or '') for v in textos.values())
    R['ok_sin_un_orden_sencillo'] = not any('Un orden sencillo para que la plata alcance' in (v or '') for v in textos.values())
    R['errores'] = errs; await ctx.close(); return R


# ---------- R2: «Ver de dónde sale ›» ----------
async def r02(nueva):
    """(R2) Tu plata no tiene «Ver de dónde sale ›» y ningún botón de Tu plata abre el recibo («La lista ya es la cuenta»), se llame como se llame;
       la pestaña Hoy lo conserva y abre el recibo."""
    e = BASE(); ctx, pg, errs = await nueva(estado=e); R = {}
    await ir(pg, 'savings')
    R['tu_plata'] = await pg.evaluate("(()=>{const v=document.getElementById('view');return {enlaces_al_recibo:v.querySelectorAll('[data-action=until]').length,texto:/Ver de dónde sale/.test(v.textContent)}})()")
    R['ok_tu_plata_sin_ver_de_donde_sale'] = R['tu_plata']['enlaces_al_recibo'] == 0 and not R['tu_plata']['texto']
    rs = await recorrer(pg, 'savings', 'todos')
    R['info_botones_tocados'] = [r['boton'] for r in rs]
    R['abren_el_recibo'] = [r['boton'] for r in rs if r.get('recibo')]
    R['ok_ningun_boton_de_tu_plata_abre_el_recibo'] = len(rs) > 0 and not R['abren_el_recibo']
    await ir(pg, 'today')
    # v7.64 · spec 6m.1 f 2 y g: «Ver de dónde sale ›» se fue de Hoy; la puerta se conserva: la cajita «Hasta tu día de pago» es ella misma el botón (data-action=until, 6m.2 a) y lleva a «Tu mes»
    R['hoy_enlace'] = await pg.evaluate("(()=>{const d=document.querySelector('#untilCard[data-action=until]');return d?__rt.N(d.textContent):null})()")
    R['ok_hoy_lo_conserva'] = bool(R['hoy_enlace']) and 'Ver de dónde sale' not in R['hoy_enlace'] and 'Ver de dónde sale' not in await pg.evaluate("__rt.N(document.getElementById('view').textContent)")
    abrio = await tocar(pg, "document.querySelector('#untilCard[data-action=until]')", 'u', 1500)
    # spec 6l T6 opción A (cambia R2): el recibo se quitó; «Ver de dónde sale ›» lleva a «Tu mes» en Tu plata (antes ok_hoy_abre_el_recibo)
    R['ok_hoy_lleva_a_tu_mes'] = abrio and not await pg.evaluate("__rt.abierta()") and await pg.evaluate("__rt.pestana()") == 'savings' and await pg.evaluate("__rt.titulo(__rt.lista())") == 'Tu mes'
    R['errores'] = errs; await ctx.close(); return R


# ---------- R1/R3: orden de las filas ----------
async def r03(nueva):
    """(6l R, «Filas, de arriba abajo») Te llega al mes · Lo básico · Tus deudas · Apartá tu ahorro de emergencia · Gastos del año; «Te llega al mes»
       con lo que te llega (₡1,450,000) y, al final, el total. La lista empieza con «Te llega al mes» (las tres cosas de D).
       «No entra: … signos «−»»: ninguna fila ni el total llevan «−» junto al monto (también con «No alcanza por»)."""
    e = BASE(); ctx, pg, errs = await nueva(estado=e); R = {}
    await ir(pg, 'savings')
    L = await leer_lista(pg)
    R['filas'] = [f['label'] for f in L['filas']]
    R['ok_orden'] = R['filas'] == ROWS_ES
    R['ok_empieza_con_te_llega_al_mes'] = bool(L['filas']) and L['filas'][0]['label'] == 'Te llega al mes' and L['filas'][0]['monto'] == 1450000
    # v8 · spec 6v8.1 fila 35: la última fila de «Tu mes», «Lo que te queda» (#mnTot), sale de la pantalla porque el número ya está en la franja.
    # Antes: el total iba al final de la lista (ok_total_al_final). Ahora: no se ve, y su número es el de arriba.
    R['ok_total_fuera_y_es_el_de_arriba'] = await pg.evaluate("""(()=>{const T=__rt.total();return !!T&&T.valor===__rt.arriba()&&(()=>{const t=document.getElementById('mnTot');return !!t&&t.classList.contains('tp-fuera')&&t.getClientRects().length===0})()})()""")
    R['ok_lo_basico_800000'] = any(f['label'] == 'Lo básico' and f['monto'] == 800000 for f in L['filas'])
    R['info_lo_basico_mismo_subtitulo'] = any(f['label'] == 'Lo básico' and f['sub'] == 'Casa, comida, pasajes y recibos' for f in L['filas'])
    R['signos'] = L['signos']
    await ctx.close()
    e2 = BASE(essentials=950000); ctx, pg, errs2 = await nueva(estado=e2)
    await ir(pg, 'savings')
    L2 = await leer_lista(pg)
    R['signos_no_alcanza'] = L2['signos']
    # spec 6l T6 (cambia «No entra: signos «−»» de R): «−» en las salidas; «Te llega al mes» y el total, sin signo (antes ok_sin_signos_menos)
    sal = lambda X: [f['texto'] for f in X['filas'] if f['label'] != 'Te llega al mes' and f['monto'] is not None]
    R['ok_signos_solo_en_salidas'] = sorted(L['signos']) == sorted(sal(L)) and sorted(L2['signos']) == sorted(sal(L2))
    R['errores'] = errs + errs2; await ctx.close(); return R


# ---------- R3: «Te llega al mes» abre la hoja del ingreso ----------
async def r04(nueva):
    """(R3) Tocar «Te llega al mes» abre la hoja del ingreso («Lo que te llega al mes», un campo) encima de Tu plata. Guardar ₡1,500,000
       (v7.66, spec 6o.2: por «Cambiar»; «Guardar» vuelve a las cajitas y su «Atrás» cierra la hoja) te deja en Tu plata con la fila en ₡1,500,000 y el número de arriba y el total en ₡91,292 (1,500,000 − 800,000 − 520,000 − 60,000 − 28,708)."""
    e = BASE(); ctx, pg, errs = await nueva(estado=e); R = {}
    await ir(pg, 'savings')
    abrio = await tocar(pg, fila_js(INGRESO_RE), 'ing')
    R['ok_la_fila_se_toca'] = abrio
    hj = await pg.evaluate("__rt.hoja()")
    R['hoja'] = {'abierta': hj['abierta'], 'h3': hj['h3'], 'texto': hj['texto'][:120]}
    # v7.66 · spec 6o.2 (Wilmer 20 oct, «2A»): la hoja abre con tres cajitas y «Cambiar»; «Cambiar» abre los campos: el ingreso (#sSal) primero, el día y el aguinaldo
    # (antes de la v7.66: dos campos, #sSal y #agui, a la vista al abrir)
    R['cajitas'] = await pg.evaluate("!!document.querySelector('#sheetBody #ingRows')&&!document.querySelector('#sheetBody input,#sheetBody select')")   # v7.101 · spec 6ba.9 1 d: la hoja abre con filas (#ingRows), ya no con cajitas (#ingCajitas); sigue sin campos hasta «Cambiar»
    if abrio and R['cajitas']:
        await tocar(pg, "document.querySelector('#sheetBody [data-action=ing-edit]')", 'cambiar')
    R['campos'] = await pg.evaluate("[...document.querySelectorAll('#sheetBody input,#sheetBody select')].filter(i=>i.type!=='hidden').map(i=>i.id)")
    R['ok_abre_la_hoja_del_ingreso'] = abrio and hj['abierta'] and 'Lo que te llega al mes' in hj['texto'] and R['cajitas'] and R['campos'] == ['sSal', 'sQ1', 'sPay', 'sAgui']   # spec 6ad.1 y 6ad.3 (v7.87): la quincena es gratis y la hoja pregunta «¿Cada cuánto te pagan?» a todos: sQ1 va entre sSal y sPay
    R['ok_encima_de_tu_plata'] = abrio and await pg.evaluate("__rt.pestana()") == 'savings'
    if R['ok_abre_la_hoja_del_ingreso']:
        await pg.fill('#sSal', '1500000')
        await tocar(pg, "[...document.querySelectorAll('#sheetBody button')].find(b=>/^(Guardar|Save)$/.test(__rt.N(b.textContent)))", 'g', 900)
    R['pestana_despues'] = await pg.evaluate("__rt.pestana()")
    # v7.66 · 6o.2 b: «Guardar» vuelve a las cajitas (la hoja sigue abierta, con el monto nuevo); su «Atrás» cierra y queda Tu plata (antes «Guardar» cerraba la hoja)
    R['ok_guardar_vuelve_a_tu_plata'] = abrio and await pg.evaluate("__rt.abierta()&&!!document.querySelector('#sheetBody #ingRows')&&__rt.N(document.querySelector('#ingRows .runway').textContent).includes('₡1,500,000')")
    await tocar(pg, "document.querySelector('#sheetBody [data-action=sheet-back]')", 'atras', 700)
    R['ok_guardar_vuelve_a_tu_plata'] = R['ok_guardar_vuelve_a_tu_plata'] and not await pg.evaluate("__rt.abierta()") and await pg.evaluate("__rt.pestana()") == 'savings'
    R['despues'] = await leer_lista(pg) if abrio else None
    d = R['despues'] or {}
    ing = [f for f in d.get('filas', []) if f['label'] == 'Te llega al mes']
    R['ok_fila_numero_y_total_cambian'] = bool(ing) and ing[0]['monto'] == 1500000 and d.get('arriba') == 91292 and d.get('total') == 91292
    R['errores'] = errs; await ctx.close(); return R


# ---------- R4 a: la fila del ahorro ----------
# (nombre, ancho, estado, monto, renglones máximos). Los renglones son los que la fila del ahorro tiene en 475c08b con los mismos datos
# (medidos en Chromium 1194 con trabajo/medir.py; columna del monto y columna de etiqueta y subtítulo, la más alta); 6l R: «la fila no tiene más
# renglones que hoy, salvo en inglés a 320 con $50 o ₡500 (uno más)».
FONDO_COMBOS = [
    ('es_390_60000', 390, lambda: BASE(), '₡60,000', 3),
    ('es_390_1234567', 390, lambda: con_fondo(BASE(), 1234567), '₡1,234,567', 4),
    ('es_320_60000', 320, lambda: BASE(), '₡60,000', 3 + 1),   # v8 · spec 6v8.1 fila 35: la fila lleva el % a la derecha; a 320 «Ahorro de emergencia» baja a 2 renglones (medido: 4; con ₡500, 3). Un renglón más que eso falla
    ('es_320_500', 320, lambda: con_fondo(BASE(), 500), '₡500', 3),
    ('es_320_1234567', 320, lambda: con_fondo(BASE(), 1234567), '₡1,234,567', 6),
    ('en_390_50', 390, lambda: DOLARES(lang='en'), '$50', 4),
    ('en_390_60000', 390, lambda: BASE(lang='en'), '₡60,000', 3),
    ('en_320_50', 320, lambda: DOLARES(lang='en'), '$50', 4 + 1),
    ('en_320_500', 320, lambda: con_fondo(BASE(lang='en'), 500), '₡500', 3 + 1),
    ('en_320_60000', 320, lambda: BASE(lang='en'), '₡60,000', 4),
]


async def r05(nueva):
    """(R4 a) La fila del ahorro dice «{monto} al mes» en dos renglones: el monto arriba y «al mes» abajo, sin separarse; y la fila no tiene más
       renglones que en 475c08b, salvo en inglés a 320 con $50 o ₡500 (uno más). 10 combinaciones (ES/EN, 390/320, ₡500 a ₡1,234,567 y $50).
       Ninguna palabra partida en la fila («Va incluido»). Lo que no cambia: a 320 en español, «Apartá tu ahorro de emergencia» en 2 renglones como mucho."""
    R = {}; errs_all = []
    for nombre, W, est, m, tope in FONDO_COMBOS:
        ctx, pg, errs = await nueva(W=W, estado=est())
        await ir(pg, 'savings')
        rs = await pg.evaluate(f"""(()=>{{const re=new RegExp({json.dumps(FONDO_RE)},'i');
          return __rt.filas().filter(f=>re.test(f.label)).map(f=>Object.assign(__rt.montoAlMes(f.el),{{sub:f.sub,partidas:__rt.partidas(f.el),renglonesEtiqueta:__rt.renglonesEtiqueta(f.el,re)}},__rt.renglonesFila(f.el)))}})()""")
        r = rs[0] if rs else None
        R[nombre] = rs
        # v7.70.2, spec 6t.1: con algo apartado (BASE trae ₡60,000) y menos que el monto al mes, el ahorro va en dos filas:
        # «Apartado ✓ −₡60,000» y «Por apartar −(monto − ₡60,000)». Solo pasa con ₡1,234,567; las demás combinaciones siguen en una fila.
        if m == '₡1,234,567':
            esperados = ['₡60,000', '₡1,174,567']
            R['ok_' + nombre + '_dos_filas_apartado_y_por_apartar'] = (len(rs) == 2 and bool(re.search(r'Apartado|Set aside', rs[0].get('sub') or ''))
                and bool(re.search(r'Por apartar|Still to set aside|To set aside', rs[1].get('sub') or '')))
        else:
            esperados = [m]
            R['ok_' + nombre + '_una_fila'] = len(rs) == 1
        # v7.70, spec 6q.8 23 A: debajo del monto del ahorro ya no va «al mes» (en cada fila)
        R['ok_' + nombre + '_monto_sin_al_mes_abajo'] = len(rs) == len(esperados) and all(not x.get('alMes') and e in x.get('texto', '') for x, e in zip(rs, esperados))
        R['ok_' + nombre + '_no_mas_renglones_que_hoy'] = bool(rs) and all(x['renglones'] <= tope for x in rs)
        R[nombre + '_renglones'] = [[x['renglones'] for x in rs], tope]
        R['ok_' + nombre + '_sin_palabras_partidas'] = bool(rs) and all(x['partidas'] == [] for x in rs)
        if nombre == 'es_320_60000':
            R['ok_es_320_etiqueta_en_2_renglones_como_mucho'] = bool(r) and r.get('renglonesEtiqueta') is not None and r['renglonesEtiqueta'] <= 2
        errs_all += errs; await ctx.close()
    # sin monto al mes: «lo que puedas» (solo se imprime; el spec no dice qué lleva)
    ctx, pg, errs = await nueva(estado=con_fondo(BASE(), 0))
    await ir(pg, 'savings')
    R['info_sin_monto'] = await fila(pg, FONDO_RE)
    errs_all += errs; await ctx.close()
    R['errores'] = errs_all; return R


async def r06(nueva):
    """(R4 a; v7.83 · spec 6z.1) Tocar la fila del ahorro de «Tu mes» lleva a Progreso, a la tarjeta del ahorro. La fila se toca donde queda una persona
       que baja leyendo la lista (justo encima de las pestañas; la prueba NO la centra). En Tu plata ya no hay tarjeta del ahorro (6z.1). Al tocar: no abre
       hoja, pasa a Progreso y el monto ahorrado (₡1,800,000) queda a la vista, entre el encabezado y las pestañas, con «Agregué».
       Hasta la v7.82.1 la fila bajaba a la tarjeta de Tu plata (ok_en_tu_plata, ok_la_pagina_baja)."""
    e = BASE(); ctx, pg, errs = await nueva(estado=e); R = {}
    await ir(pg, 'savings')
    VISTA = """(()=>{const c=document.getElementById('fundProg');if(!c)return null;const b=c.querySelector('.big'),hd=document.querySelector('header'),tb=document.querySelector('.tabs');
      const top=Math.max(0,hd?hd.getBoundingClientRect().bottom:0),bot=tb?tb.getBoundingClientRect().top:innerHeight,q=b.getBoundingClientRect(),ag=[...c.querySelectorAll('button')].find(x=>/^(Agregué|I added)$/.test(__rt.N(x.textContent)));
      const a=ag?ag.getBoundingClientRect():null;return {monto:__rt.N(b.textContent),big:[q.top,q.bottom],visible:q.top>=top-0.5&&q.bottom<=bot+0.5,agregue_visible:!!a&&a.top>=top-0.5&&a.bottom<=bot+0.5,franja:[top,bot],y:scrollY}})()"""
    puesta = await pg.evaluate(f"""(()=>{{const f=__rt.filas().find(f=>new RegExp({json.dumps(FONDO_RE)},'i').test(f.label));if(!f)return false;const tb=document.querySelector('.tabs');
      const lim=tb?tb.getBoundingClientRect().top:innerHeight;window.scrollBy(0,f.el.getBoundingClientRect().bottom-(lim-12));return true}})()""")
    await quieto(pg, 100, 1500)
    R['antes'] = await pg.evaluate(VISTA)
    R['pre_la_fila_esta'] = bool(puesta)
    R['ok_tu_plata_sin_tarjeta_del_ahorro'] = R['antes'] is None and not await pg.evaluate("!!__rt.tarjeta(/^(Ahorro de emergencia|Emergency savings)$/i)")   # 6z.1
    R['ok_la_fila_se_toca'] = await tocar(pg, fila_js(FONDO_RE), 'fo', 1600, centrar=False)
    R['ok_sin_hoja'] = R['ok_la_fila_se_toca'] and not await pg.evaluate("__rt.abierta()")
    R['ok_en_progreso'] = await pg.evaluate("__rt.pestana()") == 'progress'   # 6z.1: data-tab="progress" data-scroll="fundProg"
    R['tarjeta'] = await pg.evaluate(VISTA)
    R['ok_tarjeta_del_ahorro_a_la_vista'] = R['ok_sin_hoja'] and bool(R['tarjeta']) and R['tarjeta']['visible'] and R['tarjeta']['monto'] == '₡1,800,000'
    R['info_agregue_a_la_vista'] = bool(R['tarjeta']) and R['tarjeta']['agregue_visible']
    R['errores'] = errs; await ctx.close(); return R


# ---------- R5: «Tus deudas» ----------
async def r07(nueva):
    """(R5) «Tus deudas · Por pagar» (spec 6n.4 a, v7.65.1: sin pagos de este mes, ninguna fila pagada; hasta la v7.65, «Al mes, en total») con el pago al mes (₡520,000, el mismo de Deudas › Tu plan); tocarla abre «Pagos de este mes» encima de
       Tu plata, sin ir a Hoy. Cerrar la hoja y el atrás del navegador te dejan en Tu plata. Con una sola deuda, igual."""
    e = BASE(); ctx, pg, errs = await nueva(estado=e); R = {}
    await ir(pg, 'debts')
    R['tu_plan'] = await pg.evaluate("""(()=>{const b=document.querySelector('#planHead .big')||(()=>{const c=__rt.tarjeta(/^(Tu plan|Your plan)$/i);return c?c.querySelector('.big'):null})();
      return b?__rt.dinero(b.textContent):null})()""")
    await ir(pg, 'savings')
    R['fila'] = await fila(pg, DEUDAS_RE)
    R['ok_por_pagar'] = bool(R['fila']) and 'Por pagar' in R['fila']['texto'] and 'Al mes, en total' not in R['fila']['texto']
    R['ok_monto_del_pago_al_mes'] = bool(R['fila']) and R['fila']['monto'] == partes(e)['deudas'] == 520000 and R['tu_plan'] == 520000
    abrio = await tocar(pg, fila_js(DEUDAS_RE), 'de')
    hj = await pg.evaluate("__rt.hoja()"); R['hoja'] = hj['h3']; R['pestana'] = await pg.evaluate("__rt.pestana()")
    R['ok_abre_pagos_de_este_mes_en_tu_plata'] = abrio and hj['abierta'] and hj['h3'] == 'Pagos de este mes' and R['pestana'] == 'savings'
    await cerrar_hoja(pg)
    R['ok_cerrar_deja_en_tu_plata'] = R['ok_abre_pagos_de_este_mes_en_tu_plata'] and not await pg.evaluate("__rt.abierta()") and await pg.evaluate("__rt.pestana()") == 'savings'
    await ir(pg, 'savings')
    abrio2 = await tocar(pg, fila_js(DEUDAS_RE), 'de2')
    ok2 = abrio2 and (await pg.evaluate("__rt.hoja()"))['h3'] == 'Pagos de este mes'
    await pg.go_back(); await quieto(pg, 300, 3000)
    R['ok_atras_deja_en_tu_plata'] = ok2 and not await pg.evaluate("__rt.abierta()") and await pg.evaluate("__rt.pestana()") == 'savings'
    await ctx.close()
    # una sola deuda (Carro)
    e1 = UNA_DEUDA(); ctx, pg, errs1 = await nueva(estado=e1)
    await ir(pg, 'savings')
    R['una_fila'] = await fila(pg, DEUDAS_RE)
    abrio = await tocar(pg, fila_js(DEUDAS_RE), 'de3')
    hj = await pg.evaluate("__rt.hoja()")
    R['una_hoja'] = hj['h3']
    R['ok_una_deuda_abre_pagos_de_este_mes_en_tu_plata'] = abrio and hj['abierta'] and hj['h3'] == 'Pagos de este mes' and await pg.evaluate("__rt.pestana()") == 'savings'
    R['errores'] = errs + errs1; await ctx.close(); return R


# ---------- R6 a: sin deudas con saldo ----------
async def r08(nueva):
    """(R6 a) Las 3 deudas en ₡0 y ningún pago desde el último día de pago (24 de setiembre; hoy 3 de octubre): la parte de deudas es 0.
       No sale la fila «Tus deudas» y lo que te queda es 1,450,000 − 800,000 − 60,000 − 28,708 = ₡561,292 en la lista, arriba, Hoy y el recibo."""
    e = SIN_SALDO(); ctx, pg, errs = await nueva(estado=e); R = {}
    esp = partes(e)['total']; R['esperado'] = esp
    t = await leer_todo(pg)
    R['lista'] = t['lista']; R['hoy'] = t['hoy']; R['recibo'] = t['recibo']
    R['ok_sin_fila_de_deudas'] = not any(re.match(DEUDAS_RE, f['label']) for f in t['lista']['filas'])
    ok, malos = cuadra(t, esp); R['no_cuadra'] = malos
    R['ok_561292_en_todas_partes'] = ok and esp == 561292
    R['info_recibo_sin_pago_a_deudas'] = bool(t['recibo']) and not any(f['lab'] == 'Pago a deudas' for f in t['recibo']['filas'])
    R['errores'] = errs; await ctx.close(); return R


async def historial_primero(pg):
    """la hoja abierta: su título y el primer pago de la lista (nombre y monto)"""
    return await pg.evaluate("""(()=>{const h=__rt.hoja();const b=document.getElementById('sheetBody');const r=b?[...b.querySelectorAll('button,.row-btn')].find(x=>/[₡$]\\s*\\d/.test(x.textContent)):null;
      return {abierta:h.abierta,h3:h.h3,primero:r?__rt.N(r.textContent):null,dice_cero:/[₡$]0(?![\\d,.])/.test(h.texto)}})()""")


async def r09(nueva):
    """(R6 a) Deudas en ₡0 y el último pago, ₡50,000 a Carro hoy, es menor que el plan (₡520,000): la fila «Tus deudas» dice «Tus pagos de este mes»
       con ₡50,000 y sin ✓; lo que te queda es ₡511,292 (lista, arriba, Hoy, recibo) y el recibo resta −₡50,000 en «Pago a deudas».
       Tocar la fila abre «Historial de pagos» encima de Tu plata, con ese pago primero."""
    e = SIN_SALDO([{'id': 'z1', 'debt': 'd3', 'date': '2026-10-03', 'total': 50000}]); ctx, pg, errs = await nueva(estado=e); R = {}
    esp = partes(e)['total']; R['esperado'] = esp
    t = await leer_todo(pg)
    R['fila'] = await fila(pg, DEUDAS_RE)
    R['ok_fila_50000_pagadas_este_mes_con_check'] = bool(R['fila']) and R['fila']['monto'] == 50000 and 'Pagadas ✓' in R['fila']['texto']   # v7.116 · 6bw.4 (opción 13): el rótulo es «Pagadas ✓» (antes «Pagadas este mes ✓»); v7.82.1 · spec 6y.1 (K003 A): sin deudas con saldo el ✓ sale siempre que la fila se vea («Pagadas este mes ✓»); antes «Tus pagos de este mes» sin ✓ si no llegaba al pago al mes
    ok, malos = cuadra(t, esp); R['no_cuadra'] = malos; R['lista_total'] = t['lista']['total']; R['hoy'] = t['hoy']
    R['ok_511292_en_todas_partes'] = ok and esp == 511292
    pd = [f for f in (t['recibo'] or {}).get('filas', []) if f['lab'] == 'Pago a deudas']
    R['recibo_pago_a_deudas'] = pd[0]['val'] if pd else None
    # spec 6l T6: sin recibo (antes ok_recibo_resta_50000)
    abrio = await tocar(pg, fila_js(DEUDAS_RE), 'h')
    hj = await historial_primero(pg); R['hoja'] = hj
    R['ok_abre_historial_con_ese_pago_primero'] = abrio and hj['abierta'] and hj['h3'] == 'Historial de pagos' and bool(hj['primero']) and 'Carro' in hj['primero'] and '₡50,000' in hj['primero']
    R['ok_historial_en_tu_plata'] = abrio and await pg.evaluate("__rt.pestana()") == 'savings'
    R['errores'] = errs; await ctx.close(); return R


async def r10(nueva):
    """(R6 a) Deudas en ₡0 y lo pagado desde el último día de pago (165,000 el 30 set. + 140,000 el 1 oct. + 215,000 el 2 oct.) llega al pago al mes:
       la fila dice «Pagadas este mes ✓» con ₡520,000 y lo que te queda es ₡41,292 en todas partes.
       Con ₡600,000 (la última cuota cerró la deuda con más que su parte del plan): la parte de deudas es lo que pagaste, no el plan: ✓ con ₡600,000
       y «No alcanza por ₡38,708» en todas partes (1,450,000 − 800,000 − 600,000 − 60,000 − 28,708)."""
    R = {}; E = []
    e = SIN_SALDO([{'id': 'z1', 'debt': 'd2', 'date': '2026-09-30', 'total': 165000}, {'id': 'z2', 'debt': 'd1', 'date': '2026-10-01', 'total': 140000},
                   {'id': 'z3', 'debt': 'd3', 'date': '2026-10-02', 'total': 215000}])
    ctx, pg, errs = await nueva(estado=e)
    esp = partes(e)['total']; R['esperado'] = esp
    t = await leer_todo(pg)
    R['fila'] = await fila(pg, DEUDAS_RE)
    R['ok_fila_pagadas_este_mes_check_520000'] = bool(R['fila']) and R['fila']['monto'] == 520000 and 'Pagadas ✓' in R['fila']['texto']   # v7.116 · 6bw.4 (opción 13): el rótulo es «Pagadas ✓» (antes «Pagadas este mes ✓»)
    ok, malos = cuadra(t, esp); R['no_cuadra'] = malos
    R['ok_41292_en_todas_partes'] = ok and esp == 41292
    E += errs; await ctx.close()
    e2 = SIN_SALDO([{'id': 'z1', 'debt': 'd2', 'date': '2026-09-30', 'total': 165000}, {'id': 'z2', 'debt': 'd1', 'date': '2026-10-01', 'total': 140000},
                    {'id': 'z3', 'debt': 'd3', 'date': '2026-10-02', 'total': 295000}])
    ctx, pg, errs = await nueva(estado=e2)
    esp2 = partes(e2)['total']; R['esperado_600000'] = esp2
    t = await leer_todo(pg)
    R['fila_600000'] = await fila(pg, DEUDAS_RE)
    R['ok_600000_fila_pagadas_este_mes_check'] = bool(R['fila_600000']) and R['fila_600000']['monto'] == 600000 and 'Pagadas ✓' in R['fila_600000']['texto']   # v7.116 · 6bw.4 (opción 13): el rótulo es «Pagadas ✓» (antes «Pagadas este mes ✓»)
    ok, malos = cuadra(t, esp2); R['no_cuadra_600000'] = malos; R['total_600000'] = t['lista']['totalTexto']
    R['ok_600000_no_alcanza_por_38708_en_todas_partes'] = ok and esp2 == -38708 and (t['lista']['totalTexto'] or '').startswith('No alcanza por')
    E += errs; await ctx.close()
    R['errores'] = E; return R


async def r11(nueva):
    """(R6 a, «el mes es el período») Deudas en ₡0 y la última pagada el 28 de setiembre (₡50,000 a Carro), después del día de pago (24):
       el 3 de octubre la fila dice «Tus pagos de este mes» con ₡50,000 y abre «Historial de pagos» con ese pago primero.
       Un pago «extra» (Me cayó plata extra) de ₡100,000 el 1 de octubre no cuenta. El 25 de octubre (pasó el día de pago) la parte es 0: sin fila y ₡561,292."""
    R = {}; E = []
    e = SIN_SALDO([{'id': 'z1', 'debt': 'd3', 'date': '2026-09-28', 'total': 50000}])
    ctx, pg, errs = await nueva(estado=e)
    t = await leer_todo(pg)
    R['fila_3oct'] = await fila(pg, DEUDAS_RE)
    R['ok_3oct_pagadas_este_mes_50000'] = bool(R['fila_3oct']) and R['fila_3oct']['monto'] == 50000 and 'Pagadas ✓' in R['fila_3oct']['texto']   # v7.116 · 6bw.4 (opción 13): el rótulo es «Pagadas ✓» (antes «Pagadas este mes ✓»); v7.82.1 · spec 6y.1 (K003 A): sin deudas con saldo el ✓ sale siempre que la fila se vea («Pagadas este mes ✓»); antes «Tus pagos de este mes» sin ✓ si no llegaba al pago al mes
    ok, malos = cuadra(t, partes(e)['total']); R['no_cuadra_3oct'] = malos
    R['ok_3oct_511292_en_todas_partes'] = ok and partes(e)['total'] == 511292
    abrio = await tocar(pg, fila_js(DEUDAS_RE), 'h')
    hj = await historial_primero(pg); R['hoja_3oct'] = hj
    R['ok_3oct_abre_historial_con_el_del_28_primero'] = abrio and hj['abierta'] and hj['h3'] == 'Historial de pagos' and bool(hj['primero']) and 'Carro' in hj['primero'] and '₡50,000' in hj['primero']
    R['info_3oct_la_hoja_no_dice_0'] = abrio and hj['abierta'] and not hj['dice_cero']   # el spec da el porqué (cuentan por mes del calendario), no esta regla
    E += errs; await ctx.close()
    # un pago «extra» desde el día de pago no cuenta
    e2 = SIN_SALDO([{'id': 'z1', 'debt': 'd3', 'date': '2026-09-28', 'total': 50000}, {'id': 'x1', 'debt': 'd1', 'date': '2026-10-01', 'total': 100000, 'extra': True}])
    ctx, pg, errs = await nueva(estado=e2)
    t = await leer_todo(pg)
    R['fila_extra'] = await fila(pg, DEUDAS_RE)
    ok, malos = cuadra(t, partes(e2)['total']); R['no_cuadra_extra'] = malos
    R['ok_extra_no_cuenta'] = bool(R['fila_extra']) and R['fila_extra']['monto'] == 50000 and ok and partes(e2)['total'] == 511292
    E += errs; await ctx.close()
    # 25 de octubre: ya pasó el siguiente día de pago (24 de octubre)
    ctx, pg, errs = await nueva(estado=e, reloj='2026-10-25T10:00:00-06:00')
    t = await leer_todo(pg)
    esp = partes(e, datetime.date(2026, 10, 25))['total']; R['esperado_25oct'] = esp
    R['ok_25oct_sin_fila_de_deudas'] = not any(re.match(DEUDAS_RE, f['label']) for f in t['lista']['filas'])
    ok, malos = cuadra(t, esp); R['no_cuadra_25oct'] = malos
    R['ok_25oct_561292_en_todas_partes'] = ok and esp == 561292
    E += errs; await ctx.close()
    R['errores'] = E; return R


# ---------- R8: el total al final ----------
async def r12(nueva):
    """(R8; tres cosas de D) Al final de la lista, el total «Lo que te queda ₡41,292»: texto plano (no es botón, sin tabindex, role ni data-action,
       sin ✓ ni flecha visible), con una raya arriba más gruesa que las rayas entre filas (se mide la raya que se ve entre la última fila y el texto
       del total, esté en el total, en lo que lo envuelve o en la fila de arriba), y tocarlo no hace nada. Con lo básico en ₡950,000: «No alcanza por ₡108,708».
       Reemplaza «Lo que te queda: unos {week} por semana.»: «semana» sale una sola vez (arriba). v7.66 (6o.1, C7): «semana» ya no sale, tampoco arriba."""
    e = BASE(); ctx, pg, errs = await nueva(estado=e); R = {}
    await ir(pg, 'savings')
    T = await pg.evaluate("""(()=>{const T=__rt.total();if(!T)return null;const e=T.el,cs=getComputedStyle(e);
      const flecha=[...e.querySelectorAll('*')].some(x=>/›/.test(x.textContent)&&getComputedStyle(x).visibility!=='hidden'&&+getComputedStyle(x).opacity>0)||(/›/.test([...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.nodeValue).join('')));
      const ry=__rt.rayas()||{};
      return {texto:T.texto,valor:T.valor,tag:e.tagName,boton:!!e.closest('button,a[href],[role=button]')||!!e.querySelector('button,a[href],[role=button],input'),tabindex:e.hasAttribute('tabindex'),role:e.getAttribute('role'),
        accion:!!e.closest('[data-action]'),cursor:cs.cursor,check:/✓/.test(e.textContent),flecha,raya:ry.total,raya_filas:ry.filas}})()""")
    R['total'] = T
    R['ok_total_lo_que_te_queda_41292'] = bool(T) and T['texto'].startswith('Lo que te queda') and T['valor'] == 41292
    R['ok_texto_plano'] = bool(T) and not T['boton'] and not T['tabindex'] and not T['role'] and not T['accion'] and T['cursor'] != 'pointer' and not T['check'] and not T['flecha']
    # v8 · spec 6v8.1 fila 35: «Lo que te queda» (#mnTot) sale de la pantalla (el número ya está en la franja). Antes se medía su raya de arriba
    # (ok_raya_mas_gruesa_arriba) y que tocarlo no hiciera nada (ok_tocarlo_no_hace_nada); escondido no tiene raya ni se toca. Queda: no se ve y su número es el de arriba.
    R['arriba'] = await pg.evaluate("__rt.arriba()")
    R['ok_total_fuera_de_la_pantalla'] = await pg.evaluate("""(()=>{const t=document.getElementById('mnTot');return !!t&&t.classList.contains('tp-fuera')&&t.getClientRects().length===0})()""")
    R['ok_total_igual_al_numero_de_arriba'] = bool(T) and T['valor'] == R['arriba'] == 41292
    R['semana'] = await pg.evaluate("""(()=>{const L=__rt.lista(),c=__rt.tarjetaArriba();const n=x=>x?(x.textContent.match(/semana/gi)||[]).length:0;
      return {arriba:n(c),lista:n(L),linea_vieja:!!L&&/Lo que te queda: unos .* por semana/.test(__rt.N(L.textContent))}})()""")
    R['ok_sin_linea_por_semana'] = not R['semana']['linea_vieja'] and R['semana']['lista'] == 0
    R['ok_semana_ya_no_sale_arriba'] = R['semana']['arriba'] == 0   # v7.66 · spec 6o.1 (C7): «Por semana» se fue; arriba va la cajita «Por día» (antes: «semana» una vez arriba)
    await ctx.close()
    e2 = BASE(essentials=950000); ctx, pg, errs2 = await nueva(estado=e2)
    await ir(pg, 'savings')
    T2 = await pg.evaluate("(()=>{const T=__rt.total();return T?{texto:T.texto,valor:T.valor}:null})()")
    R['no_alcanza'] = T2
    R['ok_no_alcanza_por_108708'] = bool(T2) and T2['texto'].startswith('No alcanza por') and T2['valor'] == -108708 == partes(e2)['total']
    R['errores'] = errs + errs2; await ctx.close(); return R


# ---------- La cuenta cuadra (regla 10) ----------
async def r13(nueva):
    """(6l R, «La cuenta cuadra siempre») «Te llega al mes» − filas = total = número de arriba = Hoy = recibo (título, total y la resta de sus filas),
       con cada parte redondeada como money(). Escenarios: base, no alcanza, ahorro 0, sin deudas nunca, compras a cuotas, dólares, salario .40 y lo básico .60,
       ,5 exacto (salario, lo básico y ahorro terminados en ,50), sin salario, «por_dia» (salario 1,450,017.50 y lo básico 800,000.40: partes 41,310,
       exacto 41,309.1) y «semana» (lo básico 837,002.40: partes 4,290 → 143 por día → la cajita «Por día» dice ₡100; exacto 4,289.60 → 142, también ₡100).
       El número esperado sale del modelo de esta prueba (partes()). Con lo que te queda > 0, el «por día» del recibo es ese total ÷ los días del período, hacia abajo
       (spec 6e7). v7.66 (spec 6o.1, C7): «Por semana» (7 × el por día, a miles, de 6e9 B) se quitó; la prueba mira ahora la cajita «Por día» de Tu mes:
       el total ÷ los días del período, hacia abajo a la centena en colones y a la unidad en dólares (C2); sin cajita si da 0 (C5)."""
    R = {}; E = []
    nunca = BASE(budget=0, payments=[]); nunca['debts'] = []
    medio = BASE(salary=1450000.5, essentials=800000.5); medio['fund']['monthly'] = 60000.5
    esc = [('base', BASE()), ('no_alcanza', BASE(essentials=950000)), ('ahorro_0', con_fondo(BASE(), 0)), ('sin_deudas_nunca', nunca),
           ('cuotas', CUOTAS()), ('dolares', DOLARES()), ('decimales_40_60', BASE(salary=1450000.4, essentials=800000.6)), ('medio_exacto', medio),
           ('sin_salario', BASE(salary=0)), ('por_dia', BASE(salary=1450017.5, essentials=800000.4)), ('semana', BASE(essentials=837002.4))]
    for nombre, e in esc:
        ctx, pg, errs = await nueva(estado=e)
        p = partes(e)
        t = await leer_todo(pg)
        ok, malos = cuadra(t, p['total'])
        R[nombre] = {'esperado': p['total'], 'ingreso_fila': t['lista']['ingreso'], 'no_cuadra': malos}
        R['ok_' + nombre] = ok and t['lista']['ingreso'] == p['ingreso']
        if p['total'] > 0:
            d = dias_del_periodo(HOY_D, e['payday']); dia = p['total'] // d
            R[nombre]['por_dia'] = [t['por_dia'], dia]   # spec 6l T6: el «por día» era del recibo, que se quitó (antes ok_*_por_dia)
            st = 100 if e['cur'] == '₡' else 1
            sem = dia // st * st
            R[nombre]['por_dia_cajita'] = [t['por_semana'], sem]
            R['ok_' + nombre + '_por_dia_cajita'] = t['por_semana'] == (sem if sem > 0 else None)
        E += errs; await ctx.close()
    R['errores'] = E; return R


async def bienvenida(pg, debt, pay, sal):
    """la bienvenida con clics (la pantalla del nombre, si sale, se salta); el recorrido de Hoy se salta"""
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await quieto(pg, 250, 2500)
    if await pg.locator('#onbName').count():
        await pg.click('[data-action=onb-skip]'); await quieto(pg, 250, 2500)
    for v in (debt, pay, sal):
        await pg.fill('#onbIn', v); await pg.select_option('#onbDay', '15') if await pg.locator('#onbDay').count() else None; await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await quieto(pg, 250, 2500)
    await pg.click('[data-action=onb-h-skip]'); await quieto(pg, 250, 2500)   # v7.66 · spec 6o.3 (U6): la pregunta de horas; «No sé» = 40 h (173 al mes, como antes)
    if await pg.evaluate("onbStep===5"): await pg.click('[data-action=onb-h-skip]'); await quieto(pg, 250, 2500)   # U6 5d: con el aviso «por hora», «No sé» otra vez pasa
    await pg.evaluate(V8_ENTRAR); await quieto(pg, 400, 3000)
    sk = pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible():
        await sk.first.click(); await quieto(pg, 300, 3000)
    await pg.evaluate("S.tips={today:true,debts:true,money:true,savings:true,progress:true};save(true)")   # preparar: sin consejos que tapen


async def r14(nueva):
    """(6l R, céntimos) Por la bienvenida: deuda ₡1,000,000, pago ₡55,500.50, salario ₡452,317.48; lo básico ₡300,000 desde Tu plata.
       Las partes redondeadas: 452,317 − 300,000 − 55,501 = ₡96,816 (la cuenta exacta da 96,816.98). Lo mismo en la lista (ingreso − filas y total),
       arriba, Hoy, el recibo (título, total y resta de sus filas) y el paso 3 de Armá tu plan (una deuda de ₡1,000,000 con mínimo ₡55,500.50, nada de más, ahorro 0)."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '1000000', '55500.50', '452317.48')
    R['S'] = await pg.evaluate("[S.salary,S.budget,S.debts.map(d=>d.min)]")
    R['pre_bienvenida_con_centimos'] = R['S'] == [452317.48, 55500.5, [55500.5]]
    await ir(pg, 'savings')
    ok_b = await tocar(pg, "document.querySelector('#view [data-action=ess]')", 'ess')
    if ok_b and await pg.locator('#sheetBody input').count():
        await pg.fill('#sheetBody input', '300000')
        await tocar(pg, "[...document.querySelectorAll('#sheetBody button')].find(b=>/^(Guardar|Save)$/.test(__rt.N(b.textContent)))", 'g', 900)
    R['pre_lo_basico_300000'] = await pg.evaluate("S.essentials") == 300000
    t = await leer_todo(pg)
    R['lista'] = t['lista']; R['hoy'] = t['hoy']; R['recibo'] = t['recibo']
    ok, malos = cuadra(t, 96816); R['no_cuadra'] = malos
    R['ok_96816_en_lista_arriba_hoy_y_recibo'] = ok
    R['ok_lista_te_llega_452317'] = t['lista']['ingreso'] == 452317
    # el paso 3 de Armá tu plan
    paso3 = None
    try:
        await ir(pg, 'debts')
        await pg.click('#view [data-action=wiz-open]', timeout=4000); await quieto(pg, 300, 3000)
        await pg.click('.wiz [data-action=wiz-next]', timeout=4000); await quieto(pg, 300, 3000)
        if await pg.locator('#wType [data-v=card]').count():
            await pg.click('#wType [data-v=card]')
        await pg.fill('#wName', 'Tarjeta'); await pg.fill('#wBal', '1000000'); await pg.fill('#wApr', '20'); await pg.fill('#wMin', '55500.50'); await pg.select_option('#wDue', '10')
        await pg.click('.wiz [data-action=wiz-next]'); await quieto(pg, 300, 3000)
        await pg.fill('#wBudget', '0'); await pg.dispatch_event('#wBudget', 'input'); await quieto(pg, 150, 2000)
        await pg.click('.wiz [data-action=wiz-next]'); await quieto(pg, 300, 3000)
        await pg.fill('#wFund', '0'); await pg.dispatch_event('#wFund', 'input'); await quieto(pg, 200, 2000)
        paso3 = await pg.evaluate("(()=>{const r=document.getElementById('wFundR');return r?__rt.N(r.textContent):null})()")
    except Exception as ex:
        R['info_paso3_no_se_pudo'] = str(ex).splitlines()[0][:160]
    R['paso3'] = paso3
    v3 = await pg.evaluate("s=>__rt.dinero(s)", paso3) if paso3 else None
    R['ok_paso3_96816'] = bool(paso3) and paso3.startswith('Te quedan') and v3 == 96816   # ya pasa en 475c08b (el paso 3 redondea el mínimo): no debe cambiar
    R['errores'] = errs; await ctx.close(); return R


# ---------- R7: aguinaldo de los ejemplos ----------
async def r15(nueva):
    """(R7) Los 7 ejemplos traen el aguinaldo en blanco: en Tu plata, «Monto del aguinaldo» vacío y sin el plan del aguinaldo.
       Del 1 de noviembre al 20 de diciembre Hoy lo pide: el 15 de noviembre, con «Ver con datos de ejemplo» de la bienvenida, Hoy muestra «Tu aguinaldo»."""
    R = {}; E = []
    ctx, pg, errs = await nueva()
    vals = {}
    try:
        for k in ('base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas'):
            await pg.evaluate(f"loadDemo('{k}');S.toured=true;S.tips={json.dumps(TIPS)};save(true);tab='savings';render()"); await quieto(pg, 200, 2000)   # preparar: el ejemplo
            # v7.64 · spec L32 7c-a: la tarjeta «Tu aguinaldo» se fue de Tu plata; el campo vive en la hoja «Lo que te llega al mes» (se abre con la fila «Te llega al mes»)
            R[f'abrio_{k}'] = await tocar(pg, fila_js(INGRESO_RE), 'ing')
            # v7.101 · spec 6ba.9 1 d: la hoja abre con filas (la fila «Aguinaldo» con «—» sin monto de este año; antes la cajita #ingAgui); el campo sale con «Cambiar»
            R[f'cajita_{k}'] = await pg.evaluate("(()=>{const c=[...document.querySelectorAll('#ingRows .runway')].find(r=>/^(Aguinaldo|Christmas bonus|Bonus)/i.test(__rt.N(r.textContent)));return c?__rt.N(c.textContent):null})()")
            await tocar(pg, "document.querySelector('#sheet [data-action=ing-edit]')", 'cambiar', 500)
            vals[k] = await pg.evaluate("""(()=>{const l=[...document.querySelectorAll('#sheetBody label')].find(x=>/^(Monto del aguinaldo|Aguinaldo amount)/i.test(__rt.N(x.textContent)));
              const i=l&&l.htmlFor?document.getElementById(l.htmlFor):null;return i?i.value:null})()""")
            await cerrar_hoja(pg)
        R['pre_ejemplos_cargados'] = True
    except Exception as ex:
        R['pre_ejemplos_cargados'] = False; R['info_ejemplos'] = str(ex).splitlines()[0][:160]
    R['campo_por_ejemplo'] = vals
    R['ok_7_cajitas_raya'] = all(R.get(f'cajita_{k}') and '—' in R[f'cajita_{k}'] for k in vals)   # v7.66 · 6o.2 a (C32): sin monto de este año, la cajita dice «—»
    R['ok_7_ejemplos_en_blanco'] = len(vals) == 7 and not [k for k in vals if not R.get(f'abrio_{k}')] and all(v is not None and re.sub(r'[\s0₡,.]', '', v) == '' for v in vals.values())
    E += errs; await ctx.close()
    ctx, pg, errs = await nueva(reloj='2026-11-15T10:00:00-06:00')
    R['pre_boton_ejemplo'] = await tocar(pg, "document.querySelector('[data-action=onb-demo]')", 'demo', 900)
    sk = pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible():
        await sk.first.click(); await quieto(pg, 300, 3000)
    R['hoy_pasos'] = await pg.evaluate("(()=>{const c=document.getElementById('stepsCard')||document.getElementById('view');return c?__rt.N(c.textContent).slice(0,400):null})()")
    R['ok_15nov_hoy_pide_tu_aguinaldo'] = bool(R['hoy_pasos']) and 'Tu aguinaldo' in R['hoy_pasos']
    E += errs; await ctx.close()
    R['errores'] = E; return R


# ---------- R9: el consejo debajo del ahorro ----------
async def r16(nueva):
    """(R9) El consejo del día va debajo del ahorro: la tarjeta del consejo empieza después de que termina la tarjeta «Ahorro de emergencia».
       v7.64 · spec 6m.1 j (PF4 B, Q1 A): el consejo del día sale de Tu plata y va al final de Hoy, arriba de «¿Cómo funciona esta pantalla?». Se comprueban las dos mitades: en Tu plata ya no hay
       tarjeta de consejo (ni su frase), y en Hoy #dayTip está debajo de las cuatro cajitas (la última, la del ahorro) y de los próximos pasos, y termina antes de la puerta del recorrido."""
    e = BASE(); ctx, pg, errs = await nueva(estado=e); R = {}
    await ir(pg, 'savings')
    R['plata'] = await pg.evaluate("""(()=>{const d=document.createElement('div');d.innerHTML=tipOfDay().txt;const x=__rt.N(d.textContent);
      return {tarjeta:!!(document.getElementById('moneyTip')||document.getElementById('dayTip')),frase:x.length>10&&__rt.N(document.getElementById('view').textContent).includes(x)}})()""")
    R['ok_tu_plata_sin_consejo'] = not R['plata']['tarjeta'] and not R['plata']['frase']
    await ir(pg, 'today')
    R['pos'] = await pg.evaluate("""(()=>{const s=window.scrollY,r=e=>e?[e.getBoundingClientRect().top+s,e.getBoundingClientRect().bottom+s]:null;
      const cajs=[...document.querySelectorAll('#hoyCajitas > .cajita')],ult=cajs.length?cajs[cajs.length-1]:null;
      const pasos=document.getElementById('stepsCard'),puerta=document.querySelector('#view .door.how');
      return {n_cajitas:cajs.length,ahorro:r(document.getElementById('fundMini')),ultima_cajita:r(ult),pasos:r(pasos),consejo:r(document.getElementById('dayTip')),puerta:r(puerta)}})()""")
    p = R['pos']
    # v7.114 · spec 6bq.5b 2 (M2): Hoy queda con 2 cajitas y la del ahorro (#fundMini) ya no está en Hoy; el consejo sigue debajo de la última cajita que queda (antes, además, debajo de #fundMini)
    R['ok_hoy_2_cajitas_sin_la_del_ahorro'] = p['n_cajitas'] == 2 and p['ahorro'] is None
    R['ok_consejo_debajo_del_ahorro'] = bool(p['ultima_cajita']) and bool(p['consejo']) and p['consejo'][0] >= p['ultima_cajita'][1] - 0.5
    R['en_la_barra'] = await pg.evaluate("!document.querySelector('#view .door.how')&&!!document.querySelector('.brand-bar .how[data-action=tour]')")  # v8 (6v8.2, fila 6): la fila pasa a un «?» en la barra de arriba
    R['ok_consejo_arriba_de_como_funciona'] = bool(p['consejo']) and (R['en_la_barra'] or (bool(p['puerta']) and p['consejo'][1] <= p['puerta'][0] + 0.5))
    R['info_pasos'] = p['pasos']
    R['errores'] = errs; await ctx.close(); return R


# ---------- Recorrido, paso 2 ----------
async def r17(nueva):
    """(6l R, recorrido) «¿Cómo funciona esta pantalla?» en Tu plata, paso 2: título «Tu mes» / «Your month» y «Lo que te llega, menos lo que sale, es lo que te queda.» /
       «What comes in, minus what goes out, is what you have left.»; ilumina la lista entera con «TU MES»: lo iluminado es la tarjeta de la lista (o algo
       dentro de ella que tenga el título y todas las filas; apoyo: tourEl()), no un bloque más grande, y el marco no toma el número de arriba.
       En 390 × 844, 360 × 740 y 320 × 568 el título de la lista y «Te llega al mes» quedan dentro del marco y la tarjeta del recorrido no tapa el título.
       A 390 × 844 (ES y EN) las 5 filas y el total quedan dentro del marco. Más bajo, 6l G corta lo muy alto entre dos filas: solo se imprime."""
    R = {}; E = []
    # v7.70, spec 6q.8 23 A: la frase del ✓ pasa de «Tu mes» al consejo (ct_mn2_b)
    # v7.87, spec 6ad.3 (línea ~4199) y 70-Q1 (27 oct): la frase del ✓ y ct_mn2p_b dependen de que haya tarjeta, no del PRO, y sale una sola vez;
    # con lo básico y el ingreso anotados el paso 2 trae solo la frase corta
    # v8, spec 6v8.29 (d) (Wil 16 nov 23:08:07Z): la frase del paso 2 es rec_mn2p_b (antes ct_mn2p_b, «Lo que te llega, menos lo que sale, es lo que
    # te queda.»); y el total de «Tu mes» (#mnTot) ya no se enseña en el recorrido (6v8.29: nada escondido se enseña): las 5 filas dentro del marco y
    # el total dentro del marco o sin verse. Con 8b298021 los textos fallan
    TXT = {'es': ('Tu mes', 'Lo que te llega y lo que sale cada mes.'),
           'en': ('Your month', 'What comes in and what goes out each month.')}
    for W, H, lang in ((390, 844, 'es'), (360, 740, 'es'), (320, 568, 'es'), (390, 844, 'en'), (320, 568, 'en')):
        k = f'{W}x{H}_{lang}'
        ctx, pg, errs = await nueva(W=W, H=H, estado=BASE(lang=lang))
        await ir(pg, 'savings')
        ok_d = await tocar(pg, "document.querySelector('#view [data-action=tour], .brand-bar [data-action=tour]')", 'tour', 1500)
        if ok_d:
            await pg.click('#tourNext'); await quieto(pg, 500, 6000)
        q = await pg.evaluate("""(()=>{const box=__rt.caja,L=__rt.lista(),eb=L?L.querySelector('.eyebrow,h2,h3'):null,fs=__rt.filas(L),f=fs.find(f=>/^(Te llega al mes|Money in each month|Monthly income)$/i.test(f.label)),T=__rt.total(L);
          const lit=typeof tourEl==='function'?tourEl():null;
          const entera=!!lit&&!!L&&(lit===L||(L.contains(lit)&&lit.contains(eb)&&fs.length>0&&fs.every(x=>lit.contains(x.el))));
          return {t:__rt.N((document.getElementById('tourT')||{}).textContent),b:__rt.N((document.getElementById('tourB')||{}).textContent),marco:__rt.marco(),lista:box(L),titulo:box(eb),ingreso:f?f.caja:null,
            filas:fs.map(x=>x.caja),total:T?T.caja:null,numero:box(__rt.numArriba()),tarjeta:box(document.getElementById('tour')),entera,lit:lit?(lit.id||lit.className):null}})()""")
        dentro = lambda a, m: bool(a) and bool(m) and a[0] >= m[0] - 1 and a[1] >= m[1] - 1 and a[2] <= m[2] + 1 and a[3] <= m[3] + 1
        aparte = lambda a, c: bool(a) and bool(c) and (c[1] >= a[3] - 0.5 or c[3] <= a[1] + 0.5 or c[0] >= a[2] - 0.5 or c[2] <= a[0] + 0.5)
        toca = lambda a, m: bool(a) and bool(m) and a[0] < m[2] - 1 and a[2] > m[0] + 1 and a[1] < m[3] - 1 and a[3] > m[1] + 1
        rd = lambda a: [round(x) for x in a] if a else None
        R[k] = {'titulo': q['t'], 'texto': q['b'], 'marco': rd(q['marco']), 'lista': rd(q['lista']), 'total': rd(q['total']), 'numero_arriba': rd(q['numero']), 'iluminado': q['lit']}
        sin_total = not q['total'] or (q['total'][2] - q['total'][0] < 1 and q['total'][3] - q['total'][1] < 1)   # 6v8.29: #mnTot escondido
        filas_y_total = len(q['filas']) == 5 and all(dentro(c, q['marco']) for c in q['filas'] + ([] if sin_total else [q['total']]))
        R[f'ok_{k}_textos'] = (q['t'], q['b']) == TXT[lang]
        R[f'ok_{k}_ilumina_la_lista_entera'] = q['entera']
        R[f'ok_{k}_no_ilumina_el_numero_de_arriba'] = bool(q['marco']) and not toca(q['numero'], q['marco'])
        R[f'ok_{k}_tu_mes_y_te_llega_dentro_del_marco'] = dentro(q['titulo'], q['marco']) and dentro(q['ingreso'], q['marco']) and q['t'] == TXT[lang][0]
        R[f'ok_{k}_tarjeta_no_tapa_tu_mes'] = aparte(q['titulo'], q['tarjeta']) and q['t'] == TXT[lang][0]
        if (W, H) == (390, 844):
            R[f'ok_{k}_filas_y_total_dentro_del_marco'] = filas_y_total
        else:
            R[f'info_{k}_filas_y_total_dentro_del_marco'] = filas_y_total   # 6l G corta lo muy alto entre dos filas (pregunta abierta para Wilmer)
        R[f'info_{k}_lista_entera_dentro_del_marco'] = dentro(q['lista'], q['marco'])
        E += errs; await ctx.close()
    R['errores'] = E; return R


# ---------- Inglés ----------
async def r18(nueva):
    """(6l R, textos) En inglés: la lista se llama «Your month» (una sola vez en las 4 pestañas, sin distinguir mayúsculas; no cuenta «Your monthly»);
       «Money in each month» en la fila, en el recibo de Hoy (en lugar de «Take-home pay"; las otras filas del recibo, igual) y en la hoja del ingreso
       (en lugar de «Take-home pay a month»). «When you get paid» y «When you get paid, in this order» salen de la app como títulos («esos textos salen de la app»)."""
    e = BASE(lang='en'); ctx, pg, errs = await nueva(estado=e); R = {}
    textos = {}
    for tb in ('today', 'debts', 'savings', 'progress'):
        await ir(pg, tb); textos[tb] = await pg.evaluate("__rt.nodos(document.getElementById('view'))")
    await ir(pg, 'savings')
    R['titulo'] = await pg.evaluate("__rt.titulo(__rt.lista())")
    R['your_month'] = {k: len(re.findall(r'(?<!\w)your month(?!\w)', v, re.I)) for k, v in textos.items()}
    R['ok_your_month_una_vez'] = R['titulo'] == 'Your month' and sum(R['your_month'].values()) == 1 and R['your_month']['savings'] == 1
    # los títulos que salen (la lista y el paso del recorrido), como texto entero; la frase del ahorro «When you get paid, set aside what you can.» se queda
    R['when_you_get_paid'] = [x for v in textos.values() for x in (v or '').split('\n') if re.fullmatch(r'when you get paid(, in this order)?', x.strip(), re.I)]
    R['ok_sin_when_you_get_paid'] = not R['when_you_get_paid']
    L = await leer_lista(pg)
    R['primera_fila'] = L['filas'][0]['label'] if L['filas'] else None
    R['ok_fila_monthly_income'] = R['primera_fila'] == 'Monthly income'   # v7.70, spec 6q.8 7 A
    rec = None   # spec 6l T6 opción A: el recibo de Hoy se quitó (antes ok_recibo_what_comes_in_each_month y ok_recibo_lo_demas_igual)
    # la hoja del ingreso: desde la fila «Money in each month» de «Your month» (antes, desde el «Change» del recibo)
    hj = None
    if await tocar(pg, "document.querySelector('#payOrder [data-f=sSal]')", 'ch'):
        hj = await pg.evaluate("__rt.hoja()")
    R['hoja_ingreso'] = hj and {'h3': hj['h3'], 'texto': hj['texto'][:100]}
    R['ok_hoja_what_comes_in_each_month'] = bool(hj) and 'Money in each month' in hj['texto'] and 'Take-home' not in hj['texto']
    await cerrar_hoja(pg)
    await ir(pg, 'savings')
    R['ok_sin_take_home_en_tu_plata_y_recibo'] = 'Take-home' not in await pg.evaluate("document.getElementById('view').textContent") and not any('Take-home' in (f['lab'] or '') for f in (rec or {}).get('filas', []))
    R['errores'] = errs; await ctx.close(); return R


# ---------- 320 px ----------
async def r19(nueva):
    """(6l R; «nada fuera de pantalla a 320» de CLAUDE.md y «Va incluido» de para-wilmer.md, aceptado por Wilmer) A 320 × 568, de día y de noche,
       en español e inglés: la lista tiene sus 5 filas y el total, todo dentro de la tarjeta y de la pantalla, sin palabras partidas, y la página no se
       corre de lado. Con «lo que puedas» y «Apartado ✓», «emergencia» no se parte."""
    R = {}; E = []
    for tema in ('light', 'dark'):
        for lang in ('es', 'en'):
            k = f'{tema}_{lang}'
            ctx, pg, errs = await nueva(W=320, H=568, tema=tema, estado=BASE(lang=lang))
            await ir(pg, 'savings')
            q = await pg.evaluate("""(()=>{const L=__rt.lista();if(!L)return null;const l=L.getBoundingClientRect(),fs=__rt.filas(L),T=__rt.total(L);
              const fuera=[...L.querySelectorAll('*')].filter(e=>e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden').map(e=>[e,e.getBoundingClientRect()]).filter(([e,r])=>r.width>0&&(r.left<l.left-0.5||r.right>l.right+0.5||r.right>innerWidth+0.5)).map(([e])=>e.tagName+'.'+e.className+' '+__rt.N(e.textContent).slice(0,20));
              return {filas:fs.length,total:!!T,ingreso:fs.some(f=>/^(Te llega al mes|Money in each month|Monthly income)$/i.test(f.label)),fuera,partidas:__rt.partidas(L),ancho:document.documentElement.scrollWidth,vw:innerWidth}})()""")
            R[k] = q
            R[f'ok_{k}_cinco_filas_y_total'] = bool(q) and q['filas'] == 5 and q['total'] and q['ingreso']
            R[f'ok_{k}_nada_se_sale'] = bool(q) and q['fuera'] == [] and q['ancho'] <= q['vw']
            R[f'ok_{k}_sin_palabras_partidas'] = bool(q) and q['partidas'] == []
            E += errs; await ctx.close()
    # «lo que puedas» con «Apartado ✓» (algo apartado desde el día de pago y nada al mes)
    e = con_fondo(BASE(), 0)
    ctx, pg, errs = await nueva(W=320, H=568, estado=e)
    await ir(pg, 'savings')
    q = await pg.evaluate(f"(()=>{{const f=__rt.filas().find(f=>new RegExp({json.dumps(FONDO_RE)},'i').test(f.label));return f?{{texto:f.texto,partidas:__rt.partidas(f.el)}}:null}})()")
    R['es_lo_que_puedas'] = q
    R['ok_lo_que_puedas_emergencia_entera'] = bool(q) and 'Apartado ✓' in q['texto'] and q['partidas'] == []
    E += errs; await ctx.close()
    R['errores'] = E; return R


# ---------- R6 a: deudas mezcladas y lo pagado entre los mínimos y el plan ----------
async def r20(nueva):
    """(R6 a, «Sin deudas con saldo») La Tarjeta ya en ₡0 (con un pago de ₡50,000 el 1 de octubre) y las otras dos con saldo: hay deudas con saldo, así que
       la parte de deudas sigue siendo el pago al mes. «Tus deudas · Pagadas 1 de 3» (spec 6n.4 a y b, v7.65.1: la Tarjeta en ₡0 con su pago es una fila pagada; hasta la v7.65, «Al mes, en total») con ₡520,000 y lo que te queda ₡41,292 en todas partes.
       v7.70.3 (spec 6t.7, 4 A): la Tarjeta terminó con ₡1,500 menos que su parte, cuenta como pagada: «Pagado ✓» ₡50,000 y «Por pagar» ₡468,500; queda ₡42,792."""
    e = BASE(); e['debts'][0]['balance'] = 0
    e['payments'].append({'id': 'z1', 'debt': 'd1', 'date': '2026-10-01', 'total': 50000, 'interest': 0, 'ins': 0})
    ctx, pg, errs = await nueva(estado=e); R = {}
    t = await leer_todo(pg); R['fila'] = await fila(pg, DEUDAS_RE)
    # v7.70.3 · spec 6t.7 (4 A): la Tarjeta terminó este mes con menos de su parte (saldo de inicio ₡50,000 al 36 %: parte 50,000 × 1.03 = ₡51,500;
    # pagó ₡50,000), así que cuenta como pagada y su resto (₡1,500) sale del pago al mes: D' = 520,000 − 1,500 = ₡518,500 y lo que te queda sube ₡1,500
    RESTO67 = 1500
    ok, malos = cuadra(t, partes(e)['total'] + RESTO67); R['no_cuadra'] = malos
    # v7.70.2 · spec 6t.1: a medias, «Tus deudas» va en dos filas: «Pagado ✓» con lo pagado este mes (los ₡50,000 de la Tarjeta, que cuenta aunque ya esté en ₡0) y «Por pagar» con lo que falta; suman el pago al mes (antes una fila «Pagadas 1 de 3» con ₡520,000, 6n.4 a)
    R['filas'] = await pg.evaluate(f"__rt.filas().filter(f=>new RegExp({json.dumps(DEUDAS_RE)},'i').test(f.label)).map(f=>({{sub:f.sub,monto:f.monto,ok:!!(f.el&&f.el.classList.contains('ok'))}}))")
    F = R['filas']
    R['ok_dos_filas_50000_y_468500_suman_518500'] = len(F) == 2 and F[0]['monto'] == 50000 and F[0]['ok'] and F[1]['monto'] == 468500 and not F[1]['ok'] and F[0]['monto'] + F[1]['monto'] == 520000 - RESTO67   # v7.70.3, 6t.7 (antes 50,000 + 470,000 = 520,000)
    R['ok_42792_en_todas_partes'] = ok and partes(e)['total'] + RESTO67 == 42792   # v7.70.3, 6t.7 (antes 41,292)
    R['errores'] = errs; await ctx.close(); return R


async def r21(nueva):
    """(R6 a) «lleva «Pagadas este mes ✓» solo si lo pagado llega al pago al mes»: deudas en ₡0 y ₡470,000 pagados desde el día de pago (165,000 + 90,000 + 215,000:
       más que los mínimos, 435,500; menos que el plan, 520,000). La fila dice «Tus pagos de este mes» con ₡470,000, sin ✓, y lo que te queda es ₡91,292 en todas partes."""
    e = SIN_SALDO([{'id': 'z1', 'debt': 'd2', 'date': '2026-09-30', 'total': 165000}, {'id': 'z2', 'debt': 'd1', 'date': '2026-10-01', 'total': 90000},
                   {'id': 'z3', 'debt': 'd3', 'date': '2026-10-02', 'total': 215000}])
    ctx, pg, errs = await nueva(estado=e); R = {}
    t = await leer_todo(pg); R['fila'] = await fila(pg, DEUDAS_RE)
    ok, malos = cuadra(t, partes(e)['total']); R['no_cuadra'] = malos
    R['ok_fila_470000_con_check'] = bool(R['fila']) and R['fila']['monto'] == 470000 and 'Pagadas ✓' in R['fila']['texto']   # v7.116 · 6bw.4 (opción 13): el rótulo es «Pagadas ✓» (antes «Pagadas este mes ✓»); v7.82.1 · spec 6y.1 (K003 A): sin deudas con saldo el ✓ sale siempre que la fila se vea («Pagadas este mes ✓»); antes «Tus pagos de este mes» sin ✓ si no llegaba al pago al mes
    R['ok_91292_en_todas_partes'] = ok and partes(e)['total'] == 91292
    R['errores'] = errs; await ctx.close(); return R


# ---------- controles: lo que no cambia (pasan con 475c08b) ----------
async def rc1(nueva):
    """(control) «Lo básico» sigue con ₡800,000 y abre su hoja; «Gastos del año» con ₡28,708 baja a su tarjeta; arriba sigue «Lo que te queda» ₡41,292 con
       la cajita «Por día» con «unos ₡1,300» (v7.66, spec 6o.1 C7: antes «Por semana: unos ₡9,000…», que se quitó); el recibo de Hoy conserva «Hasta que te paguen», «Te quedan ₡41,292» y los nombres de sus filas
       («No entra: nombres nuevos en el recibo»)."""
    e = BASE(); ctx, pg, errs = await nueva(estado=e); R = {}
    await ir(pg, 'savings')
    R['ok_arriba'] = await pg.evaluate("(()=>{const c=__rt.tarjetaArriba();return !!c&&/^Lo que te queda$/i.test(__rt.N(c.querySelector('.eyebrow').textContent))&&__rt.arriba()===41292&&!/Por semana/.test(c.textContent)&&!!document.querySelector('#view #mnDay')&&__rt.N(document.querySelector('#view #mnDay').textContent).includes('₡'+(Math.floor(Math.floor(41292/paydays().days)/100)*100).toLocaleString('en-US'))&&!/unos/.test(document.querySelector('#view #mnDay').textContent)})()")   # v7.70, 6q.8 1 A
    b = await fila(pg, r'^Lo básico$')
    R['ok_lo_basico_800000'] = bool(b) and b['monto'] == 800000
    ab = await tocar(pg, fila_js(r'^Lo básico$'), 'b')
    # 20 nov (spec 6v8.45 y P178): sin PRO, el PRO está siempre prendido y la fila «Lo básico» abre la hoja «Lo básico hasta tu día de pago» (fila 35);
    # sin grupos trae el número de la tarjeta (pfSigned(X) de bgState()). Antes: la hoja corta con un campo (#eEss), que solo salía con el PRO apagado.
    R['hoja_lo_basico'] = await pg.evaluate("(()=>{const b=document.getElementById('sheetBody'),n=b&&b.querySelector('.tp-num .big');return {h3:__rt.N((b&&b.querySelector('h3')||{}).textContent),num:n?__rt.N(n.textContent):null,esperado:pfSigned(bgState().X)}})()")
    R['ok_lo_basico_abre_su_hoja'] = ab and await pg.evaluate("__rt.abierta()") and R['hoja_lo_basico']['h3'] == 'Lo básico hasta tu día de pago' and R['hoja_lo_basico']['num'] == R['hoja_lo_basico']['esperado']
    await cerrar_hoja(pg)
    y = await fila(pg, r'^Gastos del año$')
    R['ok_gastos_28708'] = bool(y) and y['monto'] == 28708
    await tocar(pg, fila_js(r'^Gastos del año$'), 'y', 1500)
    # v8 · spec 6v8.1 fila 35: la fila «Gastos del año» abre la pantalla «Gastos del año» (shYrList) en lugar de bajar al bloque (#yearlyCard sale de la pantalla).
    # Antes: ok_gastos_baja_a_su_tarjeta. Ahora: abre esa hoja, con su título y cada gasto del año anotado, y el bloque no se ve.
    R['hoja_gastos'] = await pg.evaluate("(()=>{const h=__rt.hoja();return {abierta:h.abierta,h3:h.h3,texto:h.texto.slice(0,160)}})()")
    R['ok_gastos_abre_su_lista'] = R['hoja_gastos']['abierta'] and R['hoja_gastos']['h3'] == 'Gastos del año' and all(n in R['hoja_gastos']['texto'] for n in ('Marchamo', 'Riteve')) \
        and await pg.evaluate("(()=>{const c=document.getElementById('yearlyCard');return !c||c.getClientRects().length===0})()")
    await cerrar_hoja(pg)
    h, rec = await leer_hoy_y_recibo(pg)
    R['ok_hoy_41292'] = h == 41292   # spec 6l T6 opción A: el recibo se quitó (antes ok_recibo_conserva y ok_recibo_mismos_nombres)
    R['errores'] = errs; await ctx.close(); return R


async def rc2(nueva):
    """(control) Sin nada apartado desde el día de pago no hay «Apartado ✓»; «Agregué» en la tarjeta del ahorro (en Progreso desde la v7.83, spec 6z.1)
       abre su hoja; anotar ₡60,000 pone «Apartado ✓» en Tu plata y el ahorro sube a ₡1,860,000."""
    e = BASE(); e['fund']['log'] = [x for x in e['fund']['log'] if x['date'] < '2026-09-24']
    ctx, pg, errs = await nueva(estado=e); R = {}
    await ir(pg, 'savings')
    R['ok_sin_check_al_inicio'] = 'Apartado ✓' not in ((await fila(pg, FONDO_RE)) or {}).get('texto', 'Apartado ✓')
    await ir(pg, 'progress')   # v7.83 · spec 6z.1
    ab = await tocar(pg, "[...document.querySelectorAll('#view button')].find(b=>__rt.N(b.textContent)==='Agregué')", 'ag')
    R['ok_agregue_abre_su_hoja'] = ab and await pg.evaluate("__rt.abierta()") and await pg.locator('#sheetBody input').count() >= 1
    if R['ok_agregue_abre_su_hoja']:
        await pg.fill('#sheetBody input', '60000')
        await tocar(pg, "[...document.querySelectorAll('#sheetBody button')].find(b=>/^(Guardar|Save)$/.test(__rt.N(b.textContent)))", 'g', 900)
    await cerrar_hoja(pg); await ir(pg, 'savings')
    R['ok_apartado_check'] = 'Apartado ✓' in ((await fila(pg, FONDO_RE)) or {}).get('texto', '')
    await ir(pg, 'progress')   # v7.83 · spec 6z.1: el saldo está en la tarjeta del ahorro de Progreso
    R['ok_ahorro_1860000'] = await pg.evaluate("(()=>{const c=document.getElementById('fundProg');return !!c&&__rt.N(c.querySelector('.big').textContent)==='₡1,860,000'})()")
    R['errores'] = errs; await ctx.close(); return R


async def rc3(nueva):
    """(control, R6 solo cuando no hay deudas con saldo) Con las deudas con saldo y un pago de ₡50,000 hoy a Carro, la parte de deudas sigue siendo el pago al mes:
       «Tus deudas» ₡520,000 y lo que te queda ₡41,292 arriba, en Hoy y en el recibo."""
    e = BASE(); e['payments'].append({'id': 'z1', 'debt': 'd3', 'date': '2026-10-03', 'total': 50000, 'interest': 0, 'ins': 0})
    ctx, pg, errs = await nueva(estado=e); R = {}
    await ir(pg, 'savings')
    # v7.70.2, spec 6t.1: con ₡50,000 pagados de ₡520,000, «Tus deudas» va en dos filas: «Pagado ✓ −₡50,000» y «Por pagar −₡470,000»; juntas, el pago al mes
    fs = await pg.evaluate(f"__rt.filas().filter(f=>new RegExp({json.dumps(DEUDAS_RE)},'i').test(f.label)).map(f=>({{sub:f.sub,monto:f.monto}}))")
    R['filas_deudas'] = fs
    R['ok_dos_filas_50000_y_470000'] = [abs(f['monto'] or 0) for f in fs] == [50000, 470000] and bool(re.search(r'Pagado|Paid', fs[0].get('sub') or ''))
    R['ok_filas_suman_520000'] = sum(abs(f['monto'] or 0) for f in fs) == 520000
    R['ok_arriba_41292'] = await pg.evaluate("__rt.arriba()") == 41292
    h, rec = await leer_hoy_y_recibo(pg)
    R['ok_hoy_41292'] = h == 41292   # spec 6l T6: sin recibo (antes ok_hoy_y_recibo_41292)
    R['errores'] = errs; await ctx.close(); return R


async def rc4(nueva):
    """(control, cuenta sin céntimos) En el ejemplo base el número de arriba, Hoy y el recibo (título, total y resta de sus filas) dan ₡41,292, como el modelo."""
    e = BASE(); ctx, pg, errs = await nueva(estado=e); R = {}
    t = await leer_todo(pg)
    rec = t['recibo'] or {}
    vals = [t['lista']['arriba'], t['hoy'], t['lista']['total'], t['lista']['resta']]   # spec 6l T6: sin recibo; en su lugar, el total y la resta de «Tu mes»
    R['valores'] = vals
    R['ok_todo_41292'] = vals == [partes(e)['total']] * 4 == [41292] * 4
    R['errores'] = errs; await ctx.close(); return R


async def rc5(nueva):
    """(control) El 3 de octubre Hoy no pide el aguinaldo (fuera de 1 nov – 20 dic). Anotarlo en Tu plata (₡1,000,000) muestra qué hacer con él."""
    e = BASE(); ctx, pg, errs = await nueva(estado=e); R = {}
    await ir(pg, 'today')
    R['ok_octubre_no_lo_pide'] = 'Tu aguinaldo' not in await pg.evaluate("document.getElementById('view').textContent")
    await ir(pg, 'savings')
    # v7.64 · spec L32 7c-a: el aguinaldo se anota en la hoja «Lo que te llega al mes» y la sugerencia sale ahí mismo. v7.66 · 6o.2 b: por «Cambiar», el campo #sAgui
    # y «Guardar» (antes el campo #agui, que se guardaba al salir)
    R['pre_abrio_la_hoja'] = await tocar(pg, fila_js(INGRESO_RE), 'ing')
    await tocar(pg, "document.querySelector('#sheetBody [data-action=ing-edit]')", 'cambiar')
    await pg.fill('#sAgui', '1000000'); await tocar(pg, "document.querySelector('#sheetBody [data-action=ing-save]')", 'guardar', 700)
    R['ok_plan_del_aguinaldo'] = 'te sugiero' in await pg.evaluate("document.getElementById('sheetBody').textContent")
    R['errores'] = errs; await ctx.close(); return R


async def rc6(nueva):
    """(control) Tu plata sigue mostrando la frase del día (la misma de tipOfDay(), apoyo).
       v7.64 · spec 6m.1 j: la frase del día sale de Tu plata y va al final de Hoy; el control pasa a ser que Hoy la muestra (y r16 comprueba que Tu plata ya no)."""
    e = BASE(); ctx, pg, errs = await nueva(estado=e); R = {}
    await ir(pg, 'today')
    R['ok_frase_del_dia'] = await pg.evaluate("(()=>{const d=document.createElement('div');d.innerHTML=tipOfDay().txt;const x=__rt.N(d.textContent);return x.length>10&&__rt.N(document.getElementById('view').textContent).includes(x)})()")
    R['errores'] = errs; await ctx.close(); return R


async def rc7(nueva):
    """(control) Recorrido de Tu plata, paso 1: «Lo que te queda» e ilumina la tarjeta del número."""
    e = BASE(); ctx, pg, errs = await nueva(estado=e); R = {}
    await ir(pg, 'savings')
    ok_d = await tocar(pg, "document.querySelector('#view [data-action=tour], .brand-bar [data-action=tour]')", 'tour', 1500)
    # v8, spec 6v8.29 (a), regla 3 del ajuste del marco (Wil 16 nov 23:06:29Z): lo que va de borde a borde (la franja azul) se ilumina por lo que tiene
    # adentro, no por la caja de #moneyCard (que en la v8 es transparente y baja 8 px más que el azul). Se mide la tinta: cada renglón de texto
    # de la tarjeta de arriba (el número y sus rótulos) dentro del marco. Con un marco que corta el número o el rótulo, falla
    q = await pg.evaluate("(()=>{const c=__rt.tarjetaArriba(),m=__rt.marco();const L=[];if(c){const w=document.createTreeWalker(c,NodeFilter.SHOW_TEXT);for(let n=w.nextNode();n;n=w.nextNode()){if(!n.nodeValue.trim()||!n.parentElement.checkVisibility())continue;const g=document.createRange();g.selectNodeContents(n);for(const x of g.getClientRects())if(x.width>1&&x.height>1)L.push([x.left,x.top,x.right,x.bottom])}}const a=c?__rt.caja(c):null;return {t:__rt.N((document.getElementById('tourT')||{}).textContent),renglones:L.length,caja:a,marco:m,dentro:!!m&&L.length>=2&&L.every(a=>a[0]>=m[0]-1&&a[1]>=m[1]-1&&a[2]<=m[2]+1&&a[3]<=m[3]+1)}})()")
    R['paso1'] = q
    R['ok_paso1_lo_que_te_queda'] = ok_d and q['t'] == 'Lo que te queda' and q['dentro']
    R['errores'] = errs; await ctx.close(); return R


async def rc8(nueva):
    """(control, inglés) La pestaña se llama «Money», arriba «What you have left» y la cajita «Per day» (v7.66, spec 6o.1: antes «Per week…»); el recibo «Until payday»."""
    e = BASE(lang='en'); ctx, pg, errs = await nueva(estado=e); R = {}
    await ir(pg, 'savings')
    R['pestana'] = await pg.evaluate("(()=>{const o=document.querySelector('.tabs .tab.on');return o?[__rt.N(o.textContent),__rt.N(o.lastChild&&o.lastChild.textContent)]:null})()")
    R['ok_pestana_money'] = bool(R['pestana']) and R['pestana'][1] == 'Money'
    R['ok_arriba_en_ingles'] = await pg.evaluate("(()=>{const c=__rt.tarjetaArriba();return !!c&&/What you have left/i.test(c.textContent)&&!/Per week/.test(c.textContent)&&/^Per day/.test(__rt.N((document.querySelector('#view #mnDay')||{}).textContent||''))})()")
    await ir(pg, 'today')   # spec 6l T6: sin recibo; «Until payday» queda en la tarjeta de Today (antes ok_recibo_until_payday)
    R['ok_hoy_until_payday'] = await pg.evaluate("(()=>{const c=document.getElementById('untilCard');return !!c&&__rt.N(c.querySelector('.eyebrow').textContent)==='Until payday'})()")
    R['errores'] = errs; await ctx.close(); return R


async def rc9(nueva):
    """(control) A 320 × 568, de día y de noche: Hoy y Tu plata no se corren de lado."""
    R = {}; E = []
    for tema in ('light', 'dark'):
        ctx, pg, errs = await nueva(W=320, H=568, tema=tema, estado=BASE())
        for tb in ('today', 'savings'):
            await ir(pg, tb)
            R[f'ok_{tema}_{tb}_sin_desborde'] = await pg.evaluate("document.documentElement.scrollWidth<=innerWidth")
        E += errs; await ctx.close()
    R['errores'] = E; return R


CASOS = {'r01': r01, 'r02': r02, 'r03': r03, 'r04': r04, 'r05': r05, 'r06': r06, 'r07': r07, 'r08': r08, 'r09': r09, 'r10': r10,
         'r11': r11, 'r12': r12, 'r13': r13, 'r14': r14, 'r15': r15, 'r16': r16, 'r17': r17, 'r18': r18, 'r19': r19, 'r20': r20, 'r21': r21,
         'rc1': rc1, 'rc2': rc2, 'rc3': rc3, 'rc4': rc4, 'rc5': rc5, 'rc6': rc6, 'rc7': rc7, 'rc8': rc8, 'rc9': rc9}


async def principal():
    resumen = {}; fallos = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)

        async def nueva(W=390, H=844, reloj=HOY, tema='light', estado=None):
            ctx = await b.new_context(viewport={'width': W, 'height': H}, locale='es-CR', timezone_id='America/Costa_Rica', color_scheme=tema, service_workers='block')
            ctx.set_default_timeout(10000)
            await ctx.add_init_script(RT_JS)
            pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
            await pg.clock.install(time=reloj)
            if estado is not None:
                await pg.goto(BASE_URL + '/manifest.webmanifest')
                await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(estado)])
                await pg.goto(APP); await esperar(pg, 700); await quieto(pg, 100, 3000)
                await pg.reload(); await esperar(pg, 800); await quieto(pg, 100, 3000)   # la primera apertura da los logros y sus avisos; la segunda abre limpia
                if not await cargado(pg, estado):
                    PRE.append(f'los datos de la prueba no se cargaron ({W}×{H})')
            else:
                await pg.goto(APP); await esperar(pg, 700); await quieto(pg, 100, 3000)
            return ctx, pg, errs
        for nombre, fn in CASOS.items():
            if SOLO and not any(nombre.startswith(s) for s in SOLO.split(',')):
                continue
            PRE.clear()
            try:
                R = await fn(nueva)
            except Exception as ex:
                import traceback
                R = {'excepcion': (type(ex).__name__ + ': ' + str(ex).splitlines()[0])[:300], 'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'rtest.py' in l][-2:]}
            R['pre_datos_cargados'] = not PRE
            if PRE:
                R['info_pre'] = list(PRE)
            malos = [k for k, v in R.items() if k.startswith('ok_') and not v]
            if 'excepcion' in R: malos.append('excepcion')
            errs_ = [x for k, v in R.items() if k.startswith('errores') for x in v]
            if errs_: malos.append('errores de consola')
            prep = [k for k, v in R.items() if k.startswith('pre_') and not v]
            R['_resultado'] = ('NO SE PUDO PREPARAR: ' + ', '.join(prep) + (' · ' if malos else '') if prep else '') + ('FALLA: ' + ', '.join(malos) if malos else ('' if prep else 'PASA'))
            print(json.dumps({'caso': nombre, **R}, ensure_ascii=False)); sys.stdout.flush()
            resumen[nombre] = R['_resultado']
            if malos or prep: fallos.append((nombre, prep + malos))
        await b.close()
    print('\nRESUMEN (' + FUENTE + ')')
    for k, v in resumen.items():
        print(f'  {k:5s} {v}')
    assert not fallos, 'fallan: ' + json.dumps(fallos, ensure_ascii=False)
    print('TODO PASA')


if __name__ == '__main__':
    asyncio.run(principal())
