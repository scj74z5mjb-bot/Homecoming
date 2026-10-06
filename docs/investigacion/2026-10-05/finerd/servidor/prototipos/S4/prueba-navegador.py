# S4 · prueba en el navegador. Uso: CHROME=... python3 prueba-navegador.py [chromium|webkit]
# 1) WebCrypto del navegador cierra, http_ece (Node) abre; 2) web-push (Node) cierra, WebCrypto del navegador abre; con fallas puestas a propósito.
# 3) solo Chromium: service worker + IndexedDB, mensaje de push entregado por el protocolo de DevTools (no por el servicio de push real).
import base64, json, os, subprocess, sys, time
from playwright.sync_api import sync_playwright
AQUI = os.path.dirname(os.path.abspath(__file__)); PUERTO = 8795; BASE = f'http://localhost:{PUERTO}'
MOTOR = sys.argv[1] if len(sys.argv) > 1 else 'chromium'
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
srv = subprocess.Popen(['node', os.path.join(AQUI, 'servir.mjs'), str(PUERTO)], stdout=subprocess.PIPE); srv.stdout.readline()
ok = mal = 0
def t(n, c, x=''):
    global ok, mal
    if c: ok += 1; print('  ok  ' + n)
    else: mal += 1; print('  MAL ' + n + ' ' + str(x))
def nodo(cmd, obj=None):
    return json.loads(subprocess.run(['node', os.path.join(AQUI, 'nodo.mjs'), cmd], input=json.dumps(obj or {}), capture_output=True, text=True, check=True, cwd=AQUI).stdout)
