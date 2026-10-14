# [Q, 13 oct: copia de O/pub/comun.py; PUB es maq-Q-pub (SP es la carpeta de arriba de pub/)]
# Piezas comunes de la prueba de maq-O-pub: sirve la carpeta por http y la envuelve en el esqueleto del visor (como probar.py).
import threading, http.server, functools, os, json, io
from playwright.sync_api import sync_playwright
SP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = f'{SP}/maq-Q-pub'; CAP = f'{SP}/maq-Q-pub-capturas'; os.makedirs(CAP, exist_ok=True)   # capturas fuera de la carpeta que se publica
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
WRAP = f'{SP}/maq-Q-pub-serv'; os.makedirs(WRAP, exist_ok=True)
SK = '<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{padding-top:env(safe-area-inset-top,0px)}%s</style></head><body>%s</body></html>'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
def servir():
    # la carpeta de prueba: index.html envuelto + stk/ e icons/ de la carpeta real (enlaces simbólicos); capturas/ queda fuera
    for n in ('stk', 'icons'):
        d = f'{WRAP}/{n}'
        if os.path.islink(d) and os.readlink(d) != f'{PUB}/{n}': os.remove(d)   # 14 oct: con PUB= otra carpeta, el enlace viejo seguía sirviendo el stk/ de la carpeta de siempre
        if not os.path.islink(d): os.symlink(f'{PUB}/{n}', d)
    html = open(f'{PUB}/index.html', encoding='utf-8').read()
    # SK_SIN=1: esqueleto mínimo, sin el body{margin:0} ni el [hidden]{display:none!important} del esqueleto del autor (así podría armarlo el visor)
    css = '' if os.environ.get('SK_SIN') == '1' else 'body{margin:0}[hidden]{display:none!important}'
    open(f'{WRAP}/wrapped.html', 'w', encoding='utf-8').write(SK % (css, html))
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=WRAP))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/wrapped.html'
def pagina(browser, url, W, H, tema, extra_init=None, webkit=False):
    ctx = browser.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, locale='es-CR', color_scheme=tema, has_touch=True, is_mobile=not webkit, timezone_id='America/Costa_Rica')
    if extra_init: ctx.add_init_script(extra_init)
    pg = ctx.new_page(); pg.errs = []
    pg.on('console', lambda m: pg.errs.append(m.text) if m.type == 'error' and 'favicon' not in m.text and '404' not in m.text else None)
    pg.on('pageerror', lambda e: pg.errs.append('PAGEERR ' + str(e)))
    pg.clock.set_fixed_time('2026-10-05T15:00:00')
    pg.goto(url); pg.wait_for_timeout(1500)
    return ctx, pg
