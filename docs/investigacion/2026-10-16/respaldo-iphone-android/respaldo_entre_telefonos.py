"""respaldo_entre_telefonos.py · ¿Un «Descargar respaldo» de un teléfono se restaura en el otro? (iPhone Safari <-> Android Chrome, SOLO en Chromium)

Uso:  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python3 -I respaldo_entre_telefonos.py <carpeta-de-la-app> <carpeta-de-salidas>
No cambia la app. Sirve la carpeta con http.server, pone un estado en localStorage desde una página que no es la app, anota UN pago con los clics
de la app («Ya pagué»), baja el respaldo con el botón de «Más», lo restaura en otro contexto y compara S campo por campo.
Reloj: viernes 16 de octubre de 2026, 10:00 en Costa Rica.
"""
import asyncio, datetime, functools, json, os, re, socket, sys, threading, random, traceback
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

APPDIR = os.path.abspath(sys.argv[1]); OUT = os.path.abspath(sys.argv[2]); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(APPDIR, '..', 'pruebas')); sys.path.insert(0, os.path.join(APPDIR, '..', 'pruebas', 'lista6l'))
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
RELOJ = '2026-10-16T10:00:00-06:00'
KEY = 'homecoming.v7.proto'

_IOS = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko)'
UA = {'iphone': _IOS + ' Version/17.5 Mobile/15E148 Safari/604.1',
      'android': 'Mozilla/5.0 (Linux; Android 14; SM-A146M) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36'}


def puerto():
    while True:
        p = random.randint(20000, 60000)
        with socket.socket() as s:
            try:
                s.bind(('127.0.0.1', p)); return p
            except OSError:
                pass


class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


srv = ThreadingHTTPServer(('127.0.0.1', puerto()), functools.partial(H, directory=APPDIR))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{srv.server_address[1]}'; APP = BASE + '/index.html'


def w(pg, ms=450): return pg.wait_for_timeout(ms)


def estado(lang, theme, cur):
    D = lambda i, n, t, b, a, m, d, ins=0: {'id': i, 'onb': False, 'name': n, 'type': t, 'balance': b, 'apr': a, 'min': m, 'due': d, 'ins': ins}
    return {'lang': lang, 'theme': theme, 'cur': cur, 'onboarded': True, 'name': 'José Peña Núñez', 'nameAsked': True,
            'salary': 925000, 'hours': 173, 'essentials': 410000, 'payday': 30, 'budget': 180000, 'method': 'avalanche', 'planDone': True,
            'debts': [D('d1', 'Tarjeta BAC Ñandú', 'card', 620000, 36, 55500, 5),
                      D('d2', 'Préstamo Banco Nacional', 'loan', 3400000, 18.5, 98000, 15, 4500),
                      D('d3', 'Cámara fotográfica (3/12 cuotas)', 'cuotas', 420000, 0, 35000, 25)],
            'fund': {'balance': 250000, 'monthly': 20000, 'log': [{'id': 'g1', 'date': '2026-09-20', 'amount': 150000}, {'id': 'g2', 'date': '2026-10-02', 'amount': 100000}]},
            'yearly': [{'id': 'y1', 'name': 'Marchamo señal', 'amount': 210000, 'month': 12}, {'id': 'y2', 'name': 'Riteve', 'amount': 14500, 'month': 3, 'paid': '2026-03-10'}],
            'aguinaldo': 300000, 'aguiYear': 2026,
            'payments': [{'id': 'p1', 'debt': 'd1', 'date': '2026-09-05', 'total': 55500, 'interest': 18600, 'ins': 0},
                         {'id': 'p2', 'debt': 'd2', 'date': '2026-10-03', 'total': 98000, 'interest': 52400, 'ins': 4500},
                         {'id': 'p3', 'debt': 'd3', 'date': '2026-10-04', 'total': 35000, 'interest': 0, 'ins': 0}],
            'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}


async def nueva(b, ua, locale='es-CR', W=390, H=844):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, locale=locale, service_workers='block', timezone_id='America/Costa_Rica',
                              reduced_motion='reduce', user_agent=ua, is_mobile=True, has_touch=True, accept_downloads=True)
    ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(45000)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'favicon' not in m.location.get('url', '') else None)
    await pg.clock.install(time=RELOJ)
    return ctx, pg, errs


