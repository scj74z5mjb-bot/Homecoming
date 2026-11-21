"""k099_ajustes.py · K099 (spec 6bx.4): Ajustes nunca abre como hoja. En la bienvenida y en Armá tu plan, shSettings() sin campo no abre nada.

Regla 12: lo escribió un agente que no escribió el spec ni el código. Lo esperado sale de 6bx.4. De la app se usa solo lo que ya existía en la v7.115
para LLEGAR (la bienvenida con clics; Deudas › [data-action=wiz-open]; .wiz [data-action=wiz-next] y [data-action=wiz-choose]; el engranaje
header [data-action=settings]; shSettings(), que es lo que el spec manda llamar) y para LEER (#sheet.open, SHCUR, setScr, onb(), onbStep, wiz.step,
I18N.sh_settings_h, el h3 de la hoja).

Casos (cada uno imprime un JSON; ok_* tienen que ser verdaderos):
  bienvenida_{es,en} · FALLA con la v7.115: en la casa y en cada pregunta, shSettings() no deja hoja abierta (#sheet.open, SHCUR) ni setScr, el título
                       de Ajustes («Ajustes» / «Settings») no queda dentro de #sheet, y la pantalla sigue en el mismo paso.
  arma_tu_plan_{es,en} · FALLA con la v7.115: lo mismo en cada paso de Armá tu plan (0 a 5).
  ctrl_engranaje     · CONTROL: desde Hoy, el engranaje abre Ajustes en pantalla completa (setScr, sin hoja). Pasa con la v7.115.
  ctrl_campo         · CONTROL: en Armá tu plan (y en la bienvenida), shSettings('sSal') abre la hoja chica «Lo que te llega al mes», igual que la
                       v7.115 (mismo título y las mismas filas que la v7.115 congelada). Pasa con la v7.115.
La v7.115 de referencia: app/ del commit a6787f8f (git archive), o V115=carpeta. App: APPDIR=carpeta o el primer argumento (sin nada, ../../app).
Reloj fijo (14 nov 2026, 10:00 en Costa Rica), 390 px, reducir movimiento. SOLO=caso,… Solo Chromium.
"""
import asyncio, atexit, functools, json, os, shutil, subprocess, sys, tempfile, threading, traceback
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
RELOJ = '2026-11-14T10:00:00-06:00'
V115_REV = 'a6787f8f'
KEY = 'homecoming.v7.proto'
TITULO = {'es': 'Ajustes', 'en': 'Settings'}       # sh_settings_h, spec 6bx.4
SAL = {'es': 'Lo que te llega al mes'}            # la hoja chica del ingreso, spec 6bx.4 controles


class _H(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


_SRV = {}


def base_de(carpeta):
    if carpeta not in _SRV:
        srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(_H, directory=carpeta))
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        _SRV[carpeta] = f'http://127.0.0.1:{srv.server_address[1]}'
    return _SRV[carpeta]


_V = {}


def v115():
    if 'p' not in _V:
        p = os.environ.get('V115')
        if p:
            _V['p'] = os.path.abspath(p)
        else:
            tmp = tempfile.mkdtemp(prefix='k099-v115-')
            atexit.register(shutil.rmtree, tmp, True)
            a = subprocess.run(['git', '-C', RAIZ, 'archive', V115_REV, 'app/'], capture_output=True, check=True).stdout
            subprocess.run(['tar', '-x', '-C', tmp], input=a, check=True)
            _V['p'] = os.path.join(tmp, 'app')
    return _V['p']


