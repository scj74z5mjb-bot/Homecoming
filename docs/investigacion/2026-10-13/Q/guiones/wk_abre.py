# Revisión 8 (6): abre la bienvenida de una copia de la app en WebKit (Playwright) y espera N s; dice OK, CAÍDA (la página se cayó) o ERROR. Basado en la prueba del revisor (wk2.py).
# Uso: python3 wk_abre.py <carpeta app> <ancho> <alto> <light|dark> <segundos>
import sys, asyncio, json, os, threading, http.server, functools
from playwright.async_api import async_playwright
APP, W, H, tema, seg = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], float(sys.argv[5])
class Hh(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1',0), functools.partial(Hh, directory=APP)); threading.Thread(target=srv.serve_forever, daemon=True).start()
async def main():
    async with async_playwright() as p:
        b = await p.webkit.launch()
        c = await b.new_context(viewport={'width':W,'height':H}, device_scale_factor=2, color_scheme=tema, has_touch=True, is_mobile=True); pg = await c.new_page()
        caida = []; pg.on('crash', lambda *_: caida.append(1))
        try:
            await pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html'); await pg.wait_for_timeout(seg*1000)
            r = await pg.evaluate("(()=>{const s=document.querySelector('#view .onb');return s?s.className:'sin bienvenida'})()")
            print(os.path.basename(os.path.dirname(os.path.dirname(APP))), W, H, tema, 'OK', r)
        except Exception as e: print(os.path.basename(os.path.dirname(os.path.dirname(APP))), W, H, tema, 'CAÍDA' if caida else 'ERROR', str(e).split('\n')[0][:120])
        await b.close()
asyncio.run(main())
