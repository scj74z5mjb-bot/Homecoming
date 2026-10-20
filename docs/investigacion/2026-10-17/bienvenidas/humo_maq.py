# Prueba de humo de la maqueta (espera a que todas las imágenes estén decodificadas que variantes.json pida 14 cuadros y que los 14 carguen; y mira 8 s qué cuadros se ven: con pasos de 20 ms y requestAnimationFrame se puede saltar alguno, así que pide al menos 12): carga a 440x956 y 320x568, de día y de noche; errores de consola, imágenes que no cargan, cuadros del que vuela.
# Uso: CHROME=… python3 -I humo_maq.py carpeta-de-la-maqueta  (MOTOR=webkit; ALETEO=n cuadros que se esperan, 14 por defecto). Una copia sin img/yig-aleteo-14.png tiene que fallar.
import sys, os, threading, http.server, functools, json
from playwright.sync_api import sync_playwright
D = sys.argv[1]; MOTOR = os.environ.get('MOTOR', 'chromium')
class Callado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Callado, directory=D)); threading.Thread(target=srv.serve_forever, daemon=True).start()
fallas = 0
with sync_playwright() as p:
    nav = p.webkit.launch() if MOTOR == 'webkit' else p.chromium.launch(executable_path=os.environ['CHROME'])
    for W, H in ((440, 956), (320, 568)):
        for tema in ('light', 'dark'):
            pg = nav.new_page(viewport={'width': W, 'height': H}, color_scheme=tema); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('response', lambda r: errs.append(f'{r.status} {r.url}') if r.status >= 400 and not r.url.endswith('favicon.ico') else None)
            pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html'); pg.wait_for_timeout(500)
            r = pg.evaluate("""async()=>{await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));const vistos=new Set();const t0=performance.now();await new Promise(res=>{const f=()=>{document.querySelectorAll('img').forEach(i=>{const s=i.getAttribute('src')||'';if(s.includes('yig-aleteo')&&i.complete&&i.naturalWidth>0&&getComputedStyle(i).display!=='none'&&parseFloat(getComputedStyle(i).opacity)>.5)vistos.add(s)});performance.now()-t0<8000?requestAnimationFrame(f):res()};f()});
              const V=await (await fetch('img/variantes.json')).json();const fr=V.vuelo.cuadros.map(c=>typeof c==='string'?c:c.src||c);
              const cargan=(await Promise.all(fr.map(n=>{const i=new Image();i.src='img/'+String(n).replace(/^img\//,'').replace(/\.png$/,'')+'.png';return i.decode().then(()=>1,()=>0)}))).reduce((a,b)=>a+b,0);
              const im=[...document.images];return {n:im.length,vistos:vistos.size,fr:fr.length,cargan,rotas:im.filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.getAttribute('src')).slice(0,5),
              
              carro:im.filter(i=>(i.getAttribute('src')||'').includes('carro-cuerpo')).length}}""")
            mal = errs or r['rotas'] or r['fr'] != int(os.environ.get('ALETEO', 14)) or r['cargan'] != r['fr'] or r['vistos'] < r['fr'] - 2 or not r['carro']
            fallas += bool(mal); print(W, H, tema, 'FALLA' if mal else 'BIEN', json.dumps(r), errs[:2]); pg.close()
    nav.close()
print('fallas:', fallas); sys.exit(1 if fallas else 0)
