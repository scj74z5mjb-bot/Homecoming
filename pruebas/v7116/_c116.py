"""_c116.py · lo que comparten las pruebas de la v7.116 (spec 6bu, 6bv y 6bw). No es una prueba.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código de la v7.116, desde el texto del spec. De la app se usa solo lo
que ya existía en la v7.115 para LLEGAR (el estado en localStorage, S, save(), render(), las hojas con sus funciones de abrir: shSettings,
shEss, shBudget, shIncome…, wizOpen, closeSheet, los ids y data-action de los campos) y para LEER (el DOM, el valor de los campos, S, I18N
solo en la prueba de paridad). Lo esperado sale del spec y de cuentas escritas en cada prueba, nunca de la app.

App que se prueba: APPDIR=carpeta (o el primer argumento); sin nada, ../../app. La v7.115 congelada (para los controles «igual que la
v7.115» y la prueba diferencial): la carpeta app/ del commit V115_REV (a6787f8f, igual a f6078d4d en app/), sacada con `git archive`;
V115=<carpeta> para usar otra. Cada caso imprime un JSON con sus ok_*; los ok_control_* tienen que pasar con la v7.115 y con la v7.116, los
demás ok_* son lo nuevo (fallan con la v7.115). SOLO=caso1,caso2 elige casos (un nombre que no existe sale con
error 2, sin correr nada). Al final, assert.

Reloj fijo (pg.clock.install: la fecha es la que pide cada caso y los temporizadores corren). Solo Chromium; no comprobado en iPhone.
"""
import asyncio, atexit, functools, json, os, re, shutil, subprocess, sys, tempfile, threading, traceback
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
_arg = sys.argv[1] if len(sys.argv) > 1 and os.path.exists(sys.argv[1]) else None
APPDIR = os.path.abspath(os.environ.get('APPDIR') or _arg or os.path.join(RAIZ, 'app'))
if APPDIR.endswith('.html'):
    APPDIR = os.path.dirname(APPDIR)
_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
V115_REV = 'a6787f8f'
KEY = 'homecoming.v7.proto'


# ---------------------------------------------------------------- servir carpetas
class _H(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


_SRV = {}


def base_de(carpeta):
    carpeta = os.path.abspath(carpeta)
    if carpeta not in _SRV:
        srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(_H, directory=carpeta))
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        _SRV[carpeta] = f'http://127.0.0.1:{srv.server_address[1]}'
    return _SRV[carpeta]


_V115 = {}


def v115():
    """La carpeta de la v7.115 congelada (o None si git no la puede sacar)."""
    if 'p' in _V115:
        return _V115['p']
    p = os.environ.get('V115')
    if p:
        _V115['p'] = os.path.abspath(p)
        return _V115['p']
    tmp = tempfile.mkdtemp(prefix='v7116-v115-')
    try:
        a = subprocess.run(['git', '-C', RAIZ, 'archive', V115_REV, 'app/index.html', 'app/sw.js', 'app/manifest.webmanifest', 'app/icons', 'app/stk'],
                           capture_output=True, check=True).stdout
        subprocess.run(['tar', '-x', '-C', tmp], input=a, check=True)
        _V115['p'] = os.path.join(tmp, 'app')
        atexit.register(shutil.rmtree, tmp, True)
    except Exception:
        shutil.rmtree(tmp, True)
        _V115['p'] = None
    return _V115['p']


# ---------------------------------------------------------------- estado escrito a mano (la forma de lista6l/_comun.py)
def deuda(id, name, type, balance, min, due, apr=None, **k):
    d = {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': (0 if type == 'cuotas' else 30) if apr is None else apr,
         'min': min, 'due': due, 'ins': 0}
    d.update(k)
    return d


def estado(debts, payments=(), **k):
    e = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173,
         'essentials': 400000, 'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True, 'debts': list(debts),
         'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': list(payments), 'toured': True, 'diaOk': True,
         'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}}
    e.update(k)
    return e


