# Humo de una tanda: se dibujan todas las tarjetas de datos.json, las fotos cargan, sin desborde a 320/390, sin errores de consola.
import json, sys, threading, http.server, functools, random
from pathlib import Path
from playwright.sync_api import sync_playwright
raiz = Path(__file__).resolve().parent.parent
D = json.loads((raiz/'datos.json').read_text(encoding='utf-8'))
html = (raiz/'index.html').read_text(encoding='utf-8')
(raiz/'_humo.html').write_text('<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"></head><body>'+html+'</body></html>', encoding='utf-8')
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(raiz))
class S(http.server.ThreadingHTTPServer): pass
http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
puerto = random.randint(20000, 60000); srv = S(('127.0.0.1', puerto), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
fallas = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
    for ancho in (320, 390):
        pg = b.new_page(viewport={'width': ancho, 'height': 844})
        errores = []
        pg.on('response', lambda r: errores.append('404 ' + r.url) if r.status >= 400 and not r.url.endswith('/favicon.ico') else None)
        pg.on('pageerror', lambda e: errores.append(str(e)))
        pg.goto(f'http://127.0.0.1:{puerto}/_humo.html'); pg.wait_for_timeout(800)
        pg.evaluate("()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager'); window.scrollTo(0,document.body.scrollHeight)}"); pg.wait_for_timeout(1500)
        r = pg.evaluate("""()=>({tarjetas:[...document.querySelectorAll('article.tarjeta')].map(a=>a.dataset.id),
          rotas:[...document.querySelectorAll('img')].filter(i=>!(i.complete&&i.naturalWidth>0)).map(i=>i.getAttribute('src')),
          desborde: document.documentElement.scrollWidth - window.innerWidth,
          fotos: document.querySelectorAll('figure.foto').length})""")
        esperadas = [q['id'] for q in D['preguntas']]
        nfotos = sum(len(q.get('fotos', [])) for q in D['preguntas'])
        if r['tarjetas'] != esperadas: fallas.append((ancho, 'tarjetas', r['tarjetas']))
        if r['rotas']: fallas.append((ancho, 'fotos rotas', r['rotas']))
        if r['fotos'] != nfotos: fallas.append((ancho, 'fotos', r['fotos'], nfotos))
        if r['desborde'] > 0: fallas.append((ancho, 'desborde', r['desborde']))
        if errores: fallas.append((ancho, 'consola', errores))
        print(ancho, r['tarjetas'], 'fotos', r['fotos'], 'rotas', len(r['rotas']), 'desborde', r['desborde'], 'errores', len(errores))
    b.close()
srv.shutdown()
print('FALLA' if fallas else 'PASA', fallas)
sys.exit(1 if fallas else 0)
