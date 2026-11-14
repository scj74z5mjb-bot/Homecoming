"""k098_marca.py · K098 (spec 6bx.3): en la bienvenida, la marca «homecoming» es solo logo, no un botón.

Regla 12: lo escribió un agente que no escribió el spec ni el código. Lo esperado sale de 6bx.3. De la app se usa solo lo que ya existía en la v7.115
para LLEGAR (la bienvenida con clics: #langPill, [data-action=onb-next], #onbName y [data-action=onb-skip], #onbIn, #onbDay, [data-action=onb-h-skip],
[data-action=onb-finish], #tourSkip, las pestañas .tabs [data-tab], [data-action=wiz-open]) y para LEER (el árbol de accesibilidad de Playwright con
get_by_role y aria_snapshot, document.activeElement, la captura del encabezado, onb(), onbStep, tab, wiz). La marca se busca por su texto «homecoming»,
no por su etiqueta: puede dejar de ser <button>.

Casos (cada uno imprime un JSON; ok_* tienen que ser verdaderos):
  bienvenida_{ancho}_{tema}_{idioma} · FALLA con la v7.115. A 320, 360 y 390 px, de día y de noche, en ES y EN, en la casa y en cada pregunta
      (nombre, deuda, pago, lo que te llega, horas):
        - ningún nodo con rol «button» y nombre «homecoming» (con la v7.115 sí hay);
        - el encabezado sigue nombrando «homecoming» para el lector (aria_snapshot);
        - ningún Tab desde el principio de la página llega a la marca (con la v7.115 el primero llega);
        - tocarla no hace nada (misma pantalla, mismo paso);
        - la captura de la franja de la marca (del borde izquierdo al primer otro control del encabezado) es igual a la de la v7.115 en el
          mismo paso (se toleran hasta 16 pixeles distintos: de noche, la v7.115 contra sí misma difiere a veces en 2 pixeles del
          logo), y la caja de la marca mide lo mismo.
  ctrl_fuera · CONTROL (pasa con la v7.115): al terminar la bienvenida (sin recargar), en Hoy la marca es un botón «homecoming»; desde Deudas, con
      Enter abre Hoy, y con un toque también; en Armá tu plan sigue siendo botón. En ES y a 390 px.
La v7.115 de referencia: app/ del commit a6787f8f (git archive), o V115=carpeta. App: APPDIR=carpeta o el primer argumento (sin nada, ../../app).
Reloj fijo (14 nov 2026, 10:00 en Costa Rica), reducir movimiento. SOLO=caso,… elige casos. Solo Chromium; no comprobado en iPhone (VoiceOver).
"""
import asyncio, atexit, functools, io, json, os, re, shutil, subprocess, sys, tempfile, threading, traceback
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
from PIL import Image, ImageChops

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
ANCHOS = [(320, 568), (360, 740), (390, 844)]
UMBRAL_PX = 16   # pixeles distintos que se toleran en la franja de la marca (ver iguales)
NOMBRE = re.compile(r'homecoming', re.I)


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
            tmp = tempfile.mkdtemp(prefix='k098-v115-')
            atexit.register(shutil.rmtree, tmp, True)
            a = subprocess.run(['git', '-C', RAIZ, 'archive', V115_REV, 'app/'], capture_output=True, check=True).stdout
            subprocess.run(['tar', '-x', '-C', tmp], input=a, check=True)
            _V['p'] = os.path.join(tmp, 'app')
    return _V['p']


async def abrir(b, carpeta, W, H, tema):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, service_workers='block', timezone_id='America/Costa_Rica', locale='es-CR',
                              color_scheme=tema, reduced_motion='reduce')
    pg = await ctx.new_page()
    pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append('pageerror: ' + str(e)[:200]))
    pg.on('console', lambda m: pg.errs.append('console: ' + m.text[:200]) if m.type == 'error' and not (m.location or {}).get('url', '').endswith('favicon.ico') else None)
    await pg.clock.install(time=RELOJ)
    await pg.goto(base_de(carpeta) + '/index.html')
    await pg.wait_for_function("()=>typeof onb==='function'&&document.getElementById('view').children.length>0")
    await pg.wait_for_timeout(500)
    return ctx, pg


