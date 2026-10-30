"""_k.py · lo que comparten k003.py y k002.py (v7.82.1, spec 6y). No es una prueba.

Escrito desde el spec 6y y la Revisión del 30 oct (/mnt/project-files/revision/k002-k003-revision-2026-10-30.md), SIN leer app/index.html para
decidir lo esperado (regla 12). De la app solo se usa lo que ya existía para LLEGAR a cada pantalla y, como la sonda de Revisión (sonda_k.py),
las funciones que ya estaban expuestas para armar estados y leer datos de apoyo (S, monthPayments, monthParts, simulate, planEndQ, ACH, ...).

- APP_DIR=/ruta/app elige la app (sin APP_DIR: ../app desde pruebas/). BASE_DIR=/ruta/app elige la copia congelada de la v7.82 (sin el arreglo)
  con la que se compara lo que NO cambia (por omisión /tmp/claude-0/s7821-base/app).
- Cada carpeta se sirve con http.server en un puerto al azar (service workers bloqueados).
- Reloj fijo: viernes 2 oct 2026, 10:00 en Costa Rica (el de la Revisión); el mes siguiente, 2 nov 2026.
- El estado se escribe en localStorage desde una página del mismo origen que no es la app (manifest.webmanifest) y la app se abre de nuevo.
"""
import asyncio, copy, functools, json, os, random, re, socket, sys, threading, traceback
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.abspath(os.environ.get('APP_DIR') or os.path.join(AQUI, '..', '..', 'app'))
BASE_DIR = os.path.abspath(os.environ.get('BASE_DIR') or '/tmp/claude-0/s7821-base/app')
CHROME = os.environ.get('CHROME') or None
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
KEY = 'homecoming.v7.proto'
OCT2 = '2026-10-02T10:00:00-06:00'
NOV2 = '2026-11-02T10:00:00-06:00'


def _puerto():
    for _ in range(200):
        p = random.randint(20000, 60000)
        with socket.socket() as s:
            try:
                s.bind(('127.0.0.1', p)); return p
            except OSError:
                continue
    raise RuntimeError('sin puerto libre')


def servir(carpeta):
    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    for _ in range(20):
        try:
            srv = ThreadingHTTPServer(('127.0.0.1', _puerto()), functools.partial(H, directory=carpeta)); break
        except OSError:
            continue
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_address[1]}'


URL_APP = servir(APP_DIR)
URL_BASE = servir(BASE_DIR) if os.path.isdir(BASE_DIR) else None


# ---------------------------------------------------------------- estados (la forma de pruebas/lista6l/_comun.py, inventados)
def deuda(id, name, type, balance, min, due, apr=None, **k):
    d = {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': (0 if type == 'cuotas' else 30) if apr is None else apr,
         'min': min, 'due': due, 'ins': 0}
    d.update(k); return d


def estado(debts, payments=(), **k):
    e = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 900000, 'hours': 173,
         'essentials': 400000, 'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True, 'debts': list(debts),
         'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': list(payments), 'toured': True,
         'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}}
    e.update(k); return e


def pago(id, debt, date, total, interest=0):
    return {'id': id, 'debt': debt, 'date': date, 'total': total, 'interest': interest, 'ins': 0}


# ---------------------------------------------------------------- navegador
async def esperar(pg, ms=450):
    await pg.wait_for_timeout(ms)


