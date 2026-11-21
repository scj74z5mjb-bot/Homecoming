"""moneda_frase.py · spec 6cd (v7.116, 18 nov): la frase de la moneda (currency_hint) dice qué hacer.

Regla 12: lo escribió un agente que no escribió el spec ni el código. Lo esperado sale de 6cd.2, copiado letra por letra:
  ES «Elegí la moneda en que están tus deudas. Cambiarla no convierte lo que ya escribiste.»
  EN «Pick the currency your debts are in. Switching won't convert what you've already entered.»
y de 6cd.2 «Solo cambia la frase. La hoja, los botones, … no cambian» (las cinco monedas de 6m.13 b y «Atrás»).

Cómo se llega a la hoja (como una persona): con datos guardados (sin bienvenida), el engranaje de arriba
(header [data-action=settings]) abre Ajustes, y se toca la fila «Moneda» / «Currency» (la fila de Ajustes cuyo texto
empieza con el nombre de la moneda; en la app es [data-action=cur-sheet], que llama a shCurrency()). No se llama a
shCurrency() a mano: si la fila no está o no abre la hoja, el caso falla.

Casos (cada uno imprime un JSON; ok_* tienen que ser verdaderos):
  hoja_es, hoja_en · FALLA con ad93abd5: la frase debajo de los botones (<p> de la hoja que viene después del grupo
                     de monedas) es exactamente la de 6cd.2. También mide que sigan las cinco monedas (₡ $ € £ MX$) y
                     «Atrás»/«Back», y que la frase quede debajo de los botones (eso pasa con ad93abd5).
  diccionario      · FALLA con ad93abd5: I18N.es.currency_hint e I18N.en.currency_hint iguales a 6cd.2.
  ctrl_abre        · CONTROL: tocando la fila «Moneda», la hoja abre con el título «Moneda». Pasa con ad93abd5.
Sin errores de consola en ningún caso.

App: APPDIR=carpeta o el primer argumento (sin nada, ../../app). Reloj fijo (18 nov 2026, 10:00 en Costa Rica), 390 px,
reducir movimiento. SOLO=caso,… (un nombre que no existe falla). Solo Chromium. No comprobado en iPhone.
"""
import asyncio, functools, json, os, sys, threading, traceback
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
RELOJ = '2026-11-18T10:00:00-06:00'
KEY = 'homecoming.v7.proto'

# spec 6cd.2, letra por letra (no sale del código)
FRASE = {'es': 'Elegí la moneda en que están tus deudas. Cambiarla no convierte lo que ya escribiste.',
         'en': "Pick the currency your debts are in. Switching won't convert what you've already entered."}
TITULO = {'es': 'Moneda', 'en': 'Currency'}          # el nombre de la fila y de la hoja (6m.13 b)
ATRAS = {'es': 'Atrás', 'en': 'Back'}
MONEDAS = ['₡', '$', '€', '£', 'MX$']                # 6m.13 b: las cinco monedas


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


def deuda(id, name, type, balance, min, due, apr=30):
    return {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': apr, 'min': min, 'due': due, 'ins': 0}


def estado(lang):
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173,
            'essentials': 400000, 'payday': 30, 'budget': 120000, 'method': 'snowball', 'planDone': True,
            'debts': [deuda('a', 'Tarjeta Roja', 'card', 300000, 15000, 10, 36), deuda('b', 'Préstamo Azul', 'loan', 900000, 40000, 20, 20)],
            'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': [], 'toured': True,
            'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}}


async def abrir(b, lang):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica',
                              locale='en-US' if lang == 'en' else 'es-CR', reduced_motion='reduce', color_scheme='light')
    pg = await ctx.new_page()
    pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append('pageerror: ' + str(e)[:200]))
    pg.on('console', lambda m: pg.errs.append('console: ' + m.text[:200]) if m.type == 'error' and not (m.location or {}).get('url', '').endswith('favicon.ico') else None)
    await pg.clock.install(time=RELOJ)
    base = base_de(APPDIR)
    await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(estado(lang))])
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>document.getElementById('view')&&document.getElementById('view').children.length>0")
    await pg.wait_for_timeout(500)
    return ctx, pg


# lee la hoja abierta: título, botones del grupo de monedas, el <p> que viene después del grupo, los botones de abajo
HOJA_JS = """()=>{const s=document.querySelector('#sheet.open');if(!s)return {abierta:false};
  const tx=e=>(e.textContent||'').replace(/\\s+/g,' ').trim();
  const g=s.querySelector('[role=group]');
  const mon=g?[...g.querySelectorAll('button')].map(tx):[];
  let frase=null,debajo=null;
  if(g){const ps=[...s.querySelectorAll('p')].filter(p=>g.compareDocumentPosition(p)&Node.DOCUMENT_POSITION_FOLLOWING);
    if(ps.length){frase=tx(ps[0]);const rg=g.getBoundingClientRect(),rp=ps[0].getBoundingClientRect();debajo=rp.top>=rg.bottom-1&&rp.height>0;}}
  const fuera=[...s.querySelectorAll('button')].filter(x=>!g||!g.contains(x)).map(tx);
  return {abierta:true,titulo:[...s.querySelectorAll('h1,h2,h3')].map(tx)[0]||null,monedas:mon,frase,frase_debajo:debajo,botones:fuera,
    todo:tx(s).slice(0,400)}}"""


