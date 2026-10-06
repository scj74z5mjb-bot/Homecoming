# Prueba de punta a punta: un «teléfono» (Chromium, WebCrypto del navegador) registra su buzón, un «atajo» (Python, HTTP) deposita,
# el servidor sella, el teléfono recoge, abre y borra. Más: Node sella/Chromium abre, y al revés. Uso: CHROME=... python3 prueba-chromium.py
import json, os, subprocess, sys, time, urllib.request, urllib.error
from playwright.sync_api import sync_playwright
AQUI = os.path.dirname(os.path.abspath(__file__)); PUERTO = 8791; BASE = f'http://127.0.0.1:{PUERTO}'
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
srv = subprocess.Popen(['node', os.path.join(AQUI, 'servidor-http.mjs'), str(PUERTO)], stdout=subprocess.PIPE); srv.stdout.readline()
ok = mal = 0
def t(nombre, cond, extra=''):
    global ok, mal
    if cond: ok += 1; print('  ok  ' + nombre)
    else: mal += 1; print('  MAL ' + nombre + ' ' + str(extra))
def http(metodo, ruta, tok=None, cuerpo=None):
    r = urllib.request.Request(BASE + ruta, method=metodo, data=(cuerpo if isinstance(cuerpo, bytes) else json.dumps(cuerpo).encode()) if cuerpo is not None else None, headers={'content-type': 'application/json', **({'authorization': 'Bearer ' + tok} if tok else {})})
    try:
        with urllib.request.urlopen(r) as x: return x.status, x.read()
    except urllib.error.HTTPError as e: return e.code, e.read()