# la marca: el elemento más hondo del encabezado cuyo texto es «homecoming»
MARCA_JS = """()=>{const h=document.querySelector('header')||document.body;const L=[...h.querySelectorAll('*')].filter(e=>(e.textContent||'').trim().toLowerCase()==='homecoming'
 &&![...e.children].some(c=>(c.textContent||'').trim().toLowerCase()==='homecoming'));const e=L[0];if(!e)return null;const r=e.getBoundingClientRect();
 const hr=(document.querySelector('header')||e).getBoundingClientRect();
 const otros=[...h.querySelectorAll('button,a,input,select,[role=button]')].filter(x=>!x.contains(e)&&!e.contains(x)&&x.getBoundingClientRect().width>0);
const corte=otros.length?Math.min(...otros.map(x=>x.getBoundingClientRect().left)):hr.left+hr.width;
return {tag:e.tagName,rect:[r.left,r.top,r.width,r.height].map(x=>Math.round(x*100)/100),header:[hr.left,hr.top,hr.width,hr.height].map(x=>Math.round(x*100)/100),
 corte:Math.round(corte*100)/100}}"""
ES_MARCA_JS = """()=>{const a=document.activeElement;if(!a||a===document.body||a===document.documentElement)return false;
 const t=(a.textContent||'').trim().toLowerCase(),l=(a.getAttribute('aria-label')||'').trim().toLowerCase();
 return t==='homecoming'||l==='homecoming'||(a.classList&&a.classList.contains('brand'))}"""
QUIEN_JS = """()=>{const a=document.activeElement;if(!a||a===document.body)return 'body';return a.tagName+'|'+(a.id||'')+'|'+(a.dataset&&a.dataset.action||'')+'|'+(a.textContent||'').trim().slice(0,20)}"""
PASO_JS = """()=>({onb:onb(),paso:typeof onbStep!=='undefined'?onbStep:null,nombre:!!document.getElementById('onbName'),
 vista:(document.getElementById('view').innerText||'').replace(/\\s+/g,' ').trim().slice(0,120)})"""


async def tabs_llegan(pg):
    """Desde el principio de la página (nada enfocado), Tab hasta dar la vuelta o 40 veces: ¿alguno llega a la marca?"""
    await pg.evaluate("()=>{if(document.activeElement)document.activeElement.blur();window.scrollTo(0,0)}")
    vistos, llega = [], False
    for _ in range(40):
        await pg.keyboard.press('Tab')
        q = await pg.evaluate(QUIEN_JS)
        if await pg.evaluate(ES_MARCA_JS):
            llega = True
        if vistos and q == vistos[0]:
            break
        vistos.append(q)
    await pg.evaluate("()=>{if(document.activeElement)document.activeElement.blur();window.scrollTo(0,0)}")
    return llega, vistos[:6]


async def captura(pg, clip):
    await pg.evaluate("()=>{if(document.activeElement)document.activeElement.blur();window.scrollTo(0,0)}")
    await pg.mouse.move(0, clip['height'] + 200)
    await pg.wait_for_timeout(150)
    return await pg.screenshot(clip=clip, animations='disabled', caret='hide')


def iguales(a, b):
    A, B = Image.open(io.BytesIO(a)).convert('RGB'), Image.open(io.BytesIO(b)).convert('RGB')   # RGB: con RGBA, getbbox() mira solo el alfa
    if A.size != B.size:
        return False, 'tamaños distintos %s %s' % (A.size, B.size)
    D = ImageChops.difference(A, B)
    d = D.getbbox()
    if d is None:
        return True, None
    # De noche, la v7.115 contra sí misma a veces difiere en 2 pixeles (de 255, 6 como mucho) del borde de arriba del cuadrito albaricoque
    # del logo (medido el 14 nov con chromium-1243). Se tolera hasta UMBRAL_PX pixeles distintos; bajar la opacidad de la marca a .92 cambia
    # unos 1,500 y apretar la letra unos 900 (mutantes k098_m_color y k098_m_pixel).
    n = sum(1 for px in D.getdata() if max(px) > 0)
    return n <= UMBRAL_PX, {'caja': d, 'pixeles': n, 'max': max(max(px) for px in D.getdata())}