async def a_la_hoja(pg, lang):
    """Hoy › engranaje › Ajustes › fila «Moneda». Devuelve dict con lo que pasó en cada paso."""
    P = {}
    P['en_hoy'] = await pg.evaluate("()=>!document.querySelector('#sheet.open')&&!!document.querySelector('header [data-action=settings]')")
    await pg.click('header [data-action=settings]')
    await pg.wait_for_timeout(500)
    grupo = pg.locator('#view .aj-grupo[data-g=app] .aj-cab.reac-ir')
    if await grupo.count() and await grupo.is_visible():
        await grupo.click()
        await pg.wait_for_timeout(300)
    # la fila de Ajustes cuyo texto empieza con «Moneda»/«Currency» (como la ve una persona)
    fila = pg.locator('#view button:visible, #view [role=button]:visible, #view a:visible, #sheet button:visible, #sheet [role=button]:visible, #sheet a:visible').filter(has_text=TITULO[lang])
    n = await fila.count()
    P['filas_moneda'] = n
    if n:
        await fila.first.scroll_into_view_if_needed()
        await fila.first.click()
        await pg.wait_for_timeout(600)
    return P


def caso_hoja(lang):
    async def f(b):
        R = {}
        ctx, pg = await abrir(b, lang)
        R['ok_pre_idioma'] = await pg.evaluate("()=>S.lang") == lang
        P = await a_la_hoja(pg, lang)
        R['ok_pre_en_hoy_con_datos'] = P['en_hoy']
        R['ok_pre_fila_moneda_en_ajustes'] = P['filas_moneda'] >= 1
        h = await pg.evaluate(HOJA_JS)
        R['info_hoja'] = h
        R['ok_hoja_abierta'] = h['abierta']
        R['ok_frase_6cd2_letra_por_letra'] = h.get('frase') == FRASE[lang]
        if not R['ok_frase_6cd2_letra_por_letra']:
            R['info_frase'] = {'esperada': FRASE[lang], 'en_pantalla': h.get('frase')}
        R['ok_frase_debajo_de_los_botones'] = bool(h.get('frase_debajo'))
        R['ok_cinco_monedas'] = h.get('monedas') == MONEDAS
        R['ok_atras'] = ATRAS[lang] in (h.get('botones') or [])
        R['ok_titulo_moneda'] = h.get('titulo') == TITULO[lang]
        R['errores'] = list(pg.errs)
        await ctx.close()
        return R
    return f


async def diccionario(b):
    R = {}
    ctx, pg = await abrir(b, 'es')
    d = await pg.evaluate("()=>({es:I18N.es.currency_hint,en:I18N.en.currency_hint})")
    R['info'] = d
    for lang in ('es', 'en'):
        R[f'ok_currency_hint_{lang}_igual_a_6cd2'] = d.get(lang) == FRASE[lang]
    R['errores'] = list(pg.errs)
    await ctx.close()
    return R


async def ctrl_abre(b):
    R = {}
    ctx, pg = await abrir(b, 'es')
    P = await a_la_hoja(pg, 'es')
    R['ok_pre_en_hoy_con_datos'] = P['en_hoy']
    R['ok_fila_moneda_en_ajustes'] = P['filas_moneda'] >= 1
    h = await pg.evaluate(HOJA_JS)
    R['ok_la_hoja_abre'] = h['abierta']
    R['ok_titulo_moneda'] = h.get('titulo') == TITULO['es']
    R['info'] = {'titulo': h.get('titulo'), 'monedas': h.get('monedas')}
    R['errores'] = list(pg.errs)
    await ctx.close()
    return R


CASOS = [('hoja_es', caso_hoja('es')), ('hoja_en', caso_hoja('en')), ('diccionario', diccionario), ('ctrl_abre', ctrl_abre)]


async def main():
    fallan = [f'SOLO desconocido: {x}' for x in SOLO if x not in dict(CASOS)]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            try:
                R = await fn(b)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:300],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'moneda_frase' in l][-3:]}
            m = [k for k, v in R.items() if k.startswith('ok_') and not v] + (['excepcion'] if 'excepcion' in R else []) + \
                (['errores de consola'] if any(R.get(k) for k in R if k.startswith('errores')) else [])
            R['_resultado'] = 'PASA' if not m else 'FALLA: ' + ', '.join(m)
            print(json.dumps({'caso': nombre, 'app': APPDIR, **R}, ensure_ascii=False, indent=1))
            sys.stdout.flush()
            if m:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'moneda_frase', 'fallan': fallan}, ensure_ascii=False))
    assert not fallan, 'moneda_frase falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(main())
