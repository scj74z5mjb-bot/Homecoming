"""v7.85 · spec 6ab.2, «Decisión de Wilmer (tarjeta, 31 oct 17:26:25Z)», puntos 1–9: recordatorios por suscripción (webcal) en iPhone y iPad.
Prueba independiente, escrita desde el spec (no desde el código). Usa assert e imprime JSON; las claves ok_* tienen que ser true.

Uso (desde cualquier carpeta):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python pruebas/v785/calendario.py                       # la app de este repo (app/) y su servidor (servidor/local.mjs)
  APP=/otra/copia/app python pruebas/v785/calendario.py   # otra copia: usa APP/../servidor/local.mjs (o SERVIDOR=/ruta/local.mjs)
  SOLO=servidor,iphone python ...                         # solo esos casos

Casos: servidor (punto 7, directo con urllib contra local.mjs), iphone (puntos 2–5: hoja, Cancelar, Agregar, qué sube, webcal, al día solo,
sin cambios no sube, sin internet sube al volver, cal_on_hint, tocar otra vez), mismo_calendario (punto 3: igual al archivo de Android salvo
DESCRIPTION y la cabecera), ipad (MacIntel + toque, y un iPad con «iPad» en el agente), sin_servidor (punto 2: cal_fail y nada guardado),
respaldo (punto 5), quitar (punto 6: fila de Ajustes con confirmación y cal_off_done), borrar_todo (punto 6, con y sin internet),
en_camino (punto 6, H2: «Borrar todo» y «Quitar…» esperan la subida retenida con page.route y no la reviven), cambio_en_subida (H4),
quitar_sin_internet (H3: cal_fail, no «Listo»; se borra al volver), enlace (punto 2: #calGo pasa a <a href=webcal> y la hoja se cierra al
esconderse), otra_vez (punto 4: webcal antes del PUT; servidor vacío → mismo id con ?nuevo=1; «Borrar todo» con ese revive en camino;
sin internet cal_fail), cancelar_en_subida (punto 2: «Cancelar» con el primer PUT en camino no deja nada),
android_compu (punto 1: archivo como antes), textos (ES/EN con los textos del spec) e ingles (la hoja y el calendario en inglés).

Supuestos (lo que el spec no fija):
- «sitio» del enlace webcal = el de window.HC_API (la app se abre desde file://); se exige webcal://localhost:<puerto>/api/cal/<id>.ics.
- «abre una hoja»: se busca el título y el texto visibles en pantalla (hoja o ventana de confirmación, cualquiera de las dos).
- PUT sin Authorization: se acepta 400, 401 o 403 (el spec solo dice que hace falta la llave); el caso es que no guarde.
- «Tocar otra vez»: sin la hoja de la primera vez, sin id nuevo, y abre el mismo enlace.
- La fila cal_off se busca en Ajustes y en Ajustes › Más (el spec dice «En Ajustes»).
- «Sin internet» = las peticiones a /api/cal/ se cortan con page.route (el servidor sigue vivo para poder leerlo).
- Los avisos de red del navegador («Failed to load resource») en los tramos sin internet no cuentan como errores de la app; se listan aparte.
- Comillas rectas o tipográficas (" “ ” y ' ’) se consideran iguales al comparar los textos en inglés; la igualdad exacta se informa aparte.
Contra 32fab6c2 (la v7.85 antes de los arreglos del revisor) fallan, cada uno con su error: ok_s_sin_nuevo_no_crea, ok_s_rezagado_no_revive,
ok_s_cr_lf_sueltos_400, ok_s_parametros_400, ok_s_action_solo_display, ok_s_sin_vevent_400, ok_s_64kb_en_bytes, ok_i_primer_put_nuevo,
ok_e_borrar/quitar_espera_la_subida y _no_revive, ok_c_cambio_durante_subida_llega y ok_qi_avisa_cal_fail.
Contra 07cb9809 fallan ok_d_nada_en_servidor, ok_e_otra_vez_sin_internet_cal_fail y ok_f_* (nada en el servidor, nada guardado, no abre
webcal); a, b y c entraron en 07cb9809 y fallan contra 32fab6c2 (ok_a_*, ok_b_webcal_antes_del_put, ok_c_recrea_mismo_id).
Que puede fallar: con la copia sin esta función (v7.84) falla el servidor (404 en todo), la hoja, iPad, «sin servidor», Ajustes, «Borrar todo» y
los textos; Android y computadora pasan (no cambian). Con tres mutaciones de la v7.85 fuera del repo: el monto en DESCRIPTION tumba
ok_i_sin_montos y ok_i_desc_cal_desc; subir sin esperar 3 s tumba ok_i_espera_3s_del_ultimo; el servidor sin lista de propiedades tumba
ok_s_prop_fuera_400_no_guarda. PUERTO=n cambia el puerto (usa n y n+1).
No comprobado aquí (no hay WebKit ni iPhone): que el iPhone pregunte si te suscribís, «Quitar alertas», cada cuánto vuelve a leer el calendario,
ni qué hace el sistema con webcal://. Chromium solo deja ver que la app intenta ir al enlace (evento request con esquema webcal).
"""
import asyncio, json, os, re, secrets, subprocess, sys, time, traceback, urllib.request, urllib.error
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
APPDIR = os.path.abspath(os.environ.get('APP') or os.path.join(RAIZ, 'app'))
APP = 'file://' + os.path.join(APPDIR, 'index.html')
SERVIDOR = os.environ.get('SERVIDOR') or os.path.join(os.path.dirname(APPDIR), 'servidor', 'local.mjs')
CHROME = os.environ.get('CHROME') or None
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
PORT = int(os.environ.get('PUERTO') or 8811)
API = f'http://localhost:{PORT}'
CERRADO = PORT + 1   # nadie escucha aquí: «sin servidor»
RELOJ = '2026-10-02T10:00:00-06:00'   # deudas del ejemplo vencen el 5, 15 y 20: las tres pendientes este mes
KEY = 'homecoming.v7.proto'
HEX32 = re.compile(r'^[0-9a-f]{32}$')
HEX64 = re.compile(r'^[0-9a-f]{64}$')

# ---- textos del spec 6ab.2 (ES / EN) ----
TX = {
    'cal_ask_h': ('Tus pagos en el calendario', 'Your payments in your calendar'),
    'cal_ask': ('Para que tu calendario se actualice solo, guardamos en nuestro servidor el nombre de cada deuda y el día que vence. Quien tenga el enlace puede verlos. «Borrar todo» los borra. Los montos no salen de tu teléfono.',   # spec 6v8.77 (Wil 24 nov 19:00:52Z, «Mismas frases, otro orden»): la frase de los montos al final
                'So your calendar updates by itself, we keep the name of each debt and its due day on our server. Anyone with the link can see them. “Erase everything” removes them. Amounts never leave your phone.'),
    'cal_ask_ok': ('Agregar a mi calendario', 'Add to my calendar'),
    'cal_desc': ('Anotalo en Homecoming cuando lo hagás.', 'Record it in Homecoming when you do.'),
    'cal_on_hint': ('Ya están en tu calendario. Si cambiás tus deudas, se actualizan solos.', "They're in your calendar. If you change your debts, they update by themselves."),
    'cal_fail': ('No se pudo conectar. Probá otra vez con internet.', "Couldn't connect. Try again with internet."),
    'cal_off': ('Quitar los recordatorios del servidor', 'Remove the reminders from the server'),
    'cal_off_done': ('Listo. Quitá también el calendario «Homecoming» en Ajustes del iPhone.', 'Done. Also remove the “Homecoming” calendar in your iPhone Settings.'),
}
TX_OPC = {'cal_alerts': ('Si te pregunta, dejá apagado «Quitar alertas». Si no, no te avisa.', 'If it asks, leave "Remove Alerts" off. Otherwise it won\'t remind you.')}
REM_HINT_ES = 'Un recordatorio por deuda (2 días antes y el mismo día) y otro el día de pago.'   # el texto de antes (rem_hint), su comienzo
PROPS = {'BEGIN', 'END', 'VERSION', 'PRODID', 'CALSCALE', 'METHOD', 'X-WR-CALNAME', 'REFRESH-INTERVAL', 'X-PUBLISHED-TTL', 'UID', 'DTSTAMP',
         'DTSTART', 'DURATION', 'RRULE', 'SUMMARY', 'DESCRIPTION', 'ACTION', 'TRIGGER'}

_IOS = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko)'
UA = {
    'iphone': _IOS + ' Version/17.5 Mobile/15E148 Safari/604.1',
    'ipad_mac': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Safari/605.1.15',
    'ipad_viejo': 'Mozilla/5.0 (iPad; CPU OS 12_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/12.1.2 Mobile/15E148 Safari/604.1',
    'android': 'Mozilla/5.0 (Linux; Android 14; SM-A146M) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36',
    'mac': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Safari/605.1.15',
}
IPAD_INIT = ("Object.defineProperty(Navigator.prototype,'platform',{get:()=>'MacIntel',configurable:true});"
             "Object.defineProperty(Navigator.prototype,'maxTouchPoints',{get:()=>5,configurable:true});")
