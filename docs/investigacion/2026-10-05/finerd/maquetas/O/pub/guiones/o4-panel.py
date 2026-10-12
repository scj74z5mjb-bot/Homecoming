# W6 a (Wilmer, 10 oct) · en la maqueta navegable, el panel «Ejemplos» ofrece la hoja «Ya pagué» «Como hoy» (la de la v7.57) para comparar con la nueva.
# Abre la navegable envuelta como en el visor (http, esqueleto de comun.py), elige «Como hoy», toca «Ya pagué» en Hoy (sale la hoja de la v7.57: «Anotar el pago» con la vista previa),
# vuelve a «La nueva» (sale la nueva, con el monto grande), y comprueba que «Como hoy» se recuerda al recargar. 390 de día y 320 de noche.
# Uso: PUB=carpeta python3 o4-panel.py   (por defecto la navegable nueva, maq-O-pub junto a maq-O-pub-guiones; con la del 9 oct tiene que fallar: no hay «Como hoy»)
import os, sys, threading, http.server, functools, tempfile
from playwright.sync_api import sync_playwright
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(os.path.dirname(AQUI))
PUB = os.environ.get('PUB', f'{RAIZ}/maq-O-pub')
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
SK = '<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}[hidden]{display:none!important}</style></head><body>%s</body></html>'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
W_ = tempfile.mkdtemp(prefix='o4panel-', dir=RAIZ)
for d in ('stk', 'icons'): os.symlink(f'{PUB}/{d}', f'{W_}/{d}')
open(f'{W_}/w.html', 'w', encoding='utf-8').write(SK % open(f'{PUB}/index.html', encoding='utf-8').read())
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=W_)); threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{srv.server_address[1]}/w.html'
mal = []; vistos = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    for W, tema in ((390, 'light'), (320, 'dark')):
        ctx = b.new_context(viewport={'width': W, 'height': 844}, device_scale_factor=2, locale='es-CR', color_scheme=tema, timezone_id='America/Costa_Rica', has_touch=True, is_mobile=True)
        pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and '404' not in m.text else None)
        pg.clock.set_fixed_time('2026-10-05T15:00:00'); pg.goto(URL); pg.wait_for_timeout(1200)
        pg.click('#mqOpen'); pg.click('#mqDemo'); pg.wait_for_timeout(500)
        if pg.evaluate("document.getElementById('confirm').classList.contains('open')"): pg.click('#confirmYes'); pg.wait_for_timeout(500)
        pg.evaluate("S.toured=true;S.tips={debts:1,progress:1,money:1};S.name='Wilmer';save();render()"); pg.add_style_tag(content='.toast{display:none!important}#moreCue{display:none!important}'); pg.wait_for_timeout(500)
        try:
            pg.click('#mqOpen'); pg.wait_for_timeout(200)
            if not pg.locator('#mqPanel [data-yp=hoy]').count(): raise RuntimeError('el panel no ofrece «Como hoy»')
            box = pg.evaluate("(()=>{const q=document.querySelector('#mqPanel [data-yp=hoy]').getBoundingClientRect();return {w:q.width,h:q.height,r:q.right,fs:parseFloat(getComputedStyle(document.querySelector('#mqPanel [data-yp=hoy]')).fontSize)}})()")
            if box['h'] < 44 or box['r'] > W or box['fs'] < 14: mal.append(f'{W}/{tema}: botón «Como hoy» {box}')
            pg.click('#mqPanel [data-yp=hoy]'); pg.click('#mqCerrar'); pg.wait_for_timeout(200)
            pg.evaluate("tab='today';render()"); pg.wait_for_timeout(600)
            pg.click('#view [data-action=pay]'); pg.wait_for_timeout(600)
            a = pg.evaluate("({hoy:document.body.classList.contains('yp-hoy'),prev:!!document.querySelector('#sheet #pPrev'),hero:!!document.querySelector('#sheet .yp-hero'),txt:(document.querySelector('#sheet #pPrev')||{}).textContent||''})")
            vistos.append((W, tema, 'como hoy', a))
            if not (a['hoy'] and a['prev'] and not a['hero'] and a['txt']): mal.append(f'{W}/{tema}: «Como hoy» no abre la hoja de la v7.57 {a}')
            pg.evaluate('closeSheet(true)'); pg.reload(); pg.wait_for_timeout(1200); pg.add_style_tag(content='.toast{display:none!important}#moreCue{display:none!important}')
            r = pg.evaluate("({hoy:document.body.classList.contains('yp-hoy'),chk:document.querySelector('#mqPanel [data-yp=hoy]').getAttribute('aria-checked')})")
            if r != {'hoy': True, 'chk': 'true'}: mal.append(f'{W}/{tema}: «Como hoy» no se recuerda al recargar {r}')
            pg.click('#mqOpen'); pg.click('#mqPanel [data-yp=""]'); pg.click('#mqCerrar'); pg.wait_for_timeout(200)
            pg.evaluate("tab='today';render()"); pg.wait_for_timeout(600)
            pg.click('#view [data-action=pay]'); pg.wait_for_timeout(600)
            n = pg.evaluate("({hoy:document.body.classList.contains('yp-hoy'),prev:!!document.querySelector('#sheet #pPrev'),hero:!!document.querySelector('#sheet .yp-hero')})")
            vistos.append((W, tema, 'la nueva', n))
            if not (not n['hoy'] and n['hero'] and not n['prev']): mal.append(f'{W}/{tema}: «La nueva» no vuelve a la hoja nueva {n}')
        except Exception as e:
            mal.append(f'{W}/{tema}: {e}'.split('\n')[0][:200])
        if errs: mal.append(f'{W}/{tema}: consola {errs[:2]}')
        ctx.close()
    b.close()
srv.shutdown()
import shutil; shutil.rmtree(W_, ignore_errors=True)
print('navegable:', PUB)
for v in vistos: print('  ', v)
print('fallas:', len(mal))
for x in mal: print('  ', x)
print('OK' if not mal else 'FALLA')
sys.exit(0 if not mal else 1)
