# E2E: correo -> Email Worker (wrangler dev, workerd local) -> función con mailauth -> sellado -> «teléfono» (Chromium y WebKit) lo abre.
import os, subprocess, time, json, urllib.request, urllib.parse, sys, signal, re
from playwright.sync_api import sync_playwright
AQUI = os.path.dirname(os.path.abspath(__file__))
env = dict(os.environ, WRANGLER_SEND_METRICS='false', CI='1')
procs = []
def lanzar(cmd, cwd, listo, tiempo=90):
    p = subprocess.Popen(cmd, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, preexec_fn=os.setsid)
    procs.append(p); t0 = time.time(); buf = ''
    while time.time() - t0 < tiempo:
        l = p.stdout.readline()
        buf += l
        if re.search(listo, l): return p
        if p.poll() is not None: break
    raise SystemExit('no arrancó: ' + cmd[0] + '\n' + buf[-1500:])
def http(method, url, body=None, headers=None):
    r = urllib.request.Request(url, data=body, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(r, timeout=30) as x: return x.status, x.read()
    except urllib.error.HTTPError as e: return e.code, e.read()
try:
    lanzar(['node', 'servidor-local.mjs'], AQUI, 'listo 8799')
    lanzar(['npx', 'wrangler', 'dev', '--local', '--port', '8787', '--ip', '127.0.0.1'], os.path.join(AQUI, 'worker'), 'Ready on')
    mu = json.loads(http('GET', 'http://127.0.0.1:8799/__muestras')[1])
    resultados = {}
    with sync_playwright() as p:
        for nombre, lanz in (('chromium', lambda: p.chromium.launch(executable_path=os.environ.get('CHROME'))), ('webkit', lambda: p.webkit.launch())):
            b = lanz(); pg = b.new_page()
            errores = []; pg.on('pageerror', lambda e: errores.append(str(e)))
            pg.goto('http://127.0.0.1:8799/telefono.html'); pg.wait_for_function('window.listo === true')
            reg = pg.evaluate('registrar()'); assert reg['estado'] == 201, reg
            para = reg['id'] + '@entrada.homecoming.example'
            cod = {}
            for k in ('ok', 'falso', 'fwd', 'codigo', 'gmail'):
                q = urllib.parse.urlencode({'from': 'banco-demo@banco-demo.example', 'to': para})
                s, c = http('POST', 'http://127.0.0.1:8787/cdn-cgi/local/email?' + q, mu[k].encode('utf-8'), {'content-type': 'message/rfc822'})
                cod[k] = s
            # dirección que no existe: el Worker rechaza
            q = urllib.parse.urlencode({'from': 'a@banco-demo.example', 'to': 'zzzzzzzzzzzzzzzzzzzz@entrada.homecoming.example'})
            cod['desconocida'] = http('POST', 'http://127.0.0.1:8787/cdn-cgi/local/email?' + q, mu['ok'].encode('utf-8'), {'content-type': 'message/rfc822'})[0]
            # con OTRA llave no abre
            otra = pg.evaluate('(async () => { const m = await import("/sobre.mjs"); return (await m.nuevoPar()).priv; })()')
            malas = pg.evaluate('privOtro => recoger(privOtro)', otra)
            buenas = pg.evaluate('recoger()')
            vacio = pg.evaluate('recoger()')
            estado = http('GET', 'http://127.0.0.1:8799/__estado')[1].decode()
            resultados[nombre] = dict(codigos=cod, con_llave_equivocada=malas, con_su_llave=buenas, despues_de_borrar=vacio, errores_pagina=errores,
                                      claro_en_el_servidor=[s for s in ('Notificación de transacción', '22,000', 'COMERCIO DEMO', '123456789') if s in estado])
            b.close()
    print(json.dumps(resultados, ensure_ascii=False, indent=1))
finally:
    for pr in procs:
        try: os.killpg(os.getpgid(pr.pid), signal.SIGTERM)
        except Exception: pass
