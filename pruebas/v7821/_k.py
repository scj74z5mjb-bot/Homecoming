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
    m = re.search(r"Terminás todo en (?:unos )?(\d+) mes", t)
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


# ---------------------------------------------------------------- lo que hace una persona
async def hoja_texto(pg):
    return await pg.evaluate("()=>{const s=document.getElementById('sheet'),b=document.getElementById('sheetBody');" + N_JS +
                             "return s&&s.classList.contains('open')&&b?n(b.innerText):''}")


async def pagar_ui(pg, nombre, monto=None, era_todo=None):
    """«Ya pagué» de Hoy (anota la primera fila pendiente): comprueba que la hoja es la de `nombre`, escribe el monto si se da (si no, deja el que
    propone), deja el interés que propone y toca «Anotar el pago». Si la app pregunta «¿Pagaste todo lo de …?», contesta «Sí, era todo»
    (era_todo=True) o «No, me falta pagar». Devuelve lo que pasó (para el JSON)."""
    await ir(pg, 'today')
    await pg.click('#view [data-action=pay]'); await esperar(pg, 700)
    h = await hoja_texto(pg)
    o = {'deuda': nombre, 'hoja_es_de_la_deuda': nombre in h}
    o['propone'] = await pg.input_value('#pTotal')   # lo que trae la hoja antes de escribir nada
    if monto is not None:
        await pg.fill('#pTotal', str(monto)); await esperar(pg, 250)
    o['total'] = await pg.input_value('#pTotal')
    o['interes'] = await pg.input_value('#pInt') if await pg.locator('#pInt').count() else None   # una compra a cuotas no tiene interés
    await pg.click('#sheet [data-action=pay-confirm]'); await esperar(pg, 800)
    if await pg.locator('#sheet [data-action=pay-all]').count():
        txt = 'Sí, era todo' if era_todo else 'No, me falta pagar'
        o['pregunta'] = txt
        await pg.click(f'#sheet [data-action=pay-all]:has-text("{txt}")'); await esperar(pg, 900)
    await esperar(pg, 600)
    await cerrar_avisos(pg)
    return o


async def extra_ui(pg, monto, deuda_id):
    """«Anotar un pago extra» de Hoy (lo que la Revisión llama «Me cayó plata extra», extraConfirm): monto, deuda, «Anotar el pago extra»."""
    await ir(pg, 'today')
    await pg.evaluate("document.querySelector('#view [data-action=extra]').click()"); await esperar(pg, 700)
    await pg.fill('#xAmt', str(monto)); await esperar(pg, 200)
    await pg.select_option('#xDebt', deuda_id); await esperar(pg, 200)
    await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «¿De dónde salió esta plata?» → «De otro lado», el pago extra de siempre (K175, 29 nov)
    await pg.click('#sheet [data-action=extra-confirm]'); await esperar(pg, 900)
    o = {'hoja_despues': (await hoja_texto(pg))[:200]}
    if await pg.locator('#confirm.open #confirmYes').count():
        o['pregunta'] = await pg.evaluate("()=>document.getElementById('confirm').innerText.replace(/\\s+/g,' ').slice(0,200)")
        await pg.click('#confirmYes'); await esperar(pg, 900)
    await esperar(pg, 500)
    await cerrar_avisos(pg)
    return o


async def deshacer_ui(pg):
    """Progreso › «Historial de pagos ›» › «Deshacer el último pago» (al final de la hoja) › confirmar.
       v7.111 · spec 6cb: «Deshacer el último pago» ya no está en Progreso: va al final de la hoja «Historial de pagos» (`shPays`), que abre
       la fila de Progreso, «con el mismo botón y la misma confirmación». Sin la fila o sin el botón en la hoja: {'boton': False}."""
    await ir(pg, 'progress')
    fila = pg.locator('#view [data-action=pays]')
    if not await fila.count():
        return {'boton': False}
    await fila.first.scroll_into_view_if_needed(); await fila.first.click(); await esperar(pg, 700)
    loc = pg.locator('#sheet.open [data-action=undo-pay]')
    if not await loc.count():
        await cerrar_avisos(pg)
        return {'boton': False}
    await loc.first.scroll_into_view_if_needed(); await loc.first.click(); await esperar(pg, 600)
    ok = False
    if await pg.locator('#confirm.open #confirmYes').count():
        await pg.click('#confirmYes'); ok = True; await esperar(pg, 1000)
    await cerrar_avisos(pg)
    return {'boton': True, 'confirmado': ok}