async def saltar_recorrido(pg):
    sk = pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible():
        await sk.first.click(); await w(pg, 400)


async def abrir_con_estado(pg, est):
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
    await pg.goto(APP); await w(pg, 1000); await saltar_recorrido(pg)


async def anotar_un_pago(pg):
    """«Ya pagué» › «Anotar el pago» con los clics de la app (así hay un pago escrito por la app, no a mano)."""
    ok = await pg.evaluate("""()=>{const n=s=>(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();const t=I18N[S.lang].paid_btn;
      const b=[...document.querySelectorAll('#view button')].find(x=>n(x.textContent)===n(t));if(b){b.setAttribute('data-hc','1');return true}return false}""")
    if ok:
        await pg.click('[data-hc="1"]'); await w(pg, 600); await pg.click('[data-action=pay-confirm]'); await w(pg, 700)
    return ok


async def abrir_mas(pg):
    await pg.click('header [data-action=settings]'); await w(pg, 600)
    await pg.click('#view [data-action=more], #sheet [data-action=more]'); await w(pg, 600)


async def descargar(pg, destino):
    """Más › «Descargar respaldo» (clic de verdad); devuelve (nombre sugerido, texto, ruta)."""
    await abrir_mas(pg)
    async with pg.expect_download() as d:
        await pg.click('[data-action=backup]')
    dl = await d.value
    await dl.save_as(destino)
    return dl.suggested_filename, open(destino, 'rb').read(), destino


async def leer_S(pg):
    return json.loads(await pg.evaluate("()=>JSON.stringify(S)"))


async def leer_LS(pg):
    r = await pg.evaluate(f"()=>localStorage.getItem('{KEY}')")
    return json.loads(r) if r else None


async def cerrar_todo(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await w(pg, 300)
    if await pg.evaluate("typeof setScr!=='undefined'&&!!setScr"):
        await pg.click('[data-action=set-close]'); await w(pg, 450)


async def restaurar_con_selector(pg, archivo, confirmar=True):
    """Más › «Restaurar un respaldo»: el clic abre el selector (se captura con expect_file_chooser) y se le pasa el archivo.
    archivo: ruta, o dict {name, mimeType, buffer} (set_input_files de Playwright)."""
    await abrir_mas(pg)
    async with pg.expect_file_chooser() as fc:
        await pg.click('[data-action=restore]')
    ch = await fc.value
    await ch.set_files(archivo)
    await w(pg, 600)
    pregunta = await pg.is_visible('#confirmYes')
    toast1 = await pg.evaluate("document.getElementById('toast').textContent")
    toast2 = toast1
    if pregunta and confirmar:
        await pg.click('#confirmYes'); await w(pg, 900)
        toast2 = await pg.evaluate("document.getElementById('toast').textContent")
    return {'selector_abrio': True, 'selector_multiple': ch.is_multiple(), 'pregunta_de_confirmar': pregunta, 'toast_al_elegir': toast1, 'toast_final': toast2}


async def restaurar_directo(pg, archivo, confirmar=True):
    """Como restaurar_con_selector pero con set_input_files sobre #restoreFile (sin pasar por Más; sirve para los casos de archivo raro)."""
    await pg.set_input_files('#restoreFile', archivo); await w(pg, 600)
    pregunta = await pg.is_visible('#confirmYes')
    toast1 = await pg.evaluate("document.getElementById('toast').textContent")
    toast2 = toast1
    if pregunta and confirmar:
        await pg.click('#confirmYes'); await w(pg, 900)
        toast2 = await pg.evaluate("document.getElementById('toast').textContent")
    return {'pregunta_de_confirmar': pregunta, 'toast_al_elegir': toast1, 'toast_final': toast2}


def diff(a, b, ruta=''):
    """Lista de (ruta, a, b) donde difieren."""
    out = []
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a: out.append((f'{ruta}.{k}', '<falta>', b[k]))
            elif k not in b: out.append((f'{ruta}.{k}', a[k], '<falta>'))
            else: out += diff(a[k], b[k], f'{ruta}.{k}')
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b): out.append((ruta + '[len]', len(a), len(b)))
        for i, (x, y) in enumerate(zip(a, b)): out += diff(x, y, f'{ruta}[{i}]')
    elif a != b or type(a) != type(b):
        out.append((ruta, a, b))
    return out