MAC_INIT = ("Object.defineProperty(Navigator.prototype,'platform',{get:()=>'MacIntel',configurable:true});"
            "Object.defineProperty(Navigator.prototype,'maxTouchPoints',{get:()=>0,configurable:true});")
# Lo que la app no puede saber de antemano: el ejemplo de siempre, ya con el plan hecho y sin recorrido ni consejos.
DATOS = "S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};S.lang=%s;save();render()"


def q(s):
    return s.replace('“', '"').replace('”', '"').replace('’', "'").replace('‘', "'")


def http(method, path, body=None, key=None):
    h = {}
    if key:
        h['Authorization'] = 'Bearer ' + key
    data = body.encode('utf-8') if isinstance(body, str) else body
    if data is not None:
        h['Content-Type'] = 'text/calendar; charset=utf-8'
    rq = urllib.request.Request(API + path, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(rq, timeout=10) as r:
            return r.status, {k.lower(): v for k, v in r.headers.items()}, r.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        return e.code, {k.lower(): v for k, v in e.headers.items()}, e.read().decode('utf-8', 'replace')


def unfold(ics):
    return ics.replace('\r\n ', '').replace('\r\n\t', '').replace('\n ', '')


def lineas(ics):
    return [x for x in unfold(ics).replace('\r\n', '\n').split('\n') if x]


def prop(linea):
    return re.split(r'[;:]', linea, maxsplit=1)[0]


def idde(url):
    return url.split('/api/cal/')[1].split('?')[0]


def ics_ok(n=1, extra='', nombre='algo', accion='DISPLAY'):
    ev = ''.join(f'BEGIN:VEVENT\r\nUID:x{i}@t\r\nDTSTAMP:20261002T160000Z\r\nDTSTART:20261005T090000\r\nDURATION:PT15M\r\nRRULE:FREQ=MONTHLY;BYMONTHDAY=5\r\n'
                 f'SUMMARY:Pagar {nombre} {i}\r\nDESCRIPTION:texto\r\n{extra}BEGIN:VALARM\r\nACTION:{accion}\r\nDESCRIPTION:Pagar\r\nTRIGGER:-P2D\r\nEND:VALARM\r\nEND:VEVENT\r\n'
                 for i in range(n))
    return ('BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//prueba//ES\r\nCALSCALE:GREGORIAN\r\nMETHOD:PUBLISH\r\nX-WR-CALNAME:Homecoming\r\n'
            'REFRESH-INTERVAL;VALUE=DURATION:PT12H\r\nX-PUBLISHED-TTL:PT12H\r\n' + ev + 'END:VCALENDAR\r\n')


# ---------------------------------------------------------------- punto 7: el servidor
def caso_servidor(R):
    i1, k1, k2 = secrets.token_hex(16), secrets.token_hex(32), secrets.token_hex(32)
    body = ics_ok(2)
    nuevo = lambda i: f'/api/cal/{i}?nuevo=1'
    s, _, _ = http('PUT', nuevo(i1), body)
    R['s_put_sin_llave'] = s
    R['ok_s_put_sin_llave_no'] = s in (400, 401, 403) and http('GET', f'/api/cal/{i1}.ics')[0] == 404
    # sin ?nuevo=1 no crea (una subida rezagada después de borrar no lo revive)
    s, _, _ = http('PUT', f'/api/cal/{i1}', body, k1)
    R['s_put_sin_nuevo'] = s
    R['ok_s_sin_nuevo_no_crea'] = s == 404 and http('GET', f'/api/cal/{i1}.ics')[0] == 404
    s, _, _ = http('PUT', nuevo(i1), body, k1)
    R['s_put_crea'] = s
    R['ok_s_put_crea'] = 200 <= s < 300
    s, h, txt = http('GET', f'/api/cal/{i1}.ics')
    R['s_get'] = [s, h.get('content-type'), h.get('x-robots-tag'), h.get('x-content-type-options')]
    R['ok_s_get_texto'] = s == 200 and txt == body
    R['ok_s_get_tipo'] = (h.get('content-type') or '').replace(' ', '').lower() == 'text/calendar;charset=utf-8'
    R['ok_s_get_noindex'] = 'noindex' in (h.get('x-robots-tag') or '').lower() and (h.get('x-content-type-options') or '').lower() == 'nosniff'
    s, _, _ = http('PUT', f'/api/cal/{i1}', ics_ok(1), k2)
    R['s_put_otra_llave'] = s
    R['ok_s_otra_llave_401'] = s == 401 and http('GET', f'/api/cal/{i1}.ics')[2] == body
    s, _, _ = http('PUT', nuevo(i1), ics_ok(1), k2)
    R['s_put_nuevo_otra_llave'] = s
    R['ok_s_nuevo_no_pisa_otra_llave'] = s in (401, 403, 409) and http('GET', f'/api/cal/{i1}.ics')[2] == body
    s, _, _ = http('PUT', f'/api/cal/{i1}', ics_ok(3), k1)
    R['ok_s_misma_llave_actualiza'] = 200 <= s < 300 and http('GET', f'/api/cal/{i1}.ics')[2] == ics_ok(3)
    guardado = ics_ok(3)

    def rechaza(nombre, cuerpo):
        """400 en el id que ya existe (no cambia) y en uno nuevo con ?nuevo=1 (no se crea)."""
        i2 = secrets.token_hex(16)
        http('PUT', f'/api/cal/{i1}', guardado, k1)   # si un caso anterior lo cambió (servidor sin el arreglo), que no arrastre a este
        s1 = http('PUT', f'/api/cal/{i1}', cuerpo, k1)[0]
        s2 = http('PUT', nuevo(i2), cuerpo, k1)[0]
        R.setdefault('s_rechazos', {})[nombre] = [s1, s2]
        return s1 == 400 and s2 == 400 and http('GET', f'/api/cal/{i2}.ics')[0] == 404 and http('GET', f'/api/cal/{i1}.ics')[2] == guardado
    # propiedades fuera de la lista
    R['ok_s_prop_fuera_400_no_guarda'] = all([rechaza(n, ics_ok(1, ln)) for n, ln in
        {'LOCATION': 'LOCATION:Casa\r\n', 'ATTACH': 'ATTACH:https://x.example/a\r\n', 'X-EVIL': 'X-EVIL:1\r\n', 'ORGANIZER': 'ORGANIZER:mailto:a@b.c\r\n'}.items()])
    # CR o LF sueltos dentro de una línea
    R['ok_s_cr_lf_sueltos_400'] = all([rechaza('CR suelto', ics_ok(1, 'SUMMARY:a\rLOCATION:x\r\n')), rechaza('LF suelto', ics_ok(1, 'SUMMARY:a\nLOCATION:x\r\n')),
                                       rechaza('CR suelto sin propiedad', ics_ok(1, nombre='a\rb')), rechaza('LF suelto sin propiedad', ics_ok(1, nombre='a\nb'))])
    # parámetros: solo REFRESH-INTERVAL;VALUE=DURATION (que ics_ok ya trae y se acepta)
    base = ics_ok(1)
    R['ok_s_parametros_400'] = all([
        rechaza('DTSTART;TZID', base.replace('DTSTART:20261005T090000', 'DTSTART;TZID=America/Costa_Rica:20261005T090000')),
        rechaza('SUMMARY;LANGUAGE', base.replace('SUMMARY:Pagar', 'SUMMARY;LANGUAGE=es:Pagar')),
        rechaza('SUMMARY;ALTREP', base.replace('SUMMARY:Pagar', 'SUMMARY;ALTREP="https://x.example":Pagar')),
        rechaza('REFRESH-INTERVAL;VALUE=TEXT', base.replace('REFRESH-INTERVAL;VALUE=DURATION:', 'REFRESH-INTERVAL;VALUE=TEXT:')),
        rechaza('REFRESH-INTERVAL;VALUE=DURATION;X=1', base.replace('REFRESH-INTERVAL;VALUE=DURATION:', 'REFRESH-INTERVAL;VALUE=DURATION;X=1:')),
        rechaza('TRIGGER;RELATED', base.replace('TRIGGER:-P2D', 'TRIGGER;RELATED=END:-P2D'))])
    # ACTION:DISPLAY como única acción
    R['ok_s_action_solo_display'] = all([rechaza('ACTION:AUDIO', ics_ok(1, accion='AUDIO')), rechaza('ACTION:EMAIL', ics_ok(1, accion='EMAIL')),
                                         rechaza('ACTION:PROCEDURE', ics_ok(1, accion='PROCEDURE'))])
    # al menos un VEVENT
    R['ok_s_sin_vevent_400'] = rechaza('sin VEVENT', ics_ok(0))
    # tiene que empezar en BEGIN:VCALENDAR y terminar en END:VCALENDAR
    R['ok_s_bordes_400'] = all([rechaza('no empieza', 'hola\r\n' + ics_ok(1)), rechaza('no termina', ics_ok(1)[:-len('END:VCALENDAR\r\n')])])
    # tamaño en bytes: ~61 KB entra; ~69 KB no; y uno con ñ que en letras es menos de 64 K pero en bytes es más, tampoco
    i4 = secrets.token_hex(16)
    chico, grande = ics_ok(240), ics_ok(270)
    mb_si, mb_no = ics_ok(215, nombre='ñ' * 20), ics_ok(232, nombre='ñ' * 20)
    R['s_tamanos'] = {'chico': len(chico.encode()), 'grande': len(grande.encode()), 'ñ_si_bytes': len(mb_si.encode()),
                      'ñ_no_letras': len(mb_no), 'ñ_no_bytes': len(mb_no.encode())}
    assert len(chico.encode()) < 65536 < len(grande.encode()) and len(mb_si.encode()) < 65536 and len(mb_no) < 65536 < len(mb_no.encode()), R['s_tamanos']
    sc = http('PUT', nuevo(i4), chico, k1)[0]
    R['ok_s_64kb'] = 200 <= sc < 300 and rechaza('grande', grande)
    sm = http('PUT', nuevo(secrets.token_hex(16)), mb_si, k1)[0]
    R['s_tamanos_estado'] = [sc, sm]
    R['ok_s_64kb_en_bytes'] = 200 <= sm < 300 and rechaza('ñ: 64 K en letras, más en bytes', mb_no)
    # id que no es 32 hex: 404
    malos = ['abc', 'z' * 32, secrets.token_hex(16)[:31], secrets.token_hex(17), '../' + secrets.token_hex(16)]
    R['s_id_malo'] = [http('GET', f'/api/cal/{m}.ics')[0] for m in malos] + [http('PUT', nuevo(m), ics_ok(1), k1)[0] for m in malos[:4]]
    R['ok_s_id_malo_404'] = all(x == 404 for x in R['s_id_malo'])
    # DELETE: otra llave 401; con la llave 204 y después 404; y una subida rezagada sin ?nuevo=1 no lo revive
    d1 = http('DELETE', f'/api/cal/{i1}', None, k2)[0]
    d0 = http('DELETE', f'/api/cal/{i1}')[0]
    R['s_delete_otra_o_sin'] = [d1, d0]
    R['ok_s_delete_otra_401'] = d1 == 401 and d0 in (400, 401, 403) and http('GET', f'/api/cal/{i1}.ics')[0] == 200
    d2 = http('DELETE', f'/api/cal/{i1}', None, k1)[0]
    R['s_delete'] = d2
    R['ok_s_delete_204_y_404'] = d2 == 204 and http('GET', f'/api/cal/{i1}.ics')[0] == 404
    s = http('PUT', f'/api/cal/{i1}', ics_ok(3), k1)[0]
    R['s_put_rezagado'] = s
    R['ok_s_rezagado_no_revive'] = s == 404 and http('GET', f'/api/cal/{i1}.ics')[0] == 404


# ---------------------------------------------------------------- la app
# v8 (spec 6v8.1 fila 24): Ajustes en pantalla con grupos; su texto está en #view, no en la hoja
AJ_TEXTO = "document.getElementById('sheet').innerText+'\\n'+((document.querySelector('#view .aj-grupo')&&document.querySelector('#view .set-scr'))||{innerText:''}).innerText"

# en la 7.114 respaldo, CSV, «Borrar todo» y «Quitar los recordatorios» están en la hoja «Más»; en la v8 (fila 24) en los grupos de Ajustes, y «Más» solo trae los ejemplos
# v8 (spec 6v8.40, fila 45): con la capa 67 esas filas viven en la pantalla «Tus datos», que se abre con su fila (.reac-ir), como una persona
MAS = "closeSheet(true);shSettings();if(!document.querySelector('#view .aj-grupo'))shMore();else{const ir=document.querySelector('#view .aj-grupo[data-g=datos] .reac-ir');if(ir)ir.click()}"

class Tel:
    """Un teléfono: contexto propio, reloj fijo, HC_API, registro de lo que va a /api/cal/ y de los webcal://."""

    def __init__(s):
        s.cal = []        # (método, url, authorization, cuerpo)
        s.webcal = []     # urls webcal:// pedidas
        s.offline = False
        s.errs = []
        s.red = []        # avisos de red en tramos sin internet
        s.retraso = 0     # segundos que se retiene la próxima subida (PUT); se usa una vez
        s.retenido = None  # url de la subida retenida mientras espera
        s.llega = []      # (método, url, momento en que la app la pidió)
        s.fin = []        # (método, url, momento en que la app recibió la respuesta de la subida retenida)

    async def abrir(s, b, ua=None, init=(), api=API, lang='es', W=390, H=844):
        o = dict(viewport={'width': W, 'height': H}, locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block',
                 reduced_motion='reduce', accept_downloads=True)
        if ua:
            o['user_agent'] = ua
            o['has_touch'] = ua != UA['mac']
        s.ctx = await b.new_context(**o)
        s.ctx.set_default_timeout(4000)
        await s.ctx.add_init_script(f"window.HC_API='{api}';")
        await s.ctx.add_init_script("window.AJ_ABIERTOS=['num','app','datos','ayuda']")   # v8 (spec 6v8.1 fila 24): Ajustes en grupos que se pliegan; todos abiertos
        for x in init:
            await s.ctx.add_init_script(x)

        async def ruta(route):
            r = route.request
            if s.offline:
                s.cal.append((r.method, r.url, 'OFFLINE', None))
                return await route.abort('internetdisconnected')
            h = await r.all_headers()
            s.cal.append((r.method, r.url, h.get('authorization'), r.post_data))
            s.llega.append((r.method, r.url, time.monotonic()))
            if r.method == 'PUT' and s.retraso:
                d, s.retraso, s.retenido = s.retraso, 0, r.url
                await asyncio.sleep(d)
                resp = await route.fetch()          # llega al servidor ahora; la app recibe la respuesta en fulfill
                await route.fulfill(response=resp)
                s.fin.append((r.method, r.url, time.monotonic()))
                s.retenido = None
                return
            await route.continue_()
        await s.ctx.route(re.compile(r'.*/api/cal/.*'), ruta)
        s.webcal_t = []   # momento de cada webcal://

        def wc(r):
            if r.url.lower().startswith('webcal:'):
                s.webcal.append(r.url); s.webcal_t.append(time.monotonic())
        s.ctx.on('request', wc)
        s.pg = await s.ctx.new_page()

        def con(m):
            if m.type != 'error':
                return
            (s.red if 'Failed to load resource' in m.text else s.errs).append(m.text)
        s.pg.on('console', con)
        s.pg.on('pageerror', lambda e: s.errs.append('pageerror: ' + str(e)))
        await s.pg.clock.install(time=RELOJ)
        await s.pg.goto(APP)
        await s.pg.wait_for_timeout(600)
        await s.pg.evaluate(DATOS % json.dumps(lang))
        await s.pg.wait_for_timeout(300)
        return s

    def puts(s):
        return [c for c in s.cal if c[0] == 'PUT' and c[2] != 'OFFLINE']

    def dels(s):
        return [c for c in s.cal if c[0] == 'DELETE' and c[2] != 'OFFLINE']

    async def ls(s):
        return await s.pg.evaluate("(()=>{const o={};for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);o[k]=localStorage.getItem(k);}return o})()")

    async def visible(s, texto):
        return await s.pg.evaluate("""t=>{const all=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect(),cs=getComputedStyle(e);
          return r.width>0&&r.height>0&&cs.visibility!=='hidden'&&cs.display!=='none'&&+cs.opacity!==0&&[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())});
          const n=x=>x.replace(/[“”]/g,'"').replace(/[’‘]/g,"'").replace(/\\s+/g,' ').trim();return all.some(e=>n(e.innerText||'').includes(n(t)))}""", texto)

    async def boton(s, texto):
        loc = s.pg.locator('button:visible, [role=button]:visible').filter(has_text=re.compile(r'^\s*' + re.escape(texto) + r'\s*$'))
        return loc

    async def toque_recordar(s):
        await s.pg.evaluate("closeSheet(true)")
        await s.pg.wait_for_timeout(150)
        await s.pg.evaluate("shMonth()")
        await s.pg.wait_for_timeout(400)
        await s.pg.locator('#sheet [data-action=reminders]').click()
        await s.pg.wait_for_timeout(600)

    async def toast(s):
        return await s.pg.evaluate("(document.getElementById('toast')||{}).textContent||''")

    async def hint_mes(s):
        await s.pg.evaluate("closeSheet(true)")
        await s.pg.wait_for_timeout(150)
        await s.pg.evaluate("shMonth()")
        await s.pg.wait_for_timeout(400)
        return await s.pg.evaluate("document.getElementById('sheet').innerText")

    async def texto_ajustes(s):
        await s.pg.evaluate("closeSheet(true);shSettings()")
        await s.pg.wait_for_timeout(350)
        a = await s.pg.evaluate(AJ_TEXTO)
        await s.pg.evaluate(MAS)
        await s.pg.wait_for_timeout(350)
        m = await s.pg.evaluate(AJ_TEXTO)
        return a, m

    async def suscribir(s, lang=0):
        """Toca el botón y, si sale la hoja, «Agregar». Devuelve (id, llave) de la primera subida nueva."""
        n0 = len(s.puts())
        await s.toque_recordar()
        await (await s.boton(TX['cal_ask_ok'][lang])).click()
        for _ in range(30):
            if len(s.puts()) > n0:
                break
            await s.pg.wait_for_timeout(200)
        await s.pg.wait_for_timeout(500)
        p = s.puts()[n0]
        cid = idde(p[1])
        return cid, (p[2] or '')[7:] if (p[2] or '').startswith('Bearer ') else p[2]

    async def cerrar(s):
        await s.ctx.close()


def montos_ausentes(ics, datos):
    """Ningún monto del ejemplo (mínimo, saldo, póliza, tasa, salario, básicos, presupuesto, ahorro) ni símbolo de moneda ni %."""
    L = [x for x in lineas(ics) if prop(x) not in ('DTSTAMP', 'DTSTART')]   # fechas y horas tienen cifras que no son montos
    txt = '\n'.join(L)
    hallado = [c for c in ('₡', '$', '€', '£', '%') if c in txt]
    nums = set()
    for d in datos['debts']:
        nums |= {d['min'], d['balance'], d['ins']}
    nums |= {datos['salary'], datos['essentials'], datos['budget'], datos['fund']['balance'], datos['fund']['monthly']}
    for n in sorted(x for x in nums if x and x >= 1000):
        n = int(round(n))
        for f in {str(n), f'{n:,}', f'{n:,}'.replace(',', '.'), f'{n:,}'.replace(',', ' '), f'{n:,}'.replace(',', ' '), f'{n:,}'.replace(',', ' ')}:
            if f in txt:
                hallado.append(f)
    for d in datos['debts']:
        a = d['apr']
        for f in {f'{a}%', f'{a} %', str(a).replace('.', ',') + '%', f'{a:.2f}'}:
            if f in txt:
                hallado.append(f)
    return hallado


def eventos(ics):
    ev, cur = [], None
    for x in lineas(ics):
        if x == 'BEGIN:VEVENT':
            cur = []
        elif x == 'END:VEVENT':
            ev.append(cur); cur = None
        elif cur is not None:
            cur.append(x)
    return ev


async def caso_iphone(b, R):
    T = Tel(); await T.abrir(b, UA['iphone'])
    pg = T.pg
    datos = await pg.evaluate("JSON.parse(JSON.stringify(S))")
    ls0 = await T.ls()
    a0, m0 = await T.texto_ajustes()
    R['ok_i_sin_fila_cal_off_antes'] = TX['cal_off'][0] not in a0 and TX['cal_off'][0] not in m0
    R['ok_i_hint_antes_rem_hint'] = REM_HINT_ES in await T.hint_mes()
    # primera vez: la hoja
    await T.toque_recordar()
    R['i_hoja'] = [await T.visible(TX['cal_ask_h'][0]), await T.visible(TX['cal_ask'][0]),
                   await (await T.boton(TX['cal_ask_ok'][0])).count(), await (await T.boton('Cancelar')).count()]
    R['ok_i_hoja_primera_vez'] = R['i_hoja'][0] and R['i_hoja'][1] and R['i_hoja'][2] == 1 and R['i_hoja'][3] >= 1
    R['ok_i_hoja_no_sube_ni_abre'] = not T.cal and not T.webcal
    # «Cancelar» no sube nada
    await (await T.boton('Cancelar')).first.click()
    await pg.wait_for_timeout(1500)
    ls1 = await T.ls()
    R['ok_i_cancelar_nada'] = not T.cal and not T.webcal and set(ls1) == set(ls0) and not await T.visible(TX['cal_ask'][0])
    # «Agregar»
    cid, llave = await T.suscribir()
    R['i_id'] = cid; R['i_llave_len'] = len(llave or '')
    R['ok_i_id_32hex'] = bool(HEX32.match(cid))
    R['i_primer_put'] = T.puts()[0][1].split('/api/cal/')[1]
    R['ok_i_primer_put_nuevo'] = R['i_primer_put'] == cid + '?nuevo=1'
    R['ok_i_llave_64hex'] = bool(HEX64.match(llave or ''))
    st, h, ics = http('GET', f'/api/cal/{cid}.ics')
    R['ok_i_en_servidor'] = st == 200 and ics == T.puts()[0][3]
    R['i_webcal'] = list(T.webcal)
    R['ok_i_abre_webcal'] = f'webcal://localhost:{PORT}/api/cal/{cid}.ics' in T.webcal
    # qué sube (punto 3)
    L = lineas(ics)
    activas = [d for d in datos['debts'] if d['balance'] > 0]
    R['ok_i_calname'] = 'X-WR-CALNAME:Homecoming' in L
    R['i_refresh'] = [x for x in L if prop(x) in ('REFRESH-INTERVAL', 'X-PUBLISHED-TTL')]
    R['ok_i_refresh_12h'] = any(prop(x) == 'REFRESH-INTERVAL' and x.endswith(':PT12H') for x in L) and 'X-PUBLISHED-TTL:PT12H' in L
    R['ok_i_pagar_cada_deuda'] = all(f'SUMMARY:Pagar {d["name"]}' in L for d in activas)
    ev = eventos(ics)
    deu = [e for e in ev if any(x.startswith('SUMMARY:Pagar ') for x in e)]
    R['i_eventos'] = [len(ev), len(deu)]
    # DESCRIPTION de cada evento de deuda (la del evento, antes del primer VALARM)
    desc_ev = []
    for e in deu:
        top = e[:e.index('BEGIN:VALARM')] if 'BEGIN:VALARM' in e else e
        desc_ev += [x[len('DESCRIPTION:'):] for x in top if x.startswith('DESCRIPTION:')]
    R['i_desc'] = sorted(set(desc_ev))
    # v7.114 · spec 6bs.9 (12 nov): cada aviso de deuda lleva RRULE, SALVO el aviso aparte de una compra a cuotas con este mes sin cerrar y el siguiente ya
    # adelantado entero: ese es de un solo mes (UID homecoming-<id>-<AAAAMM>@homecoming.app, DTSTART en ese mes), va antes del aviso con RRULE de la misma
    # compra (UID homecoming-<id>@homecoming.app, que empieza después) y, como todos, dice `cal_desc` sin monto. Cualquier otro aviso sin RRULE sigue fallando.
    def _uid(e):
        return next((x[4:] for x in e if x.startswith('UID:')), '')
    def _ds(e):
        return next((x.split(':', 1)[1][:6] for x in e if x.startswith('DTSTART')), '')
    con_rrule = {_uid(e): _ds(e) for e in deu if any(x.startswith('RRULE:') for x in e)}
    def _aparte_6bs9(e):
        m = re.fullmatch(r'homecoming-(.+)-(\d{6})@homecoming\.app', _uid(e))
        if not m or any(x.startswith('RRULE:') for x in e):
            return False
        d = next((d for d in activas if d['id'] == m.group(1)), None)
        sig = con_rrule.get(f'homecoming-{m.group(1)}@homecoming.app')
        return bool(d) and d.get('type') == 'cuotas' and _ds(e) == m.group(2) and bool(sig) and sig > m.group(2)
    aparte = [e for e in deu if _aparte_6bs9(e)]
    R['i_avisos_aparte_6bs9'] = [_uid(e) for e in aparte]
    R['ok_i_desc_cal_desc'] = len(deu) == len(activas) + len(aparte) and desc_ev and all(x == TX['cal_desc'][0] for x in desc_ev) and len(desc_ev) == len(deu)
    R['ok_i_avisos_2d_y_mismo_dia'] = all('TRIGGER:-P2D' in e and 'TRIGGER:PT0M' in e and (any(x.startswith('RRULE:') for x in e) or _aparte_6bs9(e)) for e in deu)
    R['ok_i_dia_de_pago'] = len(ev) == len(activas) + len(aparte) + 1
    R['i_montos_hallados'] = montos_ausentes(ics, datos)
    R['ok_i_sin_montos'] = not R['i_montos_hallados'] and (llave or 'x') not in ics
    R['i_props_fuera'] = sorted({prop(x) for x in L} - PROPS)
    R['ok_i_solo_props_de_la_lista'] = not R['i_props_fuera']
    # punto 5: id y llave solo en el teléfono, en una clave aparte
    ls2 = await T.ls()
    R['i_claves_nuevas'] = sorted(set(ls2) - set(ls0))
    R['ok_i_guardado_aparte'] = any(cid in v and (llave or '') in v for k, v in ls2.items() if k != KEY) and cid not in ls2.get(KEY, '') and (llave or 'x') not in ls2.get(KEY, '')
    sj = await pg.evaluate("JSON.stringify(S)")
    sh = await pg.evaluate("typeof shared==='function'?JSON.stringify(shared()):''")
    R['ok_i_no_en_S'] = cid not in sj and (llave or 'x') not in sj and cid not in sh and (llave or 'x') not in sh
    # cal_on_hint debajo del botón, en vez de rem_hint
    hm = await T.hint_mes()
    R['ok_i_cal_on_hint'] = TX['cal_on_hint'][0] in hm and REM_HINT_ES not in hm
    # fila de Ajustes con suscripción
    a1, m1 = await T.texto_ajustes()
    R['ok_i_fila_cal_off_con_suscripcion'] = TX['cal_off'][0] in a1 or TX['cal_off'][0] in m1
    await pg.evaluate("closeSheet(true)")
    # punto 4: al día solo, 3 s después del último cambio
    n0 = len(T.puts())
    await pg.wait_for_timeout(4000)
    R['ok_i_quieto_sin_cambios'] = len(T.puts()) == n0
    await pg.evaluate("S.debts.find(d=>d.id==='d1').name='Tarjeta Uno';save()")
    await pg.wait_for_timeout(1500)
    await pg.evaluate("S.debts.find(d=>d.id==='d1').name='Tarjeta Dos';save()")
    await pg.wait_for_timeout(2000)
    R['i_puts_a_los_2s_del_ultimo'] = len(T.puts()) - n0
    R['ok_i_espera_3s_del_ultimo'] = len(T.puts()) == n0
    await pg.wait_for_timeout(2500)
    nuevos = T.puts()[n0:]
    R['i_puts_despues'] = len(nuevos)
    R['ok_i_sube_una_vez_al_cambiar'] = len(nuevos) == 1 and idde(nuevos[0][1]) == cid and 'SUMMARY:Pagar Tarjeta Dos' in lineas(http('GET', f'/api/cal/{cid}.ics')[2])
    R['ok_i_actualizaciones_sin_nuevo'] = len(T.puts()) > 1 and all('nuevo' not in p[1] for p in T.puts()[1:])
    R['ok_i_misma_llave'] = all((p[2] or '') == 'Bearer ' + (llave or '') for p in T.puts())
    # sin cambios: no sube (aunque pase el tiempo y DTSTAMP sea otro)
    n1 = len(T.puts())
    await pg.wait_for_timeout(1500)
    await pg.evaluate("save()")
    await pg.wait_for_timeout(1000)
    await pg.evaluate("S.debts.find(d=>d.id==='d1').name='Tarjeta Dos';save()")
    await pg.wait_for_timeout(4500)
    R['i_puts_sin_cambio'] = len(T.puts()) - n1
    R['ok_i_sin_cambio_no_sube'] = len(T.puts()) == n1
    # un cambio que no toca el calendario (el ahorro) tampoco sube
    await pg.evaluate("S.fund.balance+=1000;save()")
    await pg.wait_for_timeout(4500)
    R['ok_i_cambio_ajeno_no_sube'] = len(T.puts()) == n1
    # sin internet: lo intenta al volver a abrir la app
    T.offline = True
    await pg.evaluate("S.debts.find(d=>d.id==='d1').name='Tarjeta Tres';save()")
    await pg.wait_for_timeout(4500)
    R['ok_i_sin_internet_no_llega'] = 'SUMMARY:Pagar Tarjeta Dos' in lineas(http('GET', f'/api/cal/{cid}.ics')[2])
    T.offline = False
    n2 = len(T.puts())
    await pg.reload(); await pg.wait_for_timeout(5000)
    R['i_puts_al_volver'] = len(T.puts()) - n2
    R['ok_i_al_volver_sube'] = 'SUMMARY:Pagar Tarjeta Tres' in lineas(http('GET', f'/api/cal/{cid}.ics')[2])
    # tocar otra vez: sin hoja, el mismo id, abre el mismo enlace
    w0, n3 = len(T.webcal), len(T.puts())
    await T.toque_recordar()
    hoja2 = await T.visible(TX['cal_ask'][0])
    if hoja2:   # si igual sale la hoja, se sigue para ver el id
        await (await T.boton(TX['cal_ask_ok'][0])).click()
    await pg.wait_for_timeout(1500)
    ids = {idde(p[1]) for p in T.puts()}
    R['i_otra_vez'] = {'hoja': hoja2, 'puts': len(T.puts()) - n3, 'ids': len(ids), 'webcal': T.webcal[w0:]}
    R['ok_i_otra_vez_sin_hoja'] = not hoja2
    R['ok_i_otra_vez_mismo_id'] = ids == {cid} and len(T.puts()) - n3 >= 1
    R['ok_i_otra_vez_mismo_enlace'] = T.webcal[w0:] == [f'webcal://localhost:{PORT}/api/cal/{cid}.ics']
    # respaldo (archivo) y CSV: ni el id ni la llave (punto 5)
    await pg.evaluate(MAS); await pg.wait_for_timeout(350)
    async with pg.expect_download() as dl:
        await pg.locator('#sheet [data-action=backup]:visible, #view .aj-grupo [data-action=backup]:visible').first.click()   # v8 (fila 24): en el grupo «Tus datos»
    arch = open(await (await dl.value).path(), encoding='utf-8').read()
    await pg.evaluate(MAS); await pg.wait_for_timeout(350)
    async with pg.expect_download() as dl2:
        await pg.locator('#sheet [data-action=csv]:visible, #view .aj-grupo [data-action=csv]:visible').first.click()
    csv = open(await (await dl2.value).path(), encoding='utf-8').read()
    R['ok_i_respaldo_sin_id_ni_llave'] = len(arch) > 200 and 'Tarjeta Tres' in arch and cid not in arch and (llave or 'x') not in arch and cid not in csv and (llave or 'x') not in csv
    sj = await pg.evaluate("JSON.stringify(S)")
    R['ok_i_no_en_S_al_final'] = cid not in sj and (llave or 'x') not in sj
    R['errores_iphone'] = T.errs; R['red_iphone'] = T.red
    await T.cerrar()
    return cid


async def caso_mismo_calendario(b, R):
    """Punto 3: «el mismo calendario de hoy» con tres cambios. Se compara con el archivo que baja Android con los mismos datos y el mismo reloj."""
    A = Tel(); await A.abrir(b, UA['android'])
    await A.pg.evaluate("closeSheet(true);shMonth()"); await A.pg.wait_for_timeout(400)
    async with A.pg.expect_download() as dl:
        await A.pg.locator('#sheet [data-action=reminders]').click()
    archivo = open(await (await dl.value).path(), encoding='utf-8').read()
    R['errores_mismo_android'] = A.errs
    await A.cerrar()
    I = Tel(); await I.abrir(b, UA['iphone'])
    cid, _ = await I.suscribir()
    sub = http('GET', f'/api/cal/{cid}.ics')[2]
    R['errores_mismo_iphone'] = I.errs
    await I.cerrar()
    fuera = ('DTSTAMP', 'DESCRIPTION', 'X-WR-CALNAME', 'REFRESH-INTERVAL', 'X-PUBLISHED-TTL')
    fa = [x for x in lineas(archivo) if prop(x) not in fuera]
    fs = [x for x in lineas(sub) if prop(x) not in fuera]
    R['mismo_solo_en_archivo'] = [x for x in fa if x not in fs][:10]
    R['mismo_solo_en_suscripcion'] = [x for x in fs if x not in fa][:10]
    R['ok_mismo_calendario_salvo_lo_dicho'] = fa == fs and len(fa) > 20
    # las DESCRIPTION de los avisos (VALARM) quedan como en el archivo; solo cambia la del evento de deuda
    da = [x for x in lineas(archivo) if x.startswith('DESCRIPTION:') and 'Pago del mes' not in x]
    ds = [x for x in lineas(sub) if x.startswith('DESCRIPTION:') and x != 'DESCRIPTION:' + TX['cal_desc'][0]]
    R['ok_mismo_avisos_igual'] = da == ds


async def caso_ipad(b, R):
    for nombre, ua, init in (('ipad_mac', UA['ipad_mac'], [IPAD_INIT]), ('ipad_viejo', UA['ipad_viejo'], [])):
        T = Tel(); await T.abrir(b, ua, init)
        await T.toque_recordar()
        hoja = await T.visible(TX['cal_ask_h'][0]) and await T.visible(TX['cal_ask'][0])
        R[f'ok_{nombre}_hoja'] = hoja
        if hoja:
            await (await T.boton(TX['cal_ask_ok'][0])).click()
            await T.pg.wait_for_timeout(1500)
            p = T.puts()
            cid = idde(p[0][1]) if p else ''
            R[f'ok_{nombre}_sube_y_abre'] = bool(p) and f'webcal://localhost:{PORT}/api/cal/{cid}.ics' in T.webcal
        R[f'errores_{nombre}'] = T.errs
        await T.cerrar()


async def caso_sin_servidor(b, R):
    T = Tel(); await T.abrir(b, UA['iphone'], api=f'http://localhost:{CERRADO}')
    ls0 = await T.ls()
    await T.toque_recordar()
    R['ok_ss_hoja'] = await T.visible(TX['cal_ask'][0])
    await (await T.boton(TX['cal_ask_ok'][0])).click()
    await T.pg.wait_for_timeout(2500)
    tt = await T.toast()
    R['ss_toast'] = tt
    R['ok_ss_cal_fail'] = TX['cal_fail'][0] in tt
    ls1 = await T.ls()
    nuevos = {k: v for k, v in ls1.items() if k not in ls0}
    cambiados = {k for k in ls1 if k in ls0 and ls1[k] != ls0[k]}
    hex_en = [k for k, v in ls1.items() if re.search(r'\b[0-9a-f]{32}\b', v) and not re.search(r'\b[0-9a-f]{32}\b', ls0.get(k, ''))]
    R['ss_ls'] = {'nuevas': sorted(nuevos), 'cambiadas': sorted(cambiados), 'con_hex32': hex_en}
    R['ok_ss_nada_guardado'] = not nuevos and not hex_en
    R['ok_ss_no_abre_webcal'] = not T.webcal
    R['ss_intentos'] = [c[0] for c in T.cal]
    # sin nada guardado, la próxima vez vuelve a salir la hoja
    await T.pg.evaluate("closeSheet(true)"); await T.pg.wait_for_timeout(300)
    await T.toque_recordar()
    R['ok_ss_otra_vez_hoja'] = await T.visible(TX['cal_ask'][0])
    hm = await T.hint_mes()
    R['ok_ss_hint_sigue_rem_hint'] = REM_HINT_ES in hm and TX['cal_on_hint'][0] not in hm
    R['errores_sin_servidor'] = T.errs; R['red_sin_servidor'] = T.red
    await T.cerrar()


async def caso_quitar(b, R):
    T = Tel(); await T.abrir(b, UA['iphone'])
    cid, llave = await T.suscribir()
    R['ok_q_suscrito'] = http('GET', f'/api/cal/{cid}.ics')[0] == 200
    await T.pg.evaluate("closeSheet(true);shSettings()"); await T.pg.wait_for_timeout(350)
    fila = await T.boton(TX['cal_off'][0])
    if not await fila.count():
        await T.pg.evaluate(MAS); await T.pg.wait_for_timeout(350)
        fila = await T.boton(TX['cal_off'][0])
    if not await fila.count():   # una fila puede no ser <button>: se busca por texto
        fila = T.pg.locator('#sheet').get_by_text(TX['cal_off'][0], exact=True)
    await fila.first.click(); await T.pg.wait_for_timeout(500)
    R['ok_q_confirma_antes'] = await T.pg.evaluate("document.getElementById('confirm').classList.contains('open')") and not T.dels() and http('GET', f'/api/cal/{cid}.ics')[0] == 200
    # «Cancelar» en la confirmación no borra
    await T.pg.click('#confirmNo'); await T.pg.wait_for_timeout(800)
    R['ok_q_cancelar_no_borra'] = not T.dels() and http('GET', f'/api/cal/{cid}.ics')[0] == 200
    await fila.first.click(); await T.pg.wait_for_timeout(500)
    await T.pg.click('#confirmYes'); await T.pg.wait_for_timeout(1500)
    R['q_toast'] = await T.toast()
    R['ok_q_cal_off_done'] = TX['cal_off_done'][0] in R['q_toast']
    R['ok_q_borrado_servidor'] = http('GET', f'/api/cal/{cid}.ics')[0] == 404 and any(idde(d[1]) == cid and d[2] == 'Bearer ' + llave for d in T.dels())
    ls = await T.ls()
    R['ok_q_sin_clave_local'] = not any(cid in v or llave in v for v in ls.values())
    a, m = await T.texto_ajustes()
    R['ok_q_fila_se_va'] = TX['cal_off'][0] not in a and TX['cal_off'][0] not in m
    hm = await T.hint_mes()
    R['ok_q_hint_vuelve'] = REM_HINT_ES in hm and TX['cal_on_hint'][0] not in hm
    # los datos de la persona no se tocan
    R['ok_q_datos_quedan'] = await T.pg.evaluate("S.debts.length===3&&S.payments.length>0")
    R['errores_quitar'] = T.errs
    await T.cerrar()


async def quitar(T, confirmar=True):
    await T.pg.evaluate("closeSheet(true);shSettings()"); await T.pg.wait_for_timeout(350)
    fila = await T.boton(TX['cal_off'][0])
    if not await fila.count():
        await T.pg.evaluate(MAS); await T.pg.wait_for_timeout(350)
        fila = await T.boton(TX['cal_off'][0])
    if not await fila.count():
        fila = T.pg.locator('#sheet').get_by_text(TX['cal_off'][0], exact=True)
    await fila.first.click(); await T.pg.wait_for_timeout(500)
    if confirmar:
        await T.pg.click('#confirmYes'); await T.pg.wait_for_timeout(1500)


AVISO_MIN_MS = 2000   # toast() de la app deja un aviso que no es de logro 2600 ms a la vista; 2000 deja 600 ms de holgura y falla si otro lo tapa enseguida

ESPIAR_AVISOS = """()=>{const e=document.getElementById('toast');window.__av=[];window.__avSi=null;
const f=()=>{const r=[Math.round(performance.now()),e.textContent||'',e.classList.contains('on')],u=__av[__av.length-1];if(!u||u[1]!==r[1]||u[2]!==r[2])__av.push(r);};
f();new MutationObserver(f).observe(e,{childList:true,characterData:true,subtree:true,attributes:true,attributeFilter:['class']});
document.getElementById('confirmYes').addEventListener('click',()=>{if(window.__avSi===null)window.__avSi=Math.round(performance.now());},true);}"""


async def avisos_desde_el_si(T):
    """Lo que anotó ESPIAR_AVISOS: cada aviso que salió después del «sí» de la confirmación, con los ms que estuvo a la vista sin que otro lo tapara."""
    av, si, ahora = await T.pg.evaluate("[window.__av||[],window.__avSi,Math.round(performance.now())]")
    out = []
    for i, (t0, texto, on) in enumerate(av):
        if on and si is not None and t0 >= si:
            out.append({'texto': texto, 'ms_despues_del_si': t0 - si, 'ms_a_la_vista': (av[i + 1][0] if i + 1 < len(av) else ahora) - t0})
    return out


async def retener_subida(T, nombre, segundos):
    """Cambia el nombre de la primera deuda y retiene la subida que sale 3 s después; vuelve cuando ya está en camino."""
    T.retraso = segundos
    await T.pg.evaluate("n=>{S.debts.find(d=>d.id==='d1').name=n;save()}", nombre)
    for _ in range(40):
        if T.retenido:
            return True
        await T.pg.wait_for_timeout(200)
    return False


async def caso_en_camino(b, R):
    """Spec 6ab.2 punto 6 (H2): «Borrar todo» y «Quitar…» esperan la subida que esté en camino; una subida rezagada no revive el calendario."""
    for nombre in ('borrar', 'quitar'):
        T = Tel(); await T.abrir(b, UA['iphone'])
        cid, llave = await T.suscribir()
        R[f'ok_e_{nombre}_subida_retenida'] = await retener_subida(T, 'Tarjeta Lenta', 5)
        url_put = T.retenido
        if nombre == 'borrar':
            await borrar_todo(T)
        else:
            await T.pg.evaluate(ESPIAR_AVISOS)   # antes de «Quitar…»: anota cada cambio de #toast
            await quitar(T)
        await T.pg.wait_for_timeout(8000)
        fin_put = [t for m, u, t in T.fin if m == 'PUT' and u == url_put]
        dels = [t for m, u, t in T.llega if m == 'DELETE' and idde(u) == cid]
        R[f'e_{nombre}_orden'] = {'put_termina': round(fin_put[-1], 2) if fin_put else None, 'delete_sale': [round(x, 2) for x in dels]}
        R[f'ok_e_{nombre}_espera_la_subida'] = bool(fin_put) and bool(dels) and min(dels) > fin_put[-1]
        R[f'ok_e_{nombre}_no_revive'] = http('GET', f'/api/cal/{cid}.ics')[0] == 404
        ls = await T.ls()
        R[f'ok_e_{nombre}_sin_clave_local'] = not any(cid in v or llave in v for v in ls.values())
        if nombre == 'quitar':
            # v7.114 · spec 6bq.3 (S2): al abrir la confirmación el logro que estaba a la vista se va (toastAway) y vuelve cuando no queda
            # nada abierto y el otro aviso ya se fue (achFlush). A los 8 s lo que se lee es el logro, no cal_off_done. Por eso no se lee
            # el aviso al final: se pide que cal_off_done haya salido después del «sí» y que nadie lo tapara antes de AVISO_MIN_MS.
            R['e_quitar_avisos'] = await avisos_desde_el_si(T)
            R['ok_e_quitar_cal_off_done'] = any(x['texto'] == TX['cal_off_done'][0] and x['ms_a_la_vista'] >= AVISO_MIN_MS for x in R['e_quitar_avisos'])
        R[f'errores_en_camino_{nombre}'] = T.errs
        await T.cerrar()


async def caso_cambio_en_subida(b, R):
    """Spec 6ab.2 punto 6 (H4): un cambio hecho durante una subida se sube al terminar."""
    T = Tel(); await T.abrir(b, UA['iphone'])
    cid, _ = await T.suscribir()
    R['ok_c_subida_retenida'] = await retener_subida(T, 'Tarjeta A', 6)
    await T.pg.wait_for_timeout(300)
    await T.pg.evaluate("S.debts.find(d=>d.id==='d1').name='Tarjeta B';save()")
    await T.pg.wait_for_timeout(13000)
    L = lineas(http('GET', f'/api/cal/{cid}.ics')[2])
    R['c_en_servidor'] = [x for x in L if x.startswith('SUMMARY:Pagar Tarjeta')]
    R['ok_c_cambio_durante_subida_llega'] = 'SUMMARY:Pagar Tarjeta B' in L and 'SUMMARY:Pagar Tarjeta A' not in L
    R['errores_cambio_en_subida'] = T.errs
    await T.cerrar()


async def caso_quitar_sin_internet(b, R):
    """Spec 6ab.2 punto 6 (H3): sin internet «Quitar…» avisa cal_fail (no «Listo»), queda pendiente y se borra al volver."""
    T = Tel(); await T.abrir(b, UA['iphone'])
    cid, llave = await T.suscribir()
    T.offline = True
    await quitar(T)
    tt = await T.toast()
    R['qi_toast'] = tt
    R['ok_qi_avisa_cal_fail'] = TX['cal_fail'][0] in tt and TX['cal_off_done'][0] not in tt
    R['ok_qi_sigue_en_servidor'] = http('GET', f'/api/cal/{cid}.ics')[0] == 200
    T.offline = False
    await T.pg.reload(); await T.pg.wait_for_timeout(4000)
    R['ok_qi_al_volver_borra'] = http('GET', f'/api/cal/{cid}.ics')[0] == 404
    ls = await T.ls()
    R['ok_qi_al_volver_sin_clave'] = not any(cid in v or llave in v for v in ls.values())
    R['errores_quitar_sin_internet'] = T.errs; R['red_quitar_sin_internet'] = T.red
    await T.cerrar()


async def caso_enlace(b, R):
    """Spec 6ab.2 punto 2 (a): al terminar la primera subida, el botón (#calGo) es un enlace directo al mismo webcal:// con el mismo texto,
    y la hoja se cierra cuando la página se esconde (la app se fue al Calendario)."""
    T = Tel(); await T.abrir(b, UA['iphone'])
    cid, _ = await T.suscribir()
    url = f'webcal://localhost:{PORT}/api/cal/{cid}.ics'
    g = await T.pg.evaluate("(()=>{const e=document.getElementById('calGo');return e?{tag:e.tagName,href:e.getAttribute('href'),txt:e.textContent.trim(),"
                            "abierta:document.getElementById('sheet').classList.contains('open')}:null})()")
    R['a_calgo'] = g
    R['ok_a_boton_es_enlace_webcal'] = bool(g) and g['tag'] == 'A' and g['href'] == url and g['txt'] == TX['cal_ask_ok'][0]
    await T.pg.evaluate("Object.defineProperty(document,'visibilityState',{get:()=>'hidden',configurable:true});"
                        "Object.defineProperty(document,'hidden',{get:()=>true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))")
    await T.pg.wait_for_timeout(600)
    R['ok_a_hoja_se_cierra_al_esconderse'] = bool(g) and g['abierta'] and not await T.pg.evaluate("document.getElementById('sheet').classList.contains('open')")
    R['errores_enlace'] = T.errs
    await T.cerrar()


async def caso_otra_vez(b, R):
    """Spec 6ab.2 punto 4: tocar otra vez abre webcal en el toque, antes de la red (b); con el servidor vacío lo crea otra vez con el
    mismo id (c); «Borrar todo» mientras ese revive va en camino no deja nada (d); sin internet con un cambio pendiente avisa cal_fail (e)."""
    # (b) webcal antes del PUT: el PUT se retiene 3 s
    T = Tel(); await T.abrir(b, UA['iphone'])
    cid, llave = await T.suscribir()
    url = f'webcal://localhost:{PORT}/api/cal/{cid}.ics'
    w0, n0 = len(T.webcal), len(T.llega)
    T.retraso = 3
    await T.toque_recordar()
    await T.pg.wait_for_timeout(4500)
    puts = [(u, t) for m, u, t in T.llega[n0:] if m == 'PUT']
    fin = [t for m, u, t in T.fin if m == 'PUT']
    R['b_orden'] = {'webcal': T.webcal[w0:], 'webcal_t': [round(x, 2) for x in T.webcal_t[w0:]], 'put_llega': [round(t, 2) for u, t in puts],
                    'put_termina': [round(x, 2) for x in fin]}
    R['ok_b_webcal_antes_del_put'] = T.webcal[w0:] == [url] and bool(fin) and T.webcal_t[w0] < fin[-1] and (not puts or T.webcal_t[w0] <= puts[0][1])
    R['errores_otra_vez_b'] = T.errs
    await T.cerrar()
    # (c) el servidor ya no lo tiene: lo crea otra vez con el mismo id
    T = Tel(); await T.abrir(b, UA['iphone'])
    cid, llave = await T.suscribir()
    R['c_borrado_a_mano'] = http('DELETE', f'/api/cal/{cid}', None, llave)[0]
    n0 = len(T.cal)
    await T.toque_recordar()
    await T.pg.wait_for_timeout(2500)
    R['c_pedidos'] = [(m, u.split('/api/cal/')[1]) for m, u, *_ in T.cal[n0:]]
    R['ok_c_recrea_mismo_id'] = http('GET', f'/api/cal/{cid}.ics')[0] == 200 and (cid + '?nuevo=1') in [x[1] for x in R['c_pedidos'] if x[0] == 'PUT'] \
        and all(idde(u) == cid for m, u, *_ in T.cal[n0:])
    ls = await T.ls()
    R['ok_c_misma_clave_local'] = any(cid in v and llave in v for k, v in ls.items() if k != KEY)
    R['errores_otra_vez_c'] = T.errs
    await T.cerrar()
    # (d) «Borrar todo» mientras ese revive va en camino (el PUT que va a dar 404 se retiene 4 s)
    T = Tel(); await T.abrir(b, UA['iphone'])
    cid, llave = await T.suscribir()
    http('DELETE', f'/api/cal/{cid}', None, llave)
    n0 = len(T.cal)
    T.retraso = 4
    await T.toque_recordar()
    for _ in range(25):
        if T.retenido:
            break
        await T.pg.wait_for_timeout(200)
    R['ok_d_revive_retenido'] = bool(T.retenido)
    await borrar_todo(T)
    await T.pg.wait_for_timeout(8000)
    R['d_pedidos'] = [(m, u.split('/api/cal/')[1]) for m, u, *_ in T.cal[n0:]]
    R['ok_d_nada_en_servidor'] = http('GET', f'/api/cal/{cid}.ics')[0] == 404
    ls = await T.ls()
    R['ok_d_sin_clave_local'] = not any(cid in v or llave in v for v in ls.values())
    R['errores_otra_vez_d'] = T.errs
    await T.cerrar()
    # (e) sin internet, con un cambio pendiente: avisa cal_fail
    T = Tel(); await T.abrir(b, UA['iphone'])
    cid, llave = await T.suscribir()
    T.offline = True
    await T.pg.evaluate("S.debts.find(d=>d.id==='d1').name='Tarjeta Sin Red';save()")
    await T.pg.wait_for_timeout(4000)
    await T.pg.evaluate("document.getElementById('toast').textContent=''")
    await T.toque_recordar()
    await T.pg.wait_for_timeout(1500)
    R['e_toast'] = await T.toast()
    R['ok_e_otra_vez_sin_internet_cal_fail'] = TX['cal_fail'][0] in R['e_toast']
    R['errores_otra_vez_e'] = T.errs; R['red_otra_vez_e'] = T.red
    await T.cerrar()


async def caso_cancelar_en_subida(b, R):
    """Spec 6ab.2 punto 2 (f): «Cancelar» mientras viaja el primer PUT ?nuevo=1: nada en el servidor, nada guardado, no abre webcal."""
    T = Tel(); await T.abrir(b, UA['iphone'])
    ls0 = await T.ls()
    await T.toque_recordar()
    T.retraso = 4
    await (await T.boton(TX['cal_ask_ok'][0])).click()
    for _ in range(25):
        if T.retenido:
            break
        await T.pg.wait_for_timeout(200)
    url = T.retenido or ''
    R['f_put_retenido'] = url.split('/api/cal/')[1] if url else None
    cancelar = await T.boton('Cancelar')
    R['f_cancelar_visible'] = await cancelar.count()
    await cancelar.first.click()
    await T.pg.wait_for_timeout(8000)
    cid = idde(url) if url else 'x'
    R['f_pedidos'] = [(m, u.split('/api/cal/')[1]) for m, u, *_ in T.cal]
    R['ok_f_nada_en_servidor'] = bool(url) and http('GET', f'/api/cal/{cid}.ics')[0] == 404
    ls = await T.ls()
    R['ok_f_nada_guardado'] = set(ls) == set(ls0) and not any(cid in v for v in ls.values())
    R['ok_f_no_abre_webcal'] = not T.webcal
    R['errores_cancelar_en_subida'] = T.errs
    await T.cerrar()


async def borrar_todo(T):
    await T.pg.evaluate(MAS); await T.pg.wait_for_timeout(350)
    await T.pg.locator('#sheet [data-action=reset]:visible, #view .aj-grupo [data-action=reset]:visible').first.click(); await T.pg.wait_for_timeout(400)
    await T.pg.click('#confirmYes'); await T.pg.wait_for_timeout(1500)


async def caso_borrar_todo(b, R):
    # con internet
    T = Tel(); await T.abrir(b, UA['iphone'])
    cid, llave = await T.suscribir()
    await borrar_todo(T)
    R['ok_b_borra_servidor'] = http('GET', f'/api/cal/{cid}.ics')[0] == 404
    ls = await T.ls()
    R['ok_b_borra_clave_local'] = not any(cid in v or llave in v for v in ls.values())
    R['errores_borrar'] = T.errs
    await T.cerrar()
    # sin internet: queda pendiente y se borra al volver
    T = Tel(); await T.abrir(b, UA['iphone'])
    cid, llave = await T.suscribir()
    T.offline = True
    await borrar_todo(T)
    R['ok_b_sin_internet_sigue_en_servidor'] = http('GET', f'/api/cal/{cid}.ics')[0] == 200
    T.offline = False
    await T.pg.reload(); await T.pg.wait_for_timeout(4000)
    R['b_dels_al_volver'] = [(d[0], idde(d[1])) for d in T.dels()]
    R['ok_b_al_volver_borra'] = http('GET', f'/api/cal/{cid}.ics')[0] == 404
    ls = await T.ls()
    R['ok_b_al_volver_sin_clave'] = not any(cid in v or llave in v for v in ls.values())
    R['errores_borrar_sin_internet'] = T.errs; R['red_borrar_sin_internet'] = T.red
    await T.cerrar()


async def caso_android_compu(b, R):
    for nombre, ua, init in (('android', UA['android'], []), ('compu', None, []), ('mac', UA['mac'], [MAC_INIT])):
        T = Tel(); await T.abrir(b, ua, init)
        await T.pg.evaluate("closeSheet(true);shMonth()"); await T.pg.wait_for_timeout(400)
        try:
            async with T.pg.expect_download(timeout=3000) as dl:
                await T.pg.locator('#sheet [data-action=reminders]').click()
            d = await dl.value
            txt = open(await d.path(), encoding='utf-8').read()
            nom = d.suggested_filename
        except Exception as ex:
            txt, nom = '', 'sin descarga: ' + type(ex).__name__
        await T.pg.wait_for_timeout(800)
        R[f'{nombre}_archivo'] = nom
        R[f'ok_{nombre}_archivo_como_antes'] = nom.endswith('.ics') and 'BEGIN:VCALENDAR' in txt and 'Pago del mes:' in unfold(txt)
        R[f'ok_{nombre}_sin_hoja_ni_servidor'] = not await T.visible(TX['cal_ask'][0]) and not T.cal and not T.webcal
        R[f'errores_{nombre}'] = T.errs
        await T.cerrar()


async def caso_textos(b, R):
    T = Tel(); await T.abrir(b, UA['iphone'])
    d = await T.pg.evaluate("JSON.parse(JSON.stringify({es:I18N.es,en:I18N.en}))")
    falta, distinto, exacto = [], [], []
    for k, (es, en) in list(TX.items()) + [(k, v) for k, v in TX_OPC.items() if k in d['es'] or k in d['en']]:
        for lg, v in (('es', es), ('en', en)):
            got = d[lg].get(k)
            if got is None:
                falta.append(f'{lg}.{k}')
            elif q(got) != q(v):
                distinto.append({'clave': f'{lg}.{k}', 'app': got, 'spec': v})
            elif got != v:
                exacto.append(f'{lg}.{k}')
    R['t_faltan'] = falta; R['t_distintos'] = distinto; R['t_solo_comillas_distintas'] = exacto
    R['ok_t_textos_es_en'] = not falta and not distinto
    R['ok_t_paridad'] = sorted(k for k in d['es'] if k.startswith('cal_')) == sorted(k for k in d['en'] if k.startswith('cal_'))
    R['t_cal_alerts'] = 'cal_alerts' in d['es']
    R['errores_textos'] = T.errs
    await T.cerrar()


async def caso_ingles(b, R):
    T = Tel(); await T.abrir(b, UA['iphone'], lang='en')
    await T.toque_recordar()
    R['ok_en_hoja_titulo_y_botones'] = await T.visible(TX['cal_ask_h'][1]) and await (await T.boton('Cancel')).count() >= 1 and await (await T.boton(TX['cal_ask_ok'][1])).count() == 1
    R['ok_en_hoja_texto'] = await T.visible(TX['cal_ask'][1])
    cid = ''
    if await (await T.boton(TX['cal_ask_ok'][1])).count():
        await (await T.boton(TX['cal_ask_ok'][1])).click(); await T.pg.wait_for_timeout(1500)
        cid = idde(T.puts()[0][1]) if T.puts() else ''
    L = lineas(http('GET', f'/api/cal/{cid}.ics')[2]) if cid else []
    R['ok_en_calendario'] = 'SUMMARY:Pay Tarjeta' in L and 'DESCRIPTION:' + TX['cal_desc'][1] in L and 'X-WR-CALNAME:Homecoming' in L
    R['ok_en_hint'] = q(TX['cal_on_hint'][1]) in q(await T.hint_mes())
    R['errores_ingles'] = T.errs
    await T.cerrar()


CASOS = ['servidor', 'iphone', 'mismo_calendario', 'ipad', 'sin_servidor', 'quitar', 'borrar_todo', 'en_camino', 'cambio_en_subida',
         'quitar_sin_internet', 'enlace', 'otra_vez', 'cancelar_en_subida', 'android_compu', 'textos', 'ingles']


async def principal():
    R = {'app': APPDIR, 'servidor_js': SERVIDOR}
    srv = subprocess.Popen(['node', SERVIDOR, str(PORT)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    srv.stdout.readline()
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=CHROME)
            for c in CASOS:
                if SOLO and c not in SOLO:
                    continue
                try:
                    if c == 'servidor':
                        caso_servidor(R)
                    else:
                        await globals()['caso_' + c](b, R)
                    R[f'ok_{c}_sin_excepcion'] = True
                except Exception as ex:
                    R[f'ok_{c}_sin_excepcion'] = False
                    R[f'excepcion_{c}'] = (type(ex).__name__ + ': ' + str(ex)).split('\n')[0][:300]
                    R[f'traza_{c}'] = traceback.format_exc().strip().split('\n')[-3:]
            await b.close()
    finally:
        srv.terminate()
    errs = {k: v for k, v in R.items() if k.startswith('errores_') and v}
    R['ok_cero_errores_de_consola'] = not errs
    fallan = sorted(k for k, v in R.items() if k.startswith('ok_') and v is not True)
    R['fallan'] = fallan
    print(json.dumps(R, ensure_ascii=False, indent=1))
    assert not fallan, 'fallan: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(principal())