def pago(id, debt, date, total, interest=0, **k):
    p = {'id': id, 'debt': debt, 'date': date, 'total': total, 'interest': interest, 'ins': 0}
    p.update(k)
    return p


# ---------------------------------------------------------------- textos del spec (6bu.11 y los que ya existen y el spec cita)
TX = {
    'es': {
        'num_bad': 'No entendí ese monto. Escribilo solo con números, por ejemplo 150.000.',
        'num_big': 'Ese monto es demasiado grande. Revisalo.',
        'rate_big': 'Revisá la tasa: ¿es {rate}% al año?',
        'sal_range': 'Revisá el salario: tiene que ser lo que te entra al mes, por ejemplo 450.000.',
        'wz_budget_all': 'Con ese monto pagás todas tus deudas de una vez.',
        'ins_bad': 'La póliza tiene que ser menos que la cuota.',
        'day_range': 'El día de pago va del 1 al 31.',
        'rate_bad': 'No entendí esa tasa. Escribila solo con números, por ejemplo 36.',
        'hrs_range': 'Las horas a la semana van de 1 a 112.',
        'wi_amt_hint': 'Escribí un monto, solo números.',
        'wi_raise_hint': 'Escribí un porcentaje entre 1 y 100.',
        'wi_surprise_never': 'Con un gasto así, el plan no termina con tu pago de ahora.',
        'date_before_start': 'Esa fecha es de antes de tu plan. Elegí una desde el {date}.',
        # ya existen (el spec los cita con su texto)
        'ob_err': 'Poné un monto mayor que cero.',
        'wz_err_due': 'El día que toca pagar va del 1 al 31.',
        'sh_debt_budget_up': 'Tu pago al mes pasa a {amount}.',
    },
    'en': {
        'num_bad': "I couldn't read that amount. Use numbers only, for example 150,000.",
        'num_big': 'That amount is too large. Please check it.',
        'rate_big': 'Check the rate: is it {rate}% a year?',
        'sal_range': 'Check your salary: it should be what you get each month, for example 450,000.',
        'wz_budget_all': 'With that amount you pay off all your debts at once.',
        'ins_bad': 'Insurance must be less than the installment.',
        'day_range': 'Your payday goes from 1 to 31.',
        'rate_bad': "I couldn't read that rate. Use numbers only, for example 36.",
        'hrs_range': 'Hours per week go from 1 to 112.',
        'wi_amt_hint': 'Enter an amount, numbers only.',
        'wi_raise_hint': 'Enter a percentage from 1 to 100.',
        'wi_surprise_never': "With an expense like that, the plan won't finish at your current payment.",
        'date_before_start': 'That date is before your plan started. Pick one from {date} on.',
    },
}
NUEVAS = ['num_bad', 'num_big', 'rate_big', 'sal_range', 'wz_budget_all', 'ins_bad', 'day_range', 'rate_bad', 'hrs_range', 'wi_amt_hint',
          'wi_raise_hint', 'wi_surprise_never', 'date_before_start']


def tx(k, lang='es', **v):
    s = TX[lang][k]
    for a, b in v.items():
        s = s.replace('{' + a + '}', str(b))
    return s