PANTALLAS = ['today', 'debts', 'savings', 'progress']


async def pantallas(pg):
    """Texto de las 4 pestañas (innerText de #view), para comparar lo que ve la persona."""
    r = {}
    for t in PANTALLAS:
        await pg.click(f'nav [data-tab={t}]'); await w(pg, 1500)
        r[t] = re.sub(r'\s+', ' ', (await pg.evaluate("document.getElementById('view').innerText")).replace(' ', ' ').replace(' ', ' ')).strip()
    await pg.click('nav [data-tab=today]'); await w(pg, 500)
    return r


async def hay_tema(pg):
    return await pg.evaluate("()=>({dataTheme:document.documentElement.getAttribute('data-theme'),oscuro:matchMedia('(prefers-color-scheme: dark)').matches,bg:getComputedStyle(document.body).backgroundColor})")


async def caso_cruzado(b, nombre, ua_origen, ua_destino, lang, theme, cur, locale_dest=None):
    R = {'caso': nombre}
    loc = 'es-CR' if lang == 'es' else 'en-US'
    # --- teléfono de origen
    ctx1, pg1, e1 = await nueva(b, UA[ua_origen], loc)
    await abrir_con_estado(pg1, estado(lang, theme, cur))
    R['pago_anotado_con_clics'] = await anotar_un_pago(pg1)
    await pg1.reload(); await w(pg1, 1000); await saltar_recorrido(pg1)   # que el consejo de «recién pagué» (solo de la sesión) no cuente como dato
    pant1 = await pantallas(pg1)
    nom, crudo, ruta = await descargar(pg1, os.path.join(OUT, f'{nombre}.json'))
    R['archivo_nombre_sugerido'] = nom; R['archivo_bytes'] = len(crudo); R['archivo_empieza_con'] = crudo[:30].decode('utf-8', 'replace')
    R['archivo_tiene_BOM'] = crudo[:3] == b'\xef\xbb\xbf'; R['archivo_tiene_CRLF'] = b'\r\n' in crudo
    await w(pg1, 300)
    S1 = await leer_S(pg1); LS1 = await leer_LS(pg1)
    R['origen_S_igual_a_localStorage'] = S1 == LS1
    R['archivo_vs_S_origen'] = [list(map(str, x)) for x in diff(json.loads(crudo.decode('utf-8')), S1)]
    R['origen_bkAt'] = S1.get('bkAt'); R['origen_nudge'] = S1.get('nudge')
    R['errores_origen'] = e1
    await ctx1.close()
    # --- teléfono de destino, app vacía
    ctx2, pg2, e2 = await nueva(b, UA[ua_destino], locale_dest or loc)
    await pg2.goto(APP); await w(pg2, 1000)
    R['destino_vacio_onboarded'] = (await leer_S(pg2)).get('onboarded')
    # la bienvenida es lo que ve una app vacía; para llegar a «Más» hay que pasarla (o abrir Ajustes desde ahí)
    # Se usa la bienvenida con clics como una persona: Empezar > saltar nombre > 3 respuestas > Entrar
    pill = pg2.locator('#langPill')
    await pg2.click('[data-action=onb-next]'); await w(pg2, 350)
    if await pg2.locator('#onbName').count():
        await pg2.click('[data-action=onb-skip]'); await w(pg2, 350)
    for v in ('100000', '50000', '900000'):
        await pg2.fill('#onbIn', v); await pg2.click('[data-action=onb-next]'); await w(pg2, 350)
    await pg2.click('[data-action=onb-finish]'); await w(pg2, 700); await saltar_recorrido(pg2)
    R['destino_antes_deudas'] = [d['name'] for d in (await leer_S(pg2))['debts']]
    r = await restaurar_con_selector(pg2, ruta)
    R['restaurar'] = r
    await cerrar_todo(pg2)
    S2 = await leer_S(pg2); LS2 = await leer_LS(pg2)
    R['destino_S_igual_a_localStorage'] = S2 == LS2
    d = diff(S1, S2)
    R['diferencias_S_origen_vs_destino'] = [[a, str(x)[:80], str(y)[:80]] for a, x, y in d]
    pant2 = await pantallas(pg2)
    R['pantallas_iguales'] = {t: pant1[t] == pant2[t] for t in PANTALLAS}
    R['pantallas_diferencias'] = {t: [pant1[t], pant2[t]] for t in PANTALLAS if pant1[t] != pant2[t]}
    await pg2.reload(); await w(pg2, 1000); await saltar_recorrido(pg2)   # recargar en el destino: lo restaurado quedó guardado
    S2r = await leer_S(pg2)
    R['destino_tras_recargar_S_igual'] = S2r == S1
    R['destino_tras_recargar_difs'] = [[a, str(x)[:80], str(y)[:80]] for a, x, y in diff(S1, S2r)]
    pant2r = await pantallas(pg2)
    R['pantallas_iguales_tras_recargar'] = {t: pant1[t] == pant2r[t] for t in PANTALLAS}
    R['pantallas_diferencias_tras_recargar'] = {t: [pant1[t], pant2r[t]] for t in PANTALLAS if pant1[t] != pant2r[t]}
    R['tema_destino'] = await hay_tema(pg2)
    R['idioma_destino'] = S2.get('lang'); R['nombre_destino'] = S2.get('name')
    R['errores_destino'] = e2
    open(os.path.join(OUT, f'{nombre}.pantallas-origen.json'), 'w').write(json.dumps(pant1, ensure_ascii=False, indent=1))
    open(os.path.join(OUT, f'{nombre}.pantallas-destino.json'), 'w').write(json.dumps(pant2, ensure_ascii=False, indent=1))
    await ctx2.close()
    return R