def deuda(id, name, type, balance, min, due, apr=30):
    return {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': apr, 'min': min, 'due': due, 'ins': 0}


def estado(lang):
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173,
            'essentials': 400000, 'payday': 30, 'budget': 120000, 'method': 'snowball', 'planDone': True,
            'debts': [deuda('a', 'Tarjeta Roja', 'card', 300000, 15000, 10, 36), deuda('b', 'Préstamo Azul', 'loan', 900000, 40000, 20, 20)],
            'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': [], 'toured': True,
            'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}}


async def abrir(b, carpeta, est=None, lang='es'):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica',
                              locale='en-US' if lang == 'en' else 'es-CR', reduced_motion='reduce', color_scheme='light')
    pg = await ctx.new_page()
    pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append('pageerror: ' + str(e)[:200]))
    pg.on('console', lambda m: pg.errs.append('console: ' + m.text[:200]) if m.type == 'error' and not (m.location or {}).get('url', '').endswith('favicon.ico') else None)
    await pg.clock.install(time=RELOJ)
    base = base_de(carpeta)
    if est is not None:
        await pg.goto(base + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>typeof shSettings==='function'&&document.getElementById('view').children.length>0")
    await pg.wait_for_timeout(500)
    return ctx, pg


DONDE_JS = """()=>({onb:onb(),paso:typeof onbStep!=='undefined'?onbStep:null,wiz:wiz?wiz.step:null,tab:tab,
  vista:(document.getElementById('view').innerText||'').replace(/\\s+/g,' ').trim().slice(0,160)})"""
HOJA_JS = """(tit)=>{const s=document.getElementById('sheet');let setS=null;try{setS=setScr}catch(e){}
  return {abierta:!!s&&s.classList.contains('open'),shcur:typeof SHCUR!=='undefined'&&SHCUR?(SHCUR.k||'(sin k)'):null,setScr:!!setS,
   titulo_en_sheet:!!s&&[...s.querySelectorAll('h1,h2,h3,#sheetT')].some(h=>(h.textContent||'').trim()===tit),
   h3:s?[...s.querySelectorAll('h3')].map(h=>(h.textContent||'').trim()).slice(0,3):[]}}"""


async def medir(pg, lang):
    antes = await pg.evaluate(DONDE_JS)
    await pg.evaluate("()=>shSettings()")
    await pg.wait_for_timeout(450)
    h = await pg.evaluate(HOJA_JS, TITULO[lang])
    despues = await pg.evaluate(DONDE_JS)
    # para seguir: si la v7.115 abrió la hoja, se cierra (no es lo que se prueba)
    await pg.evaluate("()=>{try{if(document.querySelector('#sheet.open'))closeSheet(true)}catch(e){}}")
    await pg.wait_for_timeout(250)
    return antes, h, despues


def anotar(R, tag, antes, h, despues):
    R[f'ok_{tag}_sin_hoja_abierta'] = not h['abierta'] and h['shcur'] is None
    R[f'ok_{tag}_sin_setScr'] = not h['setScr']
    R[f'ok_{tag}_sin_titulo_de_ajustes_en_sheet'] = not h['titulo_en_sheet']
    R[f'ok_{tag}_mismo_paso'] = antes == despues
    if not (R[f'ok_{tag}_sin_hoja_abierta'] and R[f'ok_{tag}_mismo_paso']):
        R[f'info_{tag}'] = {'hoja': h, 'antes': antes, 'despues': despues}


async def avanzar_onb(pg, paso):
    if paso == 'casa':
        await pg.click('[data-action=onb-next]')
    elif paso == 'nombre':
        await pg.click('[data-action=onb-skip]')
    elif paso in ('deuda', 'pago', 'sal'):
        await pg.fill('#onbIn', {'deuda': '100000', 'pago': '50000', 'sal': '900000'}[paso])
        if await pg.locator('#onbDay').count():
            if await pg.evaluate("()=>document.querySelector('#onbDay').tagName==='SELECT'"):
                await pg.select_option('#onbDay', '15')
            else:
                await pg.fill('#onbDay', '15')
        await pg.click('[data-action=onb-next]')
    elif paso in ('horas', 'horas2'):
        await pg.click('[data-action=onb-h-skip]')
    await pg.wait_for_timeout(450)


def caso_bienvenida(lang):
    async def f(b):
        R = {}
        ctx, pg = await abrir(b, APPDIR, lang=lang)
        if lang == 'en':
            await pg.click('#langPill')
            await pg.wait_for_timeout(450)
        R['ok_pre_en_la_bienvenida'] = await pg.evaluate("()=>onb()")
        R['ok_pre_idioma'] = await pg.evaluate("()=>S.lang") == lang
        vistos = []
        for paso in ('casa', 'nombre', 'deuda', 'pago', 'sal', 'horas', 'horas2'):
            if paso == 'nombre' and not await pg.locator('#onbName').count():
                continue
            if paso == 'horas2' and not await pg.evaluate("()=>onbStep===5"):
                continue
            if not await pg.evaluate("()=>onb()"):
                break
            vistos.append(paso)
            anotar(R, paso, *await medir(pg, lang))
            await avanzar_onb(pg, paso)
        R['info_pasos'] = vistos
        R['ok_pre_seis_pasos_o_mas'] = len(vistos) >= 6
        R['errores'] = list(pg.errs)
        await ctx.close()
        return R
    return f


async def a_arma(pg):
    await pg.click('.tabs [data-tab=debts]')
    await pg.wait_for_timeout(500)
    await pg.click('#view [data-action=wiz-open]')
    await pg.wait_for_timeout(600)


def caso_wiz(lang):
    async def f(b):
        R = {}
        ctx, pg = await abrir(b, APPDIR, estado(lang), lang)
        await a_arma(pg)
        R['ok_pre_en_arma_tu_plan'] = await pg.evaluate("()=>!!wiz&&wiz.step===0")
        vistos = []
        for _ in range(8):
            s = await pg.evaluate("()=>wiz?wiz.step:null")
            if s is None or s in vistos:
                break
            vistos.append(s)
            anotar(R, f'paso{s}', *await medir(pg, lang))
            nx = pg.locator('.wiz [data-action=wiz-next]')
            ch = pg.locator('.wiz [data-action=wiz-choose]')
            if s == 4 and await ch.count():
                await ch.first.click()
            elif await nx.count():
                await nx.first.click()
            else:
                break
            await pg.wait_for_timeout(450)
        R['info_pasos'] = vistos
        R['ok_pre_pasos_0_a_5'] = vistos == [0, 1, 2, 3, 4, 5]
        R['errores'] = list(pg.errs)
        await ctx.close()
        return R
    return f


async def ctrl_engranaje(b):
    R = {}
    ctx, pg = await abrir(b, APPDIR, estado('es'))
    R['ok_pre_en_hoy'] = await pg.evaluate("()=>tab==='today'&&!onb()&&!wiz")
    await pg.click('header [data-action=settings]')
    await pg.wait_for_timeout(500)
    h = await pg.evaluate(HOJA_JS, TITULO['es'])
    R['info'] = h
    R['ok_ajustes_en_pantalla_completa'] = h['setScr'] and not h['abierta']
    R['ok_la_pantalla_dice_ajustes'] = TITULO['es'] in await pg.evaluate("()=>document.getElementById('view').innerText")
    R['errores'] = list(pg.errs)
    await ctx.close()
    return R


async def _campo(b, carpeta, donde):
    if donde == 'arma':
        ctx, pg = await abrir(b, carpeta, estado('es'))
        await a_arma(pg)
        pre = await pg.evaluate("()=>!!wiz")
    else:
        ctx, pg = await abrir(b, carpeta)
        pre = await pg.evaluate("()=>onb()")
    antes = await pg.evaluate(DONDE_JS)
    await pg.evaluate("()=>shSettings('sSal')")
    await pg.wait_for_timeout(500)
    h = await pg.evaluate(HOJA_JS, SAL['es'])
    filas = await pg.evaluate("()=>{const s=document.querySelector('#sheet.open');return s?(s.innerText||'').replace(/\\s+/g,' ').trim().slice(0,300):null}")
    errs = list(pg.errs)
    await ctx.close()
    return pre, antes, h, filas, errs


async def ctrl_campo(b):
    R = {}
    for donde in ('arma', 'bienvenida'):
        pre, antes, h, filas, e1 = await _campo(b, APPDIR, donde)
        _, _, hv, filas_v, e2 = await _campo(b, v115(), donde)
        R[f'ok_pre_{donde}'] = pre
        R[f'info_{donde}'] = {'app': h, 'v7115': hv, 'texto': filas}
        R[f'ok_{donde}_abre_la_hoja_lo_que_te_llega'] = h['abierta'] and h['titulo_en_sheet']
        R[f'ok_{donde}_igual_que_la_v7115'] = h == hv and filas == filas_v
        R[f'errores_{donde}'] = e1 + e2
    return R


CASOS = [('bienvenida_es', caso_bienvenida('es')), ('bienvenida_en', caso_bienvenida('en')), ('arma_tu_plan_es', caso_wiz('es')),
         ('arma_tu_plan_en', caso_wiz('en')), ('ctrl_engranaje', ctrl_engranaje), ('ctrl_campo', ctrl_campo)]


async def main():
    fallan = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            try:
                R = await fn(b)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:300],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'k099_' in l][-3:]}
            m = [k for k, v in R.items() if k.startswith('ok_') and not v] + (['excepcion'] if 'excepcion' in R else []) + \
                (['errores de consola'] if any(R.get(k) for k in R if k.startswith('errores')) else [])
            R['_resultado'] = 'PASA' if not m else 'FALLA: ' + ', '.join(m[:12]) + (f' (y {len(m) - 12} más)' if len(m) > 12 else '')
            print(json.dumps({'caso': nombre, 'app': APPDIR, **R}, ensure_ascii=False, indent=1))
            sys.stdout.flush()
            if m:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'k099_ajustes', 'fallan': fallan}, ensure_ascii=False))
    assert not fallan, 'k099_ajustes falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(main())
