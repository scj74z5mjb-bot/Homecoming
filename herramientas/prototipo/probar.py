# Prueba el prototipo armado como lo sirve el visor de claude.ai: un marco con sandbox que abre index.html (envuelto en el
# esqueleto del visor). Desde la v3, index.html ES la app: sin iframe y sin saltar de archivo.
# Uso: cd <carpeta armada> && python3 <repo>/herramientas/prototipo/probar.py
# Revisa a 320, 390 y 430: que la app arranque dentro del esqueleto, que la barra se vea y no desborde, que el selector guarde la forma,
# que «De cero» borre los datos y conserve la forma, y que no haya errores de consola (salvo el favicon de la página de prueba).
import threading, http.server, functools, os, json
from playwright.sync_api import sync_playwright
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
D = os.getcwd()
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=D)); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
sk = '<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{padding-top:env(safe-area-inset-top,0px)}body{margin:0}[hidden]{display:none!important}</style></head><body>' + open('index.html', encoding='utf-8').read() + '</body></html>'
open('_wrapped.html', 'w', encoding='utf-8').write(sk)
R = {}; ok = True
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    for W, H in ((320, 568), (390, 844), (430, 932)):
        open('_outer.html', 'w').write(f'<!doctype html><html><body style="margin:0"><iframe id=o sandbox="allow-scripts allow-same-origin allow-forms allow-popups allow-downloads" src="/_wrapped.html" style="width:{W}px;height:{H}px;border:0"></iframe></body></html>')
        pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2, locale='es-CR', has_touch=True, is_mobile=True)
        errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'favicon' not in m.text and '404' not in m.text else None)
        pg.on('pageerror', lambda e: errs.append('PAGEERR ' + str(e)))
        pg.goto(f'http://127.0.0.1:{port}/_outer.html'); pg.wait_for_timeout(3500)
        frs = [f for f in pg.frames if f.url.endswith('_wrapped.html')]
        r = {'en_app': bool(frs)}
        if frs:
            fr = frs[0]
            r['barra'] = fr.evaluate("(()=>{const b=document.getElementById('protoBar').getBoundingClientRect();return {y:Math.round(b.top),h:Math.round(b.height),ancho_pagina:document.documentElement.scrollWidth,ancho:innerWidth,iframes:document.querySelectorAll('iframe').length}})()")
            r['onb'] = fr.evaluate('onb()')
            pg.screenshot(path=f'_p-{W}.png')
            fr.select_option('#protoRs', 'D'); pg.wait_for_timeout(2500)
            fr = [f for f in pg.frames if f.url.endswith('_wrapped.html')][0]
            r['forma_tras_elegir'] = fr.evaluate('tourRs()')
            fr.evaluate("S.onboarded=true;save()"); r['onb_antes_de_borrar'] = fr.evaluate('onb()')
            fr.click('#protoReset'); pg.wait_for_timeout(200); fr.click('#protoYes'); pg.wait_for_timeout(2500)
            fr = [f for f in pg.frames if f.url.endswith('_wrapped.html')][0]
            r['tras_borrar'] = fr.evaluate("({onb:onb(),forma:tourRs(),claves:Object.keys(localStorage)})")
        r['errores'] = errs
        bien = r['en_app'] and r['barra']['ancho_pagina'] == W and r['barra']['iframes'] == 0 and r['barra']['y'] == 0 and r['forma_tras_elegir'] == 'D' and r['tras_borrar']['onb'] and r['tras_borrar']['forma'] == 'D' and not errs
        r['ok'] = bien; ok &= bien; R[W] = r
        pg.close()
    b.close()
srv.shutdown()
print(json.dumps(R, indent=1, ensure_ascii=False)); print('TODO_OK' if ok else 'FALLA')