# ------------------------------------------------------------------ paso 3: WhatsApp / correo
def acepta_el_campo(accept, nombre, mime):
    """Emula la regla del atributo accept (HTML): cada ficha es un MIME exacto, 'tipo/*', o una extensión que empieza con punto. El selector de verdad la usa para filtrar."""
    for f in [x.strip().lower() for x in accept.split(',') if x.strip()]:
        if f.startswith('.') and nombre.lower().endswith(f): return True
        if f.endswith('/*') and mime.lower().startswith(f[:-1]): return True
        if '/' in f and not f.endswith('/*') and mime.lower() == f: return True
    return False


async def caso_archivo(b, base_bytes, etiqueta, nombre, mime, datos, accept):
    ctx, pg, errs = await nueva(b, UA['android'], 'es-CR')
    await pg.goto(APP); await w(pg, 900)
    await pg.click('[data-action=onb-next]'); await w(pg, 350)
    if await pg.locator('#onbName').count():
        await pg.click('[data-action=onb-skip]'); await w(pg, 350)
    for v in ('100000', '50000', '900000'):
        await pg.fill('#onbIn', v); await pg.click('[data-action=onb-next]'); await w(pg, 350)
    await pg.click('[data-action=onb-finish]'); await w(pg, 700); await saltar_recorrido(pg)
    await abrir_mas(pg)
    r = await restaurar_directo(pg, {'name': nombre, 'mimeType': mime, 'buffer': datos})
    S = await leer_S(pg)
    r.update({'etiqueta': etiqueta, 'nombre': nombre, 'mime': mime, 'bytes': len(datos),
              'el_selector_lo_deja_elegir_segun_accept': acepta_el_campo(accept, nombre, mime),
              'restauro': [d['name'] for d in S['debts']] == ['Tarjeta BAC Ñandú', 'Préstamo Banco Nacional', 'Cámara fotográfica (3/12 cuotas)'],
              'nombre_restaurado': S.get('name'), 'deudas': [d['name'] for d in S['debts']], 'errores': errs})
    await ctx.close()
    return r