async def lista_del_mes(pg):
    """«Pagos de este mes» (Hoy › «Ver los N pagos del mes» o la tarjeta del pago): el texto de la hoja, o '' si Hoy no la ofrece."""
    await ir(pg, 'today')
    loc = pg.locator('#view [data-action=month]')
    if not await loc.count():
        return ''
    await loc.first.click(); await esperar(pg, 700)
    t = await hoja_texto(pg)
    await cerrar_hoja(pg)
    return t


async def stickers(pg):
    """Los logros «la primera deuda pagada» (debt1) y «todas pagadas» (debtall): ACH[].done() y si están en S.earned."""
    return await pg.evaluate("""()=>{const o={};for(const id of ['debt1','debtall']){const a=ACH.find(x=>x.id===id);
      const e=S.earned;const en=Array.isArray(e)?e.includes(id):!!(e&&e[id]);o[id]={hecho:!!(a&&a.done()),ganado:en}}return o}""")


async def calendario(pg):
    """Descarga los recordatorios (.ics, data-action=reminders, el mismo de Ajustes y de Hoy) y devuelve los SUMMARY. None si no descargó nada."""
    try:
        async with pg.expect_download(timeout=4000) as dl:
            await pg.evaluate("()=>{const b=document.createElement('button');b.dataset.action='reminders';b.style.cssText='position:fixed;top:0;left:0';document.getElementById('view').appendChild(b);b.click();b.remove()}")
        d = await dl.value
        txt = open(await d.path(), encoding='utf-8').read()
    except Exception:  # noqa: BLE001
        await cerrar_avisos(pg)
        return None
    await cerrar_avisos(pg)
    txt = re.sub(r'\r?\n[ \t]', '', txt)
    return sorted(set(l.split(':', 1)[1].strip() for l in txt.splitlines() if l.startswith('SUMMARY')))


async def respaldo(pg):
    """El archivo de respaldo (data-action=backup) como dict."""
    async with pg.expect_download(timeout=6000) as dl:
        await pg.evaluate("()=>{const b=document.createElement('button');b.dataset.action='backup';document.getElementById('view').appendChild(b);b.click();b.remove()}")
    d = await dl.value
    return json.loads(open(await d.path(), encoding='utf-8').read())


async def restaurar(pg, archivo):
    """Ajustes › restaurar: pone el archivo en #restoreFile y contesta «Restaurar» si la app pregunta."""
    await pg.set_input_files('#restoreFile', archivo); await esperar(pg, 1000)
    pregunto = False
    if await pg.locator('#confirm.open #confirmYes').count():
        pregunto = True
        await pg.click('#confirmYes'); await esperar(pg, 1200)
    aviso = await pg.evaluate("()=>{const t=document.getElementById('toast');return t?t.innerText.replace(/\\s+/g,' '):''}")
    await cerrar_avisos(pg)
    return {'pregunto': pregunto, 'aviso': aviso}


QUIN_JS = "(L)=>{" + N_JS + r"""
 return [1,2].map(k=>{const b=document.getElementById('pfQB'+k);if(!b)return null;const o={};
   for(const r of b.querySelectorAll('.runway')){const s=n((r.querySelector('span')||{}).textContent),v=n((r.querySelector('strong')||{}).textContent);
     for(const [x,l] of Object.entries(L))if(s===l)o[x]=v;}return o})}"""


async def quincena(pg):
    """PRO «Por quincena» en Tu plata: las cajitas «Primera» y «Segunda» (#pfQ1, #pfQ2) y la hoja que abren («Entra», «Sale», «Queda»)."""
    await ir(pg, 'savings')
    # v7.95 · spec 6an: afuera hay una sola cajita (#pfQNow); las dos quincenas (antes #pfQ1, #pfQ2) se leen en la hoja que abre: el «Queda» de cada caja
    caj = []
    hoja_ = None
    if await pg.locator('#pfQNow').count():
        await pg.locator('#pfQNow').scroll_into_view_if_needed(); await pg.click('#pfQNow'); await esperar(pg, 600)
        caj = await pg.evaluate("()=>[1,2].map(k=>{const b=document.getElementById('pfQB'+k);const st=b?[...b.querySelectorAll('.runway strong')]:[];return st.length?st[st.length-1].textContent.replace(/\\s+/g,' ').trim():null})")
    else:
        caj = [None, None]
    if await pg.locator('#pfQNow').count():
        lab = await pg.evaluate("()=>{const L=I18N[S.lang];const c=s=>String(s||'').replace(/<[^>]+>/g,'').trim();return {entra:c(L.pp_in),sale:c(L.pp_out),queda:c(L.pp_rest)}}")
        hoja_ = await pg.evaluate(QUIN_JS, lab)
        await cerrar_hoja(pg)
    return caj, hoja_