def norm(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ').replace('’', "'")).strip()


def plata(n, cur='₡'):
    n = round(n, 2)
    s = f'{abs(n):,.2f}'
    if s.endswith('.00'):
        s = s[:-3]
    return ('−' if n < 0 else '') + cur + s


# ---------------------------------------------------------------- lo que se mira en cada página
# Todos los avisos del toast quedan anotados (el toast se va solo): window.__toasts = [[ms, texto], …]
TOASTS_JS = r"""(()=>{window.__toasts=[];const go=()=>{const e=document.getElementById('toast');if(!e){setTimeout(go,50);return;}
  let last='';const mira=()=>{const s=(e.textContent||'').replace(/\s+/g,' ').trim();if(s&&e.classList.contains('on')&&s!==last){window.__toasts.push([Date.now(),s]);}last=e.classList.contains('on')?s:'';};
  new MutationObserver(mira).observe(e,{childList:true,subtree:true,characterData:true,attributes:true});mira();};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();})()"""


async def toasts(pg, desde=0):
    return [s for t, s in (await pg.evaluate("()=>window.__toasts||[]")) if t >= desde]


async def toast_ahora(pg):
    """El texto del toast si se ve ahora (clase on), o ''."""
    return norm(await pg.evaluate("()=>{const e=document.getElementById('toast');return e&&e.classList.contains('on')?e.textContent:''}"))


async def ahora(pg):
    return await pg.evaluate("()=>Date.now()")


async def linea(pg, id_):
    """El texto visible de una línea de error (onbErr, wErr, dErr, fErr), '' si no se ve."""
    return norm(await pg.evaluate("""(i)=>{const e=document.getElementById(i);if(!e)return '';const r=e.getBoundingClientRect(),cs=getComputedStyle(e);
      if(cs.display==='none'||cs.visibility==='hidden'||e.hidden||r.height===0)return '';return e.innerText||e.textContent||''}""", id_))


async def valor(pg, sel):
    return await pg.evaluate("(q)=>{const e=document.querySelector(q);return e?e.value:null}", sel)


async def S_(pg):
    return await pg.evaluate("()=>JSON.parse(JSON.stringify(S))")


async def esperar(pg, ms=400):
    await pg.wait_for_timeout(ms)


def vigilar(pg, errs):
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)


async def abrir(b, est=None, reloj='2026-11-13T10:00:00-06:00', lang='es', W=390, H=844, tema='light', carpeta=None, init=(), portapapeles=True,
                fijo=False, reducir=True):
    """Página nueva con la app (la de APPDIR o `carpeta`): estado `est` en localStorage (con lang y tema), reloj fijo, toasts anotados.
    fijo=True: Date.now() no avanza (set_fixed_time); si no, el reloj empieza en `reloj` y corre."""
    base = base_de(carpeta or APPDIR)
    ctx = await b.new_context(viewport={'width': W, 'height': H}, locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica',
                              service_workers='block', color_scheme=tema, reduced_motion='reduce' if reducir else 'no-preference')
    ctx.set_default_timeout(15000); ctx.set_default_navigation_timeout(60000)
    if portapapeles:
        await ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin=base)
    await ctx.add_init_script(TOASTS_JS)
    for x in init:
        await ctx.add_init_script(x)
    pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
    if fijo:
        await pg.clock.set_fixed_time(reloj)
    else:
        await pg.clock.install(time=reloj)
    if est is not None:
        e = dict(est); e['lang'] = lang; e['theme'] = tema
        await pg.goto(base + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(e, ensure_ascii=False)])
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)
    await pg.evaluate("()=>{try{const s=document.getElementById('tourSkip');if(s&&s.offsetParent)s.click();}catch(e){}}")
    return ctx, pg, errs


async def poner_estado(pg, est, lang='es', tema='light'):
    """Cambia el estado de una página ya abierta (mismo origen) y recarga."""
    e = dict(est); e['lang'] = lang; e['theme'] = tema
    await pg.evaluate("([k,v])=>{localStorage.setItem(k,v)}", [KEY, json.dumps(e, ensure_ascii=False)])
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)


async def recargar(pg):
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)


async def ir(pg, tb):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
    await pg.click(f'.tabs [data-tab={tb}]'); await esperar(pg, 450)


