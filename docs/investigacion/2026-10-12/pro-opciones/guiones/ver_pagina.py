# Mira la página como la sirve el visor: capturas de pantalla (no de página entera: Chromium no pinta las imágenes fuera de la vista) bajando de a una pantalla.
import sys, os, re, threading, http.server, socketserver, tempfile
from playwright.sync_api import sync_playwright
SP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = int(sys.argv[1]) if len(sys.argv) > 1 else 390; TEMA = sys.argv[2] if len(sys.argv) > 2 else 'light'; OUT = f'{SP}/ver/pag{W}{TEMA[0]}'; os.makedirs(OUT, exist_ok=True)
ESQ = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><style>:root{color-scheme:light}body{margin:0;font:14px/1.4 system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style></head><body>'
d = tempfile.mkdtemp(); open(f'{d}/i.html', 'w').write(ESQ + open(f'{SP}/pagina/index.html').read() + '</body></html>'); os.symlink(f'{SP}/pagina/img', f'{d}/img')
class Hd(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=d, **k)
    def log_message(s, *a): pass
srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), Hd); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME')); ctx = b.new_context(viewport={'width': W, 'height': 900}, color_scheme=TEMA); pg = ctx.new_page()
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/i.html'); pg.wait_for_timeout(800)
    if '--abrir' in sys.argv: pg.evaluate("document.querySelectorAll('details').forEach(x=>x.open=true)")
    H = pg.evaluate('document.documentElement.scrollHeight'); i = 0
    for y in range(0, H, 800):
        pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(250); pg.screenshot(path=f'{OUT}/{i:02d}.png'); i += 1
    print(W, TEMA, 'alto', H, 'capturas', i); b.close()
srv.shutdown()