async def main():
    res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        # lo que dice el código: el campo de archivo
        ctx, pg, _ = await nueva(b, UA['android']); await pg.goto(APP); await w(pg, 600)
        res['campo_archivo'] = await pg.evaluate("()=>{const e=document.getElementById('restoreFile');return {accept:e.getAttribute('accept'),multiple:e.multiple,hidden:e.hidden,type:e.type}}")
        accept = res['campo_archivo']['accept']
        await ctx.close()

        casos = [('A_iphone_a_android_ES_oscuro', 'iphone', 'android', 'es', 'dark', '₡'),
                 ('B_android_a_iphone_ES_oscuro', 'android', 'iphone', 'es', 'dark', '₡'),
                 ('C_iphone_a_android_EN_claro', 'iphone', 'android', 'en', 'light', '$'),
                 ('D_android_a_iphone_EN_claro', 'android', 'iphone', 'en', 'light', '$')]
        res['cruzados'] = []
        for c in casos:
            try:
                res['cruzados'].append(await caso_cruzado(b, *c))
            except Exception as ex:
                traceback.print_exc(); res['cruzados'].append({'caso': c[0], 'excepcion': repr(ex)[:400], 'traza': traceback.format_exc()[-900:]})
        # destino con el teléfono en otro idioma que la app (iPhone en inglés, app en ES)
        try:
            res['cruzados'].append(await caso_cruzado(b, 'E_iphone_a_android_ES_telefono_en_ingles', 'iphone', 'android', 'es', 'dark', '₡', locale_dest='en-US'))
        except Exception as ex:
            res['cruzados'].append({'caso': 'E', 'excepcion': repr(ex)[:400], 'traza': traceback.format_exc()[-900:]})

        # paso 3: el archivo del caso A, deformado como lo harían WhatsApp o el correo
        base = open(os.path.join(OUT, 'A_iphone_a_android_ES_oscuro.json'), 'rb').read()
        txt = base.decode('utf-8')
        crlf = txt.replace('\r\n', '\n').replace('\n', '\r\n').encode('utf-8')
        bom = b'\xef\xbb\xbf'
        V = [('original, application/json', 'homecoming-respaldo-2026-10-16.json', 'application/json', base),
             ('renombrado con (1)', 'homecoming-respaldo-2026-10-16 (1).json', 'application/json', base),
             ('sin extensión, octet-stream', 'homecoming-respaldo', 'application/octet-stream', base),
             ('sin extensión, application/json', 'homecoming-respaldo', 'application/json', base),
             ('.json con octet-stream', 'homecoming-respaldo-2026-10-16.json', 'application/octet-stream', base),
             ('.json con text/plain', 'homecoming-respaldo-2026-10-16.json', 'text/plain', base),
             ('.txt con text/plain', 'homecoming-respaldo-2026-10-16.txt', 'text/plain', base),
             ('.JSON en mayúsculas', 'HOMECOMING-RESPALDO.JSON', 'application/json', base),
             ('BOM UTF-8', 'homecoming-respaldo-2026-10-16.json', 'application/json', bom + base),
             ('CRLF', 'homecoming-respaldo-2026-10-16.json', 'application/json', crlf),
             ('BOM + CRLF + sin extensión + octet-stream', 'respaldo', 'application/octet-stream', bom + crlf),
             ('UTF-16 LE con BOM (Bloc de notas «Unicode»)', 'respaldo.json', 'application/json', b'\xff\xfe' + txt.encode('utf-16-le')),
             ('Windows-1252 (ñ y tildes en un byte)', 'respaldo.json', 'application/json', txt.encode('cp1252', 'replace')),
             ('vacío', 'respaldo.json', 'application/json', b''),
             ('cortado a la mitad', 'respaldo.json', 'application/json', base[:len(base) // 2]),
             ('una página HTML (enlace roto)', 'respaldo.json', 'text/html', b'<html><body>Not found</body></html>'),
             ('JSON válido que no es un respaldo', 'respaldo.json', 'application/json', b'{"hola":1}')]
        res['archivos_raros'] = []
        for e, n, m, d in V:
            try:
                res['archivos_raros'].append(await caso_archivo(b, base, e, n, m, d, accept))
            except Exception as ex:
                res['archivos_raros'].append({'etiqueta': e, 'excepcion': repr(ex)[:300]})
        await b.close()
    json.dump(res, open(os.path.join(OUT, 'resultado.json'), 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(res, ensure_ascii=False, indent=1)[:60000])


asyncio.run(main())