async def nueva(b, est=None, url=None, reloj=OCT2, W=390, H=844, init=()):
    """Un contexto nuevo con la app (url = URL_APP o URL_BASE), el reloj fijo y, si se da, el estado puesto en localStorage."""
    url = url or URL_APP
    ctx = await b.new_context(viewport={'width': W, 'height': H}, locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block',
                              reduced_motion='reduce', accept_downloads=True)
    ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(60000)
    for s in init:
        await ctx.add_init_script(s)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' and 'favicon' not in m.location.get('url', '') else None)
    if reloj:
        await pg.clock.install(time=reloj)
    if est is not None:
        await pg.goto(url + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
    await pg.goto(url + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 900)
    await cerrar_recorrido(pg)
    await cerrar_avisos(pg)
    return ctx, pg, errs


async def cerrar_recorrido(pg):
    sk = pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible():
        await sk.first.click(); await esperar(pg, 400)


async def cerrar_avisos(pg):
    """Los avisos de logro (y cualquier hoja abierta al entrar) no deben tapar los clics que siguen."""
    for _ in range(6):
        abierta = await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')}")
        if not abierta:
            break
        await cerrar_hoja(pg)


async def cerrar_hoja(pg):
    for _ in range(6):
        st = await pg.evaluate("""()=>{const s=document.getElementById('sheet'),c=document.getElementById('confirm');
          return {abierta:!!s&&s.classList.contains('open'),full:!!s&&s.classList.contains('full'),pregunta:!!c&&c.classList.contains('open')}}""")
        if not st['abierta']:
            break
        if st['full'] and not st['pregunta'] and await pg.locator('#fullBar button').count():
            await pg.click('#fullBar button')
        else:
            await pg.click('#shade', position={'x': 100, 'y': 8}, force=True)
        await esperar(pg, 450)
    if await pg.evaluate("typeof setScr!=='undefined'&&!!setScr&&!document.getElementById('sheet').classList.contains('open')"):
        if await pg.locator('[data-action=set-close]').count():
            await pg.click('[data-action=set-close]'); await esperar(pg, 450)


async def ir(pg, tab):
    await cerrar_hoja(pg)
    await pg.click(f'.tabs [data-tab={tab}]'); await esperar(pg, 500)
    await pg.evaluate("()=>window.scrollTo(0,0)"); await esperar(pg, 200)


N_JS = "const n=s=>String(s==null?'':s).replace(/[\\u00a0\\u202f\\u2009]/g,' ').replace(/\\s+/g,' ').trim();"


def dinero(s):
    """'−₡30,633' → -30633 ; '₡469,367' → 469367 ; '$1,030' → 1030 ; None si no hay número."""
    if s is None:
        return None
    s = str(s).replace('−', '-')
    m = re.search(r'(-?)\s*[₡$]?\s*(\d[\d,]*(?:\.\d+)?)', s)
    if not m:
        return None
    v = float(m.group(2).replace(',', ''))
    return -v if m.group(1) else v


# «Tu mes» en Tu plata: las filas de la lista (#payOrder .row-btn), las de «Tus deudas» y el total «Lo que te queda» (#mnTot).
TU_MES_JS = "()=>{" + N_JS + r"""
 const rows=[...document.querySelectorAll('#payOrder .row-btn')].map(b=>{const nm=b.querySelector('.name');const sm=nm&&nm.querySelector('small');
   return {nombre:nm?n([...nm.childNodes].filter(x=>x.nodeType===3).map(x=>x.textContent).join('')):'',chica:sm?n(sm.textContent):'',monto:n((b.querySelector('.amt')||{}).textContent),ok:b.classList.contains('ok')}});
 const tot=document.querySelector('#mnTot');
 return {filas:rows,total:tot?n(tot.textContent):null}}"""

HOY_JS = "()=>{" + N_JS + r"""
 const c=document.getElementById('untilCard');const d=c&&(c.querySelector('.dato')||c);
 const f=document.querySelector('#view .focus-card');
 return {hasta:d?n(d.textContent):null,foco:f?n(f.innerText).slice(0,300):null}}"""


async def tu_mes(pg):
    """Lee «Tu mes» en Tu plata: [{nombre, chica, monto, ok}], el total, y las filas de «Tus deudas» como textos «chica monto [✓ ok]»."""
    await ir(pg, 'savings')
    o = await pg.evaluate(TU_MES_JS)
    deudas = [r for r in o['filas'] if r['nombre'] in ('Tus deudas', 'Your debts')]
    o['deudas'] = [(r['chica'] + ' ' + r['monto']).strip() for r in deudas]
    o['deudas_ok'] = [r['ok'] for r in deudas]
    o['queda'] = dinero(o['total'])
    if o['total'] and re.search(r'no alcanza|short by', o['total'], re.I) and o['queda'] is not None:
        o['queda'] = -abs(o['queda'])
    return o


async def hoy(pg):
    """Hoy: el número de la cajita «Hasta tu día de pago» (#untilCard: lo que te queda) y el texto de la tarjeta de arriba («Tu próximo pago»)."""
    await ir(pg, 'today')
    o = await pg.evaluate(HOY_JS)
    o['queda'] = dinero(o['hasta'])
    if o['hasta'] and re.search(r'no alcanza|short by', o['hasta'], re.I) and o['queda'] is not None:
        o['queda'] = -abs(o['queda'])
    return o


async def plan_deudas(pg):
    """Deudas, «Tu plan»: «Terminás todo en unos {n} meses.» y «Lo de más va a {nombre}.» (el texto de la pantalla)."""
    await ir(pg, 'debts')
    t = await pg.evaluate("()=>String(document.getElementById('view').innerText).replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ')")
    m = re.search(r'Terminás todo en unos? (\d+) mes', t) or re.search(r'Terminás todo (en [^.]+)\.', t)
    a = re.search(r'Lo de más va a ([^.]+)\.', t)
    term = re.search(r'Terminás[^.]*\.', t)
    return {'termina_txt': term.group(0) if term else None, 'meses': (int(m.group(1)) if m and m.group(1).isdigit() else None), 'mas_a': a.group(1).strip() if a else None}


# Lo que no debe cambiar (se compara con la copia congelada): la lista «Pagos de este mes» (monthPayments) y el motor (simulate, planEndQ).
FIRMA_JS = r"""()=>{const r2=x=>Math.round((+x||0)*100)/100;
 const mp=monthPayments().map(x=>({id:x.d.id,amount:r2(x.amount),paid:!!x.paid,paidTotal:r2(x.paidTotal),plan:r2(x.plan),all:!!x.all,rest:x.rest==null?null:r2(x.rest)}));
 let sim=null,fin=null;try{const P=simulate(S.debts,S.budget,S.method);sim={months:P.months,interest:r2(P.interest!=null?P.interest:P.totalInterest)};
   const e=planEndQ(S.debts,S.budget,S.method,P,monthPayments());fin={m:e.m,q:e.q}}catch(e){sim='ERR '+e.message}
 return {mp,sim,fin}}"""


def resumen_y_assert(nombre, resultados):
    fallan = [k for k, v in resultados.items() if not v.get('ok')]
    print(json.dumps({'resumen': nombre, 'app': APP_DIR, 'casos': len(resultados), 'pasan': len(resultados) - len(fallan), 'fallan': fallan},
                     ensure_ascii=False))
    sys.stdout.flush()
    assert not fallan, nombre + ' falla: ' + ', '.join(fallan)


async def correr(casos, nombre):
    """casos = [(clave, fn(b) -> dict con 'ok')]. Imprime un JSON por caso. Los errores de consola hacen fallar el caso."""
    R = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for k, fn in casos:
            if SOLO and k not in SOLO:
                continue
            try:
                o = await fn(b)
            except Exception as ex:  # noqa: BLE001
                o = {'ok': False, 'excepcion': (type(ex).__name__ + ': ' + str(ex))[:500],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v7821' in l][-4:]}
            errs = o.get('errores') or []
            if errs:
                o['ok'] = False
            print(json.dumps({'caso': k, **o}, ensure_ascii=False, default=str)); sys.stdout.flush()
            R[k] = o
        await b.close()
    resumen_y_assert(nombre, R)