b64 = lambda b: base64.urlsafe_b64encode(b).rstrip(b'=').decode()
TEXTO = json.dumps({'web_push': 8030, 'notification': {'title': 'Tarjeta BAC', 'body': '¿Ya pagaste? ₡45 000 vence hoy', 'navigate': '/?pagar=3'}}, ensure_ascii=False)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME) if MOTOR == 'chromium' else p.webkit.launch()
        ctx = b.new_context(); pg = ctx.new_page(); errores = []
        pg.on('pageerror', lambda e: errores.append(str(e))); pg.on('console', lambda m: errores.append(m.text) if m.type == 'error' else None)
        pg.goto(BASE + '/pagina.html')
        print(f'== {MOTOR} {b.version} | HCPush: {pg.evaluate("typeof HCPush")}')
        # 1) el navegador cierra, http_ece abre
        k = nodo('gen')
        cuerpo = pg.evaluate("async ([t, k]) => HCPush.aB64u(await HCPush.cifrarPush(t, k.p256dh, k.auth))", [TEXTO, k])
        r = nodo('abrir', {**k, 'cuerpo': cuerpo}); t('el navegador cierra y http_ece (Node) abre: texto idéntico', r.get('ok') == TEXTO, r)
        r = nodo('abrir', {**k, 'auth': b64(os.urandom(16)), 'cuerpo': cuerpo}); t('con el secreto auth equivocado, http_ece NO abre', 'error' in r, r)
        r = nodo('abrir', {**nodo('gen'), 'auth': k['auth'], 'cuerpo': cuerpo}); t('con otra llave privada, http_ece NO abre', 'error' in r, r)
        raw = bytearray(base64.urlsafe_b64decode(cuerpo + '==')); raw[40] ^= 1
        r = nodo('abrir', {**k, 'cuerpo': b64(bytes(raw))}); t('un bit cambiado en la llave efímera: NO abre', 'error' in r, r)
        raw = bytearray(base64.urlsafe_b64decode(cuerpo + '==')); raw[-3] ^= 1
        r = nodo('abrir', {**k, 'cuerpo': b64(bytes(raw))}); t('un bit cambiado en el texto cerrado: NO abre', 'error' in r, r)
        # 2) web-push cierra, el navegador abre
        kk = pg.evaluate("""async () => { const par = await crypto.subtle.generateKey({ name: 'ECDH', namedCurve: 'P-256' }, true, ['deriveBits']);
          return { jwk: await crypto.subtle.exportKey('jwk', par.privateKey), p256dh: HCPush.aB64u(new Uint8Array(await crypto.subtle.exportKey('raw', par.publicKey))), auth: HCPush.aB64u(crypto.getRandomValues(new Uint8Array(16))) }; }""")
        ref = nodo('cifrar-webpush', {'p256dh': kk['p256dh'], 'auth': kk['auth'], 'texto': TEXTO})
        t('la biblioteca web-push cierra con Content-Encoding aes128gcm', ref['cabeceras'].get('Content-Encoding') == 'aes128gcm', ref['cabeceras'])
        abre = lambda body, auth, jwk: pg.evaluate("""async ([c, jwk, p, a]) => { try { const u = await HCPush.abrirPush(HCPush.deB64u(c), jwk, p, a); return { ok: new TextDecoder().decode(u) }; } catch (e) { return { error: String(e) }; } }""", [body, jwk, kk['p256dh'], auth])
        r = abre(ref['cuerpo'], kk['auth'], kk['jwk']); t('lo que cierra web-push lo abre el navegador: texto idéntico', r.get('ok') == TEXTO, r)
        r = abre(ref['cuerpo'], b64(os.urandom(16)), kk['jwk']); t('con el secreto auth equivocado, el navegador NO abre', 'error' in r, r)
        # 3) service worker + IndexedDB (solo Chromium)
        if MOTOR == 'chromium':
            print('== service worker y IndexedDB (Chromium; el mensaje de push lo entrega DevTools, no el servicio de push)')
            ctx.grant_permissions(['notifications'], origin=BASE)
            cdp = ctx.new_cdp_session(pg); regs = []
            cdp.on('ServiceWorker.workerRegistrationUpdated', lambda e: regs.extend(e.get('registrations', [])))
            cdp.send('ServiceWorker.enable')
            pg.evaluate("navigator.serviceWorker.register('/sw.js').then(() => navigator.serviceWorker.ready)")
            pg.wait_for_function("navigator.serviceWorker.controller || true"); time.sleep(1.0)
            regid = [r for r in regs if r.get('scopeURL', '').startswith(BASE)][-1]['registrationId']
            def empujar(datos=None):
                pg.evaluate("navigator.serviceWorker.ready.then(r => r.getNotifications().then(l => l.forEach(n => n.close())))")
                cdp.send('ServiceWorker.deliverPushMessage', {'origin': BASE, 'registrationId': regid, 'data': datos if datos is not None else ''})
                for _ in range(40):
                    time.sleep(0.15)
                    n = pg.evaluate("navigator.serviceWorker.ready.then(r => r.getNotifications()).then(l => l.map(n => ({ t: n.title, b: n.body, d: n.data })))")
                    if n: return n
                return []
            hoy = pg.evaluate("new Date(Date.now() - 6 * 3600e3).getUTCDate()")
            n = empujar(); t('sin espejo y sin contenido: sale el aviso genérico (nunca silencioso)', len(n) == 1 and n[0]['t'] == 'Homecoming' and 'Hoy puede vencer algo' in n[0]['b'], n)
            t('en el service worker localStorage NO existe (typeof = undefined): por eso hace falta IndexedDB', n and n[0]['d']['ls'] == 'undefined', n)
            pg.evaluate("guardarEspejo", None) if False else None
            pg.evaluate("([h]) => guardarEspejo({ verMonto: true, deudas: [{ id: 3, nombre: 'la tarjeta BAC', monto: 45000, dia: h, pagado: false }, { id: 4, nombre: 'el carro', monto: 120000, dia: 31, pagado: false }] })", [hoy])
            n = empujar(); t('forma ii: con el espejo, el texto sale de lo guardado en el teléfono («Hoy vence la tarjeta BAC», «₡45 000»)', len(n) == 1 and n[0]['t'] == 'Hoy vence la tarjeta BAC' and '₡45 000' in n[0]['b'] and n[0]['d']['url'] == './?pagar=3', n)
            pg.evaluate("([h]) => guardarEspejo({ verMonto: false, deudas: [{ id: 3, nombre: 'la tarjeta BAC', monto: 45000, dia: h, pagado: false }] })", [hoy])
            n = empujar(); t('sin «mostrar montos»: el aviso no trae el monto (la pantalla de bloqueo no lo enseña)', len(n) == 1 and '45' not in n[0]['b'] and '₡' not in n[0]['b'], n)
            pg.evaluate("([h]) => guardarEspejo({ verMonto: true, deudas: [{ id: 3, nombre: 'la tarjeta BAC', monto: 45000, dia: h, pagado: true }] })", [hoy])
            n = empujar(); t('si ya está pagada en la app, igual sale un aviso (no se puede callar), pero genérico, sin «¿Ya pagaste? ₡45 000»', len(n) == 1 and '45' not in n[0]['b'], n)
            n = empujar(json.dumps({'web_push': 8030, 'notification': {'title': 'Préstamo', 'body': '¿Ya pagaste?', 'navigate': '/?pagar=9'}}))
            t('forma iii / declarativo: si el aviso trae su texto, se usa ese', len(n) == 1 and n[0]['t'] == 'Préstamo', n)
            pg.evaluate("indexedDB.deleteDatabase('hc-avisos')"); time.sleep(0.3)
            n = empujar(); t('si IndexedDB está vacío o se borró: vuelve al genérico (sin fallar)', len(n) == 1 and n[0]['t'] == 'Homecoming', n)
            n = empujar('esto no es json {{{'); t('un mensaje roto no tumba nada: sale el genérico', len(n) == 1 and n[0]['t'] == 'Homecoming', n)
        t('sin errores en la consola de la página', not errores, errores)
        b.close()
finally:
    srv.terminate()
print(f'\nresultado {MOTOR}: {ok} ok, {mal} mal'); sys.exit(1 if mal else 0)