# ---------------------------------------------------------------- escribir y pegar
async def pegar(pg, sel, texto, antes=None, todo=False):
    """Pega `texto` con Ctrl+V de verdad (insertFromPaste) en el campo `sel`. Si `antes` no es None, el campo queda con ese valor (sin foco,
    como lo llena la app) antes de pegar. Cursor al final (o todo seleccionado con todo=True). Devuelve el valor que queda."""
    if antes is not None:
        await pg.evaluate("([q,v])=>{const e=document.querySelector(q);e.blur();e.value=v}", [sel, antes])
    await pg.evaluate("([q,all])=>{const e=document.querySelector(q);e.focus();if(all)e.select();else{const n=e.value.length;try{e.setSelectionRange(n,n)}catch(x){}}}", [sel, todo])
    await pg.evaluate("(v)=>navigator.clipboard.writeText(v)", texto)
    await pg.keyboard.press('Meta+V' if sys.platform == 'darwin' else 'Control+V'); await esperar(pg, 200)
    return await valor(pg, sel)


async def componer(pg, sel, texto, antes=None):
    """Una composición (como el dictado o la sugerencia del teclado): CDP Input.imeSetComposition y después Input.insertText, que la termina
    (compositionstart, insertCompositionText, compositionend). Devuelve el valor que queda."""
    if antes is not None:
        await pg.evaluate("([q,v])=>{const e=document.querySelector(q);e.blur();e.value=v}", [sel, antes])
    await pg.evaluate("(q)=>{const e=document.querySelector(q);e.focus();const n=e.value.length;try{e.setSelectionRange(n,n)}catch(x){}}", sel)
    cdp = await pg.context.new_cdp_session(pg)
    await cdp.send('Input.imeSetComposition', {'text': texto, 'selectionStart': len(texto), 'selectionEnd': len(texto)})
    await esperar(pg, 60)
    await cdp.send('Input.insertText', {'text': texto})
    await esperar(pg, 200)
    await cdp.detach()
    return await valor(pg, sel)


async def escribir(pg, sel, texto):
    """Lo escribe como una persona: borra lo que hay (seleccionar todo + Backspace) y teclea letra por letra; en una lista, la elige."""
    if await pg.evaluate("(q)=>document.querySelector(q).tagName==='SELECT'", sel):
        await pg.select_option(sel, texto)
    else:
        await pg.click(sel)
        await pg.evaluate("(q)=>{const e=document.querySelector(q);e.focus();e.select()}", sel)
        await pg.keyboard.press('Backspace')
        if texto:
            await pg.keyboard.type(texto, delay=10)
    await esperar(pg, 120)


async def llenar(pg, sel, texto):
    """fill() de Playwright (un solo input con todo el texto, como lo deja el teclado del iPhone)."""
    await pg.fill(sel, texto); await esperar(pg, 80)


# ---------------------------------------------------------------- «Cuánto va a cada deuda este mes» (116-Q57), leído en la pantalla
# Cada fila de #splitCard (Deudas) dice abajo del nombre «con esto queda en cero» (plan_split_zero), «pagado el …» (paid_on, paid_on_m) o lo que
# se paga. Se lee eso, no monthPayments(): el código decide el aviso con monthPayments (endsNow), y leerlo con el mismo predicado no puede fallar
# por su cuenta.
SPLIT_JS = """()=>{const c=document.getElementById('splitCard');if(!c)return null;const ds=S.debts;
  return [...c.querySelectorAll('.wz-row')].map(b=>{const s=b.querySelector('span'),h=b.querySelector('small'),id=b.getAttribute('data-id'),d=ds.find(x=>x.id===id);
    return {id,nombre:s&&s.firstChild?String(s.firstChild.textContent).trim():'',nota:h?(h.innerText||h.textContent||''):'',
            monto:(b.querySelector('strong')||{}).innerText||'',quitada:!d,saldo:d?d.balance:null}})}"""
SPLIT_CERO = {'es': 'con esto queda en cero', 'en': 'this pays it off'}
SPLIT_PAGADO = {'es': 'pagado el ', 'en': 'paid on '}
MP_JS = "()=>monthPayments().filter(x=>!x.d.gone).map(x=>({n:x.d.name,saldo:x.d.balance,amount:x.amount,clears:!!x.clears,paid:!!x.paid}))"