async def avanzar(pg, paso, lang):
    """Del paso de la bienvenida al siguiente, con clics (lo que hace la persona)."""
    if paso == 'casa':
        await pg.click('[data-action=onb-next]')
    elif paso == 'nombre':
        await pg.click('[data-action=onb-skip]')
    elif paso in ('deuda', 'pago', 'sal'):
        await pg.fill('#onbIn', {'deuda': '100000', 'pago': '50000', 'sal': '900000'}[paso])
        if await pg.locator('#onbDay').count():
            await pg.fill('#onbDay', '15')
        await pg.click('[data-action=onb-next]')
    elif paso in ('horas', 'horas2'):
        await pg.click('[data-action=onb-h-skip]')
    await pg.wait_for_timeout(450)


async def recorrer(b, carpeta, W, H, tema, lang):
    """La bienvenida entera en una página; en cada paso, lo que se mide. Devuelve {paso: medida}."""
    ctx, pg = await abrir(b, carpeta, W, H, tema)
    out = {}
    if lang == 'en':
        await pg.click('#langPill')
        await pg.wait_for_timeout(450)
    pasos = ['casa', 'nombre', 'deuda', 'pago', 'sal', 'horas', 'horas2']
    for paso in pasos:
        e = await pg.evaluate(PASO_JS)
        if paso == 'nombre' and not e['nombre']:
            continue
        if paso == 'horas2' and e['paso'] != 5:
            continue
        if not e['onb']:
            out[paso] = {'falta': True, 'estado': e}
            break
        m = await pg.evaluate(MARCA_JS)
        clip = None
        if m:
            hr = m['header']
            # Solo la franja de la marca: del borde izquierdo hasta el primer otro control del encabezado (tema, idioma). Los botones de la
            # derecha no son el tema de K098 y su fondo cambia por el puntero y las transiciones (con la v7.115 contra sí misma también).
            clip = {'x': 0, 'y': 0, 'width': max(1, int(m['corte']) - 1), 'height': max(1, round(hr[1] + hr[3]))}
        R = {'estado': e, 'marca': m, 'lang': await pg.evaluate("()=>S.lang")}
        R['botones'] = await pg.get_by_role('button', name=NOMBRE).count()
        try:
            R['aria_header'] = await pg.locator('header').first.aria_snapshot()
        except Exception as ex:
            R['aria_header'] = 'error: ' + str(ex)[:100]
        R['png'] = await captura(pg, clip) if clip else None
        R['tab_llega'], R['tabs'] = await tabs_llegan(pg)
        antes = await pg.evaluate(PASO_JS)
        if m:
            await pg.locator('header').get_by_text('homecoming', exact=True).first.click(force=True)
            await pg.wait_for_timeout(350)
        R['tocar_no_hace_nada'] = (await pg.evaluate(PASO_JS)) == antes and not await pg.evaluate("()=>!!document.querySelector('#sheet.open')")
        out[paso] = R
        await avanzar(pg, paso, lang)
    errs = list(pg.errs)
    await ctx.close()
    return out, errs


def caso_bienvenida(W, H, tema, lang):
    async def f(b):
        R = {}
        app, e1 = await recorrer(b, APPDIR, W, H, tema, lang)
        ref, e2 = await recorrer(b, v115(), W, H, tema, lang)
        R['info_pasos_app'] = list(app)
        R['info_pasos_v7115'] = list(ref)
        R['ok_pre_mismos_pasos_que_la_v7115'] = list(app) == list(ref) and len(app) >= 6
        for paso, a in app.items():
            if a.get('falta'):
                R[f'ok_{paso}_sigue_en_la_bienvenida'] = False
                continue
            r = ref.get(paso) or {}
            R[f'ok_pre_{paso}_la_v7115_tiene_el_boton'] = r.get('botones', 0) >= 1   # el montaje: la v7.115 sí lo tiene
            R[f'ok_{paso}_sin_boton_homecoming'] = a['botones'] == 0
            R[f'ok_{paso}_el_lector_nombra_homecoming'] = 'homecoming' in (a.get('aria_header') or '').lower()
            R[f'ok_{paso}_tab_no_llega_a_la_marca'] = a['tab_llega'] is False
            R[f'ok_{paso}_tocarla_no_hace_nada'] = a['tocar_no_hace_nada']
            R[f'ok_{paso}_misma_caja_que_la_v7115'] = bool(a['marca']) and a['marca'] == r.get('marca')
            if a.get('png') and r.get('png'):
                eq, dif = iguales(a['png'], r['png'])
            else:
                eq, dif = False, 'sin captura'
            R[f'ok_{paso}_encabezado_igual_a_la_v7115'] = eq
            if dif is not None:
                R[f'info_{paso}_diferencia'] = str(dif)
            if not (a['botones'] == 0 and a['tab_llega'] is False):
                R[f'info_{paso}'] = {'botones': a['botones'], 'tabs': a['tabs'], 'aria': (a.get('aria_header') or '')[:200], 'marca': a['marca']}
        R['errores'] = e1 + e2
        return R
    return f