def nodo(obj): return json.loads(subprocess.run(['node', os.path.join(AQUI, 'cruce.mjs')], input=json.dumps(obj), capture_output=True, text=True, check=True).stdout)
CORREO = subprocess.run(['node', '-e', "import('./muestra.mjs').then(m=>process.stdout.write(m.correoBAC()))"], cwd=AQUI, capture_output=True, text=True).stdout
salida = {}
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME); pg = b.new_page(); errores = []
        pg.on('pageerror', lambda e: errores.append(str(e))); pg.on('console', lambda m: errores.append(m.text) if m.type == 'error' else None)
        pg.goto(BASE + '/')
        print('== Chromium', b.version, '| WebCrypto: X25519 y P-256')
        # 1) llaves no extraíbles guardadas en IndexedDB y recuperadas tras recargar
        for ver in (1, 2):
            nom = 'P-256' if ver == 1 else 'X25519'
            r = pg.evaluate("""async (ver) => {
              const S = await import('/sellado.mjs');
              const par = await S.generarPar(ver, false);
              const db = await new Promise((ok, no) => { const q = indexedDB.open('hc-prueba' + ver, 1); q.onupgradeneeded = () => q.result.createObjectStore('k'); q.onsuccess = () => ok(q.result); q.onerror = () => no(q.error); });
              await new Promise((ok, no) => { const tx = db.transaction('k', 'readwrite'); tx.objectStore('k').put({ priv: par.priv, pub: par.pub }, 'par'); tx.oncomplete = ok; tx.onerror = () => no(tx.error); });
              let extraible = true; try { await crypto.subtle.exportKey('jwk', par.priv); } catch { extraible = false; }
              return { extraible, pub: S.aB64(par.pub) };
            }""", ver)
            t(f'{nom}: la llave privada NO se puede exportar (extractable=false)', r['extraible'] is False)
            pg.reload()
            r2 = pg.evaluate("""async ([ver, pubB64]) => {
              const S = await import('/sellado.mjs');
              const db = await new Promise((ok, no) => { const q = indexedDB.open('hc-prueba' + ver, 1); q.onsuccess = () => ok(q.result); q.onerror = () => no(q.error); });
              const g = await new Promise((ok, no) => { const q = db.transaction('k').objectStore('k').get('par'); q.onsuccess = () => ok(q.result); q.onerror = () => no(q.error); });
              const sobre = await S.sellar(ver, g.pub, new TextEncoder().encode('hola'), 'aad');
              return { igual: S.aB64(g.pub) === pubB64, abre: new TextDecoder().decode(await S.abrir(g.priv, g.pub, sobre, 'aad')) };
            }""", [ver, r['pub']])
            t(f'{nom}: tras recargar la página, la llave sigue en IndexedDB y abre un sobre nuevo (Chromium; Safari: no comprobado)', r2['igual'] and r2['abre'] == 'hola', r2)

        # 2) de punta a punta con HTTP real: registrar (navegador) → depositar (atajo) → recoger/abrir/borrar (navegador)
        for ver in (1, 2):
            nom = 'P-256' if ver == 1 else 'X25519'
            reg = pg.evaluate("""async (ver) => {
              const S = await import('/sellado.mjs'); const hex = n => [...crypto.getRandomValues(new Uint8Array(n))].map(x => x.toString(16).padStart(2, '0')).join('');
              const sha = async s => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))].map(x => x.toString(16).padStart(2, '0')).join('');
              const par = await S.generarPar(ver, false), id = hex(16), dep = hex(32), rec = hex(32);
              window.__t = { S, par, id, dep, rec };
              const r = await fetch('/api/buzon/' + id, { method: 'PUT', body: JSON.stringify({ ver, pub: S.aB64(par.pub), dep: await sha(dep), rec: await sha(rec) }) });
              return { estado: r.status, id, dep, rec };
            }""", ver)
            t(f'{nom}: el navegador registra su buzón (201)', reg['estado'] == 201, reg)
            e, _ = http('POST', "/api/depositar", reg['dep'], json.dumps({'de': 'notificacion@baccredomatic.com', 'texto': CORREO}).encode())
            t(f'{nom}: el «atajo» (HTTP desde Python) deposita: 202', e == 202, e)
            e2, _ = http('POST', "/api/depositar", 'f' * 64)
            t(f'{nom}: el «atajo» con un token que no es: 401', e2 == 401, e2)
            almacen = urllib.request.urlopen(BASE + '/_t/almacen').read().decode()
            t(f'{nom}: lo que quedó en el almacén del servidor no trae «Monto» ni «SUPER MERCADO» ni «BAC Credomatic»', all(x not in almacen for x in ('Monto', 'SUPER MERCADO', 'BAC Credomatic')))
            r = pg.evaluate("""async () => {
              const { S, par, id, rec } = window.__t, h = { authorization: 'Bearer ' + rec };
              const j = await (await fetch('/api/buzon/' + id + '/avisos', { headers: h })).json(); const a = j.avisos[0], aad = `hc-buzon-v1|${id}|${a.n}`, sobre = S.deB64(a.s);
              const claro = new TextDecoder().decode(await S.abrir(par.priv, par.pub, sobre, aad));
              // llave equivocada
              const otro = await S.generarPar(par.ver, false); let abrioOtro = false; try { await S.abrir(otro.priv, otro.pub, sobre, aad); abrioOtro = true; } catch {}
              let abrioOtroConMiPub = false; try { await S.abrir(otro.priv, par.pub, sobre, aad); abrioOtroConMiPub = true; } catch {}
              // un byte cambiado, en todas las posiciones
              let alteradosQueAbrieron = 0; for (let i = 0; i < sobre.length; i++) { const x = sobre.slice(); x[i] ^= 1; try { await S.abrir(par.priv, par.pub, x, aad); alteradosQueAbrieron++; } catch {} }
              const del = await fetch('/api/buzon/' + id + '/borrar', { method: 'POST', headers: h, body: JSON.stringify({ n: [a.n] }) });
              const despues = await (await fetch('/api/buzon/' + id + '/avisos', { headers: h })).json();
              return { claro, abrioOtro, abrioOtroConMiPub, alteradosQueAbrieron, posiciones: sobre.length, borrado: del.status, quedan: despues.avisos.length, sobreB64: a.s.length, aad };
            }""")
            t(f'{nom}: el navegador abre el aviso y es igual al que mandó el atajo', json.loads(r['claro'])['texto'] == CORREO)
            t(f'{nom}: FALLA con otra llave privada (dos formas)', r['abrioOtro'] is False and r['abrioOtroConMiPub'] is False)
            t(f'{nom}: FALLA si se cambia un byte ({r["posiciones"]} posiciones probadas, 0 se abrieron)', r['alteradosQueAbrieron'] == 0, r['alteradosQueAbrieron'])
            t(f'{nom}: el navegador borra del servidor y ya no queda nada', r['borrado'] == 200 and r['quedan'] == 0)
        t('sin errores de consola ni de página', not errores, errores[:3])

        # 3) cruces: Node sella y Chromium abre; Chromium sella y Node abre con node:crypto (independiente)
        for ver in (1, 2):
            nom = 'P-256' if ver == 1 else 'X25519'
            par = pg.evaluate("""async (ver) => { const S = await import('/sellado.mjs'); const par = await S.generarPar(ver, true);
              window.__c = { S, par }; return { pub: S.aB64(par.pub), jwk: await crypto.subtle.exportKey('jwk', par.priv) }; }""", ver)
            aad = 'hc-buzon-v1|' + '1' * 32 + '|1760000000000-0a0b0c0d'
            s = nodo({'op': 'sellar', 'ver': ver, 'pub': par['pub'], 'texto': CORREO, 'aad': aad})['sobre']
            r = pg.evaluate("""async ([s, aad]) => { const { S, par } = window.__c; try { return { t: new TextDecoder().decode(await S.abrir(par.priv, par.pub, S.deB64(s), aad)) }; } catch (e) { return { error: e.name }; } }""", [s, aad])
            t(f'{nom}: Node 22 sella → Chromium abre', r.get('t') == CORREO, r)
            r = pg.evaluate("""async ([s, aad]) => { const { S, par } = window.__c; try { return { t: new TextDecoder().decode(await S.abrir(par.priv, par.pub, S.deB64(s), aad)) }; } catch (e) { return { error: e.name }; } }""", [s, aad.replace('1' * 32, '2' * 32)])
            t(f'{nom}: Node sella → Chromium con otro AAD: falla', 'error' in r, r)
            sc = pg.evaluate("""async ([ver, pub, aad, texto]) => { const { S } = window.__c; const x = await S.sellar(ver, S.deB64(pub), new TextEncoder().encode(texto), aad); return S.aB64(x); }""", [ver, par['pub'], aad, CORREO])
            r = nodo({'op': 'abrir-independiente', 'sobre': sc, 'pub': par['pub'], 'jwk': par['jwk'], 'aad': aad})
            t(f'{nom}: Chromium sella → Node abre con node:crypto (sin WebCrypto ni mi código)', r.get('texto') == CORREO, r)
            # medidas en Chromium
            m = pg.evaluate("""async ([ver, pub, aad, texto]) => { const { S, par } = window.__c; const N = 200; const pubB = S.deB64(pub), dat = new TextEncoder().encode(texto);
              let t0 = performance.now(); for (let i = 0; i < 20; i++) await S.generarPar(ver, false); const gen = (performance.now() - t0) / 20;
              t0 = performance.now(); let sobre; for (let i = 0; i < N; i++) sobre = await S.sellar(ver, pubB, dat, aad); const sel = (performance.now() - t0) / N;
              t0 = performance.now(); for (let i = 0; i < N; i++) await S.abrir(par.priv, par.pub, sobre, aad); const abr = (performance.now() - t0) / N;
              return { generarParMs: +gen.toFixed(2), sellarMs: +sel.toFixed(2), abrirMs: +abr.toFixed(2), sobreBytes: sobre.length }; }""", [ver, par['pub'], aad, json.dumps({'de': 'notificacion@baccredomatic.com', 'asunto': 'Notificación de transacción', 'texto': CORREO, 'recibido': '2026-10-05T19:04:11-06:00'})])
            salida[nom] = m
        b.close()
finally:
    srv.terminate()
print('\nMEDIDAS Chromium (máquina de pruebas, no un iPhone): ' + json.dumps(salida))
print(f'\n{ok} bien, {mal} mal'); sys.exit(1 if mal else 0)