async def filas_cuanto_va(pg, lang='es'):
    """116-Q57: ¿cada fila no quitada de «Cuánto va a cada deuda este mes» queda en cero, está pagada o no tiene saldo? La página tiene que
    estar en Deudas con el plan dibujado. Devuelve (en_cero, filas, fuente).
    fuente 'pantalla': las filas de #splitCard (la nota de cada fila; el saldo, de S.debts por data-id).
    fuente 'monthPayments': la tarjeta no sale (con una sola deuda con saldo, o sin plan que termine). Ahí no hay filas en la pantalla que leer y
    se sigue con monthPayments() (clears, paid, saldo), que es el mismo dato con el que el código decide: en ese caso la comprobación de las
    filas no es independiente del código; «Terminás todo este mes.» sí se lee en la pantalla."""
    filas = await pg.evaluate(SPLIT_JS)
    if filas is not None:
        for f in filas:
            n = norm(f['nota'])
            f['en_cero'] = SPLIT_CERO[lang] in n or n.lower().startswith(SPLIT_PAGADO[lang]) or not ((f['saldo'] or 0) > .005)
        vivas = [f for f in filas if not f['quitada']]
        return bool(vivas) and all(f['en_cero'] for f in vivas), filas, 'pantalla'
    mp = await pg.evaluate(MP_JS)
    con_saldo = await pg.evaluate("()=>S.debts.filter(d=>d.balance>.005).length")
    fuente = 'monthPayments' if con_saldo <= 1 else 'monthPayments (sin la tarjeta con %d deudas con saldo)' % con_saldo
    return bool(mp) and all(r['clears'] or r['paid'] or not (r['saldo'] > .005) for r in mp), mp, fuente


# ---------------------------------------------------------------- el corredor
def ok(R, k, cond, info=None):
    R['ok_' + k] = bool(cond)
    if info is not None and not cond:
        R['info_' + k] = info
    return bool(cond)


def malos_de(R):
    m = [k for k, v in R.items() if k.startswith('ok_') and not v]
    if 'excepcion' in R:
        m.append('excepcion')
    if any(v for k, v in R.items() if k.startswith('errores')):
        m.append('errores de consola')
    return m


async def _correr(casos, quien):
    desconocidos = [x for x in SOLO if x not in dict(casos)]
    if desconocidos:   # un SOLO mal escrito no corre nada: es falla (salida 2), no «casos: {}» con código 0
        print(json.dumps({'prueba': quien, 'app': APPDIR, 'error': 'SOLO con casos que no existen: ' + ', '.join(desconocidos),
                          'casos_que_hay': [n for n, _ in casos]}, ensure_ascii=False, indent=1))
        raise SystemExit(2)
    fallan, res = [], {}
    sem = asyncio.Semaphore(1)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in casos:
            if SOLO and nombre not in SOLO:
                continue
            try:
                async with sem:
                    R = await fn(b)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v7116' in l][-4:]}
            m = malos_de(R)
            ctl = [k for k in m if k.startswith('ok_control')]
            nue = [k for k in m if not k.startswith('ok_control')]
            R['_resultado'] = 'PASA' if not m else 'FALLA: ' + ', '.join(m[:30]) + (f' (+{len(m) - 30})' if len(m) > 30 else '')
            R['_fallan_controles'] = len(ctl); R['_fallan_nuevos'] = len(nue)
            print(json.dumps({'caso': nombre, 'app': APPDIR, **R}, ensure_ascii=False, indent=1, default=str)); sys.stdout.flush()
            res[nombre] = R['_resultado']
            if m:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'prueba': quien, 'app': APPDIR, 'casos': res}, ensure_ascii=False, indent=1))
    assert not fallan, quien + ' falla en: ' + ', '.join(fallan)


def correr(casos, quien):
    asyncio.run(_correr(casos, quien))