async def ctrl_fuera(b):
    R = {}
    ctx, pg = await abrir(b, APPDIR, 390, 844, 'light')
    for paso in ('casa', 'nombre', 'deuda', 'pago', 'sal', 'horas'):
        if paso == 'nombre' and not await pg.locator('#onbName').count():
            continue
        await avanzar(pg, paso, 'es')
    if await pg.evaluate("()=>typeof onbStep!=='undefined'&&onbStep===5"):
        await avanzar(pg, 'horas2', 'es')
    await pg.click('[data-action=onb-finish]')
    await pg.wait_for_timeout(700)
    sk = pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible():
        await sk.first.click()
        await pg.wait_for_timeout(400)
    await pg.evaluate("()=>{try{S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.toured=true;save(true);}catch(e){}}")
    R['ok_pre_termino_la_bienvenida'] = await pg.evaluate("()=>!onb()&&tab==='today'")
    btn = pg.get_by_role('button', name=NOMBRE)
    R['ok_en_hoy_es_boton'] = await btn.count() == 1
    await pg.click('.tabs [data-tab=debts]')
    await pg.wait_for_timeout(500)
    R['ok_pre_en_deudas'] = await pg.evaluate("()=>tab==='debts'")
    if await btn.count():
        await btn.first.focus()
        await pg.keyboard.press('Enter')
        await pg.wait_for_timeout(500)
    R['ok_enter_abre_hoy'] = await pg.evaluate("()=>tab==='today'&&!document.querySelector('#sheet.open')")
    await pg.click('.tabs [data-tab=debts]')
    await pg.wait_for_timeout(500)
    await pg.locator('header').get_by_text('homecoming', exact=True).first.click()
    await pg.wait_for_timeout(500)
    R['ok_toque_abre_hoy'] = await pg.evaluate("()=>tab==='today'")
    await pg.click('.tabs [data-tab=debts]')
    await pg.wait_for_timeout(500)
    w = pg.locator('#view [data-action=wiz-open]')
    R['info_wiz_open'] = await w.count()
    if await w.count():
        await w.first.click()
        await pg.wait_for_timeout(600)
    R['ok_pre_en_arma_tu_plan'] = await pg.evaluate("()=>!!wiz")
    R['ok_en_arma_tu_plan_es_boton'] = await pg.get_by_role('button', name=NOMBRE).count() == 1
    R['errores'] = list(pg.errs)
    await ctx.close()
    return R


CASOS = [(f'bienvenida_{W}_{tema}_{lang}', caso_bienvenida(W, H, tema, lang)) for W, H in ANCHOS for tema in ('light', 'dark') for lang in ('es', 'en')]
CASOS.append(('ctrl_fuera', ctrl_fuera))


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
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'k098_' in l][-3:]}
            m = [k for k, v in R.items() if k.startswith('ok_') and not v] + (['excepcion'] if 'excepcion' in R else []) + \
                (['errores de consola'] if R.get('errores') else [])
            R['_resultado'] = 'PASA' if not m else 'FALLA: ' + ', '.join(m[:12]) + (f' (y {len(m) - 12} más)' if len(m) > 12 else '')
            print(json.dumps({'caso': nombre, 'app': APPDIR, **R}, ensure_ascii=False, indent=1))
            sys.stdout.flush()
            if m:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'k098_marca', 'fallan': fallan}, ensure_ascii=False))
    assert not fallan, 'k098_marca falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(main())
