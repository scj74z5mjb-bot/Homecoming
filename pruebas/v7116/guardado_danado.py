"""guardado_danado.py · spec 6cc (v7.116, con 116-Q47, 116-Q49, 116-Q52 y 116-Q53): lo guardado que no se puede leer nunca se pisa (A1 de Tiendas). Cubre 6cc.4.

Lo que se exige sale de 6cc.2 (puntos 1 a 7) y del aviso de 6cc.3, que Wil eligió (116-Q53): se exige. El segundo daño va a .danado2
(116-Q47) y se exige. Con el aviso, las demás pruebas lo cierran con «Cerrar» al abrir y al recargar (Pag.listo).
Regla 12: la escribió un agente que no escribe el arreglo. De la app solo se usa lo que ya existe en la v7.115: KEY, S, onb(), wiz,
localStorage, save(), shSettings/shSync/shSyncJoin/syncNow, closeSheet, los botones con data-action y #confirmYes.
Maqueta del arreglo y mutantes: pruebas/v7116/guardado_danado_maqueta.py (no es el arreglo; sirve para ver fallar esta prueba).

«Dañado» (6cc.2.1): lo que JSON.parse no lee; lo que no es objeto o es lista; sin debts y payments como listas; lo que hace tirar error a la
limpieza; y (116-Q49) un elemento de debts o payments que no es objeto y un fund que está y no es objeto. salary en texto NO es daño.
Reescritura (6cc.1), medida en la v7.115 y la v7.116: con el plan de la bienvenida y Armá tu plan (aguinaldo 0) las formas sin_debts,
debts_objeto, debts_texto y debts_con_null NO reescriben al abrir ni a los 10 s (solo si algo llama a save(); con la pantalla en blanco no
hay toque que lo haga). Con aguinaldo > 0 y sin aguiYear, load() llama a save(true) y las cuatro reescriben al abrir: son las «_aguinaldo».
«Ejemplo por daño» (116-Q52): hay .danado o .danado2 y la bienvenida no está terminada, calculado cada vez desde lo guardado. Que los
toques guarden o no el ejemplo en la principal con la bienvenida a la vista no se exige (no_se_pisa lo deja en info_*_hubo_un_guardado).
Límite de la medida: la envoltura que anota escrituras y el bloqueo de copia_no_se_puede solo ven Storage.prototype.setItem y removeItem.
Un arreglo que escriba con localStorage[k]=v o localStorage.k=v no queda anotado ni bloqueado (ok_*_el_bloqueo_funciono falla con ese nombre).

Casos (un JSON por caso; los ok_* tienen que ser verdaderos; un toque que no se puede hacer es un ok_*_toque falso; SOLO=caso[,caso];
un nombre de SOLO que no existe es falla, con salida distinta de 0):
  danado_se_guarda · JSON que no se lee (DANOS): .danado exacto, sin .danado2, la principal sigue igual y no se escribe, la app dibuja; igual
                     a los 10 s (reloj de Playwright adelantado); al recargar con el mismo daño no se escribe ninguna copia otra vez.
  no_se_pisa       · Tres caminos (tema; «English»; pasar la bienvenida): ninguna escritura de la principal sin copia; copia exacta después
                     del toque y al recargar. Si el toque guardó o no, solo se anota (116-Q52).
  formas_raras     · FORMAS (17): copia exacta, sin escribir la principal al abrir ni a los 10 s, la app dibuja, sin errores; tema y recarga.
  segundo_dano     · 116-Q47: (a) cadena: el plan nuevo dañado va a .danado2, un tercer daño la reemplaza, .danado nunca cambia; (b) copia
                     sembrada; (c) y (d) un daño igual a una copia no se escribe otra vez; (e) plan sano con copias viejas.
  borrar_todo      · «Borrar todo» quita .danado y .danado2 (sembradas, y hechas por la app en cadena).
  wiz_raro         · 6cc.2.4: plan sano y .wiz con forma rara: abre el plan, quita .wiz, sin errores.
  respaldo         · 6cc.2.3: servidor/local.mjs con node y window.HC_RESPALDO=true. A y B con el plan; A se daña (cortado, {} y debts en
                     texto) y se abre sin tocar (10 s, volver a la app, «online») y con el tema: A no hace NINGÚN pedido al respaldo (ni
                     baja ni sube); la bóveda (un teléfono C nuevo) y B siguen con el plan; .danado exacto en A.
  respaldo_tras_bienvenida · 6cc.2.3: daño, terminar la bienvenida (plan chico), recargar: A sigue sin pedir nada al respaldo; la bóveda y
                     B con el plan entero. Y un plan sano con solo .danado2 en el teléfono: un cambio no se sube.
  calendario       · 6cc.2.6: .cal sembrado y dato dañado (cortado y {}): ningún PUT/DELETE a /api/cal al abrir, a los 10 s, al volver, ni
                     10 s después de tocar el tema y «English».
  calendario_recarga · 116-Q52: dato dañado y .cal, tema y recargar sin terminar la bienvenida: ningún PUT al abrir, a los 10 s ni al volver.
  copia_no_se_puede· 6cc.2.7: setItem tira QuotaExceededError solo para .danado/.danado2. Tema, «English», bienvenida, 10 s y recarga: la
                     principal nunca se escribe. También con .danado sembrado y .danado2 que no se puede escribir.
  aviso            · 116-Q53: cada vez que se abre con un dato dañado (cortado, al recargar, {} y con .danado igual) sale ask con bad_data
                     exacto, «Restaurar un respaldo» (abre #restoreFile, el selector de Ajustes) y «Cerrar» (deja la bienvenida); cabe a 320;
                     bad_data exacto en inglés y paridad de claves ES/EN; no sale con un plan sano (también con copias viejas), en el
                     primer uso ni después de tocar el tema y recargar si la principal ya no está dañada.
  ctrl_sano, ctrl_forma_que_abre, ctrl_primer_uso, ctrl_borrar_todo, ctrl_wiz_sano, ctrl_respaldo · CONTROLES (pasan hoy).
  ctrl_respaldo_tras_borrar · CONTROL: con el dato dañado, unirse con la clave, «Borrar todo», unirse otra vez (sin recargar ni pasar por la
                     bienvenida) y un cambio: sí sube (6cc.2.3 y 116-Q52, «Borrar todo» quita el freno sin recargar).
  ctrl_calendario  · CONTROL: daño con .cal, terminar la bienvenida: el calendario sí sube el plan nuevo (sin el ejemplo).
  ctrl_cal_restaura· CONTROL: daño con .cal, restaurar un archivo con el plan: el calendario sube el plan restaurado (sin el ejemplo).
Contraprueba (14 nov, fuera del repo, copias en /dev/shm): la v3 se vio fallar con la v7.115 (4aacf93d) y la v7.116 (e8560588) y con 22
mutantes de la maqueta; la v4 (116-Q52) con e8560588, la maqueta y x4a, x7, x13, m11, m9, m5b, c4, c5, c6; la v4b (116-Q53) con la maqueta
entera, e8560588 en «aviso» y los mutantes del aviso a1, a2, a2b, a3 y a4. Tabla en la entrega.
App: APP=ruta a index.html (o APPDIR=carpeta, o el primer argumento; sin nada, ../../app). Servidor: SERVIDOR=ruta a local.mjs (sin nada,
APPDIR/../servidor/local.mjs). Reloj fijo: 14 nov 2026, 10:00 en Costa Rica. Solo Chromium (CHROME=ruta; por defecto chromium-1243).
"""
import asyncio, functools, json, os, socket, subprocess, sys, threading, traceback
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
_arg = sys.argv[1] if len(sys.argv) > 1 and os.path.exists(sys.argv[1]) else None
APPDIR = os.path.abspath(os.environ.get('APP') or os.environ.get('APPDIR') or _arg or os.path.join(RAIZ, 'app'))
if APPDIR.endswith('.html'):
    APPDIR = os.path.dirname(APPDIR)
SERVIDOR = os.environ.get('SERVIDOR') or os.path.join(os.path.dirname(APPDIR), 'servidor', 'local.mjs')
_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
RELOJ = '2026-11-14T10:00:00-06:00'
KEY = 'homecoming.v7.proto'
COPIA = KEY + '.danado'
COPIA2 = KEY + '.danado2'
NOMBRES = ['Tarjeta verde', 'Préstamo de la moto']   # el plan sembrado; ninguno está en sample()
# Los recordatorios del ejemplo: las líneas SUMMARY que el calendario escribe para las deudas de sample(). Se leen de la app al empezar
# (cargar_ejemplo: sample() y DEMO_EN para los nombres, I18N rem_title para la frase), en español y en inglés, y se comparan línea por línea
# (no por pedazos: «Tarjeta» está dentro de «Tarjeta verde»). Antes era una lista escrita a mano con un nombre que sample() ya no trae.
EJEMPLO = {'nombres': [], 'summary': set()}
ESPERA_MS = 10000   # «varios segundos después de abrir»: se adelanta el reloj de Playwright (dispara los setTimeout de ese lapso)

# 116-Q53: el aviso de 6cc.3 (texto bad_data; botones restore_btn y close, que ya existen).
AVISO_ES = 'No pude leer tus datos guardados. Los guardé aparte para no perderlos. Si tenés un respaldo, restauralo.'
AVISO_EN = "I couldn't read your saved data. I saved it separately so it isn't lost. If you have a backup, restore it."

# JSON que no se lee (6cc.2.1, primera parte). T = el texto del plan sano.
DANOS = {
    'cortado_mitad': lambda T: T[:len(T) // 2],
    'cortado_al_final': lambda T: T[:-1],
    'basura_inicio': lambda T: '#' + T,
    'basura_final': lambda T: T + '\u0000\u0000',
}

_QUITAR = object()


def _con(T, **c):
    o = json.loads(T)
    for k, v in c.items():
        if v is _QUITAR:
            o.pop(k, None)
        else:
            o[k] = v
    return json.dumps(o, ensure_ascii=False)


def _agui(T):
    """El plan con aguinaldo > 0 y sin aguiYear: load() de la v7.115 llama a save(true) al abrir (R2-08)."""
    return _con(T, aguinaldo=100000, aguiYear=_QUITAR)


_D = lambda T: json.loads(T)['debts']
# JSON que se lee con forma rara: (texto, regla de 6cc.2.1). Todas dejan la pantalla en blanco en la v7.115 y la v7.116.
FORMAS = {
    'null': (lambda T: 'null', '6cc.2.1: no es un objeto'),
    'lista_vacia': (lambda T: '[]', '6cc.2.1: es lista'),
    'texto': (lambda T: '"hola"', '6cc.2.1: no es un objeto'),
    'numero': (lambda T: '42', '6cc.2.1: no es un objeto'),
    'objeto_vacio': (lambda T: '{}', '6cc.2.1: sin debts ni payments como listas'),
    'sin_debts': (lambda T: _con(T, debts=_QUITAR), '6cc.2.1: sin debts como lista'),
    'debts_objeto': (lambda T: _con(T, debts={'d1': _D(T)[0]}), '6cc.2.1: debts no es lista'),
    'debts_texto': (lambda T: _con(T, debts='dos deudas'), '6cc.2.1: debts no es lista'),
    'payments_numero': (lambda T: _con(T, payments=5), '6cc.2.1: payments no es lista'),
    'debts_con_null': (lambda T: _con(T, debts=[None] + _D(T)[1:]), '6cc.2.1 (116-Q49): elemento de debts que no es objeto'),
    'debts_con_numero': (lambda T: _con(T, debts=[5] + _D(T)[1:]), '6cc.2.1 (116-Q49): elemento de debts que no es objeto'),
    'payments_con_null': (lambda T: _con(T, payments=[None] + json.loads(T)['payments']), '6cc.2.1 (116-Q49): elemento de payments que no es objeto'),
    'fund_null': (lambda T: _con(T, fund=None), '6cc.2.1 (116-Q49): fund que está y no es objeto'),
    'sin_debts_aguinaldo': (lambda T: _con(_agui(T), debts=_QUITAR), '6cc.2.1: sin debts · reescribe al abrir en la v7.115 (aguinaldo sin año)'),
    'debts_objeto_aguinaldo': (lambda T: _con(_agui(T), debts={'d1': _D(T)[0]}), '6cc.2.1: debts no es lista · reescribe al abrir en la v7.115'),
    'debts_texto_aguinaldo': (lambda T: _con(_agui(T), debts='dos deudas'), '6cc.2.1: debts no es lista · reescribe al abrir en la v7.115'),
    'debts_con_null_aguinaldo': (lambda T: _con(_agui(T), debts=[None] + _D(T)[1:]), '6cc.2.1 (116-Q49) · reescribe al abrir en la v7.115'),
}

# .wiz con forma rara (6cc.2.4: se ignora y se quita, como wizOpen con Array.isArray(wiz.debts)).
WIZ_RAROS = {'lista': '[]', 'numero': '7', 'texto': '"x"', 'objeto_vacio': '{}', 'debts_numero': '{"debts":7}', 'debts_texto': '{"debts":"x"}'}

# .cal sembrado: una suscripción de calendario cualquiera (como el script de la revisión); /api/cal se responde desde la prueba.
CAL = json.dumps({'id': 'a' * 32, 'k': 'b' * 64, 'last': 'viejo'})


class _H(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


_SRV = {}


def base_de(carpeta):
    if carpeta not in _SRV:
        srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(_H, directory=carpeta))
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        _SRV[carpeta] = f'http://127.0.0.1:{srv.server_address[1]}'
    return _SRV[carpeta]


_NODE = {}


def api():
    """El servidor del respaldo (servidor/local.mjs), uno por corrida, en un puerto libre."""
    if 'api' not in _NODE:
        if not os.path.exists(SERVIDOR):
            raise RuntimeError('no está el servidor del respaldo: ' + SERVIDOR)
        s = socket.socket(); s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]; s.close()
        pr = subprocess.Popen(['node', SERVIDOR, str(port)], stdout=subprocess.PIPE, text=True)
        linea = pr.stdout.readline()
        if 'listo' not in linea:
            pr.terminate()
            raise RuntimeError('el servidor del respaldo no arrancó: ' + linea[:120])
        _NODE['pr'], _NODE['api'] = pr, f'http://127.0.0.1:{port}'
    return _NODE['api']


# Envoltura de localStorage (solo en index.html, no al sembrar). Cada setItem/removeItem de la clave principal va a __gdLog con dos datos
# medidos ANTES de escribir: si la clave tenía el texto dañado y si alguna copia (.danado o .danado2) ya lo tenía. Cada setItem de una copia
# va a __gdCop. El texto dañado viene del sembrado o, si se daña después de abrir, de sessionStorage['__gdD'].
ENVOLTURA = """(() => {const KEY=%s, D0=%s; const P=Storage.prototype, oS=P.setItem, oR=P.removeItem, oG=P.getItem;
 const dan=()=>{try{const s=oG.call(sessionStorage,'__gdD');return s!==null?s:D0;}catch(e){return D0;}};
 const app=()=>/index\\.html$/.test(location.pathname);
 const log=(op,k,v)=>{try{if(!app())return;const D=dan();
   const prev=oG.call(localStorage,KEY), c1=oG.call(localStorage,KEY+'.danado'), c2=oG.call(localStorage,KEY+'.danado2');
   window.__gdLog&&window.__gdLog({op,k,prev_danado:D!==null&&prev===D,copia_ok:D!==null&&(c1===D||c2===D),len:v==null?null:String(v).length});}catch(e){}};
 P.setItem=function(k,v){if(this===localStorage&&k===KEY)log('set',k,v);
   if(this===localStorage&&(k===KEY+'.danado'||k===KEY+'.danado2')&&app())try{window.__gdCop&&window.__gdCop({k,len:String(v).length})}catch(e){}
   return oS.call(this,k,v);};
 P.removeItem=function(k){if(this===localStorage&&k===KEY)log('remove',k,null);return oR.call(this,k);};
})();"""

# 6cc.2.7: la copia no se puede escribir. setItem tira QuotaExceededError solo para las claves de copia que se pidan (solo en index.html).
BLOQUEO = """(() => {const K=%s; const P=Storage.prototype, o=P.setItem;
 P.setItem=function(k,v){if(this===localStorage&&K.includes(k)&&/index\\.html$/.test(location.pathname))throw new DOMException('lleno','QuotaExceededError');
   return o.call(this,k,v);};})();"""


def _ics_esc(s):
    return s.replace('\\', '\\\\').replace(';', '\\;').replace(',', '\\,')


async def cargar_ejemplo(b):
    """Lee de la app los nombres de las deudas de sample() (en español y, con DEMO_EN, en inglés) y la frase rem_title de cada idioma; arma
    las líneas SUMMARY que el calendario escribiría para el ejemplo. Falla si no hay ninguna o si un nombre del plan sembrado es del ejemplo."""
    ctx = await b.new_context(service_workers='block', timezone_id='America/Costa_Rica', locale='es-CR')
    pg = await ctx.new_page()
    await pg.clock.install(time=RELOJ)
    base = base_de(APPDIR)
    await pg.goto(base + '/manifest.webmanifest', timeout=90000)
    await pg.evaluate("()=>localStorage.clear()")
    await pg.goto(base + '/index.html', wait_until='domcontentloaded', timeout=90000)
    await pg.wait_for_function("()=>typeof sample==='function'&&typeof I18N==='object'", timeout=90000)
    r = await pg.evaluate("""()=>{const es=sample().debts.map(d=>d.name),en=es.map(n=>typeof DEMO_EN==='object'&&DEMO_EN[n]||n);
      return {es,en,tit:{es:I18N.es.rem_title,en:I18N.en.rem_title}}}""")
    await ctx.close()
    EJEMPLO['nombres'] = sorted(set(r['es'] + r['en']))
    EJEMPLO['summary'] = {'SUMMARY:' + _ics_esc(r['tit'][l].replace('{name}', n)) for l in ('es', 'en') for n in r[l]}
    assert EJEMPLO['summary'], 'sample() sin deudas: el detector del ejemplo no tendría con qué comparar'
    assert not set(NOMBRES) & set(EJEMPLO['nombres']), 'un nombre del plan sembrado está en sample()'
    return EJEMPLO


def ejemplo_en(cuerpo):
    """Las líneas SUMMARY del .ics subido que son recordatorios de una deuda del ejemplo (línea entera, con los renglones doblados unidos)."""
    lineas = (cuerpo or '').replace('\r\n ', '').split('\r\n')
    return [l[len('SUMMARY:'):] for l in lineas if l in EJEMPLO['summary']]


class Pag:
    def __init__(s, cerrar_aviso=True):
        s.ctx = s.pg = None
        s.cerrar_aviso = cerrar_aviso
        s.errs, s.log, s.cop, s.pedidos, s.cal, s.avisos = [], [], [], [], [], []

    async def abrir(s, b, guardado=None, danado=None, W=390, H=844, respaldo=None, bloquear=None):
        """Siembra localStorage (dict clave → texto) en el mismo origen y abre la app con el reloj fijo. respaldo = URL del servidor;
        bloquear = claves de copia cuyo setItem tira QuotaExceededError."""
        s.ctx = await b.new_context(viewport={'width': W, 'height': H}, service_workers='block', timezone_id='America/Costa_Rica',
                                    locale='es-CR', reduced_motion='reduce')
        await s.ctx.expose_function('__gdLog', lambda o: s.log.append(o))
        await s.ctx.expose_function('__gdCop', lambda o: s.cop.append(o))
        await s.ctx.add_init_script(ENVOLTURA % (json.dumps(KEY), json.dumps(danado)))
        if bloquear:
            await s.ctx.add_init_script(BLOQUEO % json.dumps(list(bloquear)))
        if respaldo:
            await s.ctx.add_init_script(f"window.HC_RESPALDO=true;window.HC_API={json.dumps(respaldo)}")

        async def cal(route):   # /api/cal se responde aquí (sin servidor) y se anota
            q = route.request
            cuerpo = q.post_data or ''
            s.cal.append({'m': q.method, 'resumen': [l for l in cuerpo.split('\r\n') if l.startswith('SUMMARY:')][:6],
                          'ejemplo': ejemplo_en(cuerpo)})
            await route.fulfill(status=200, body='')
        await s.ctx.route('**/api/cal/**', cal)
        s.pg = await s.ctx.new_page()
        s.pg.on('pageerror', lambda e: s.errs.append('pageerror: ' + str(e)[:200]))
        s.pg.on('console', lambda m: s.errs.append('console: ' + m.text[:200])
                if m.type == 'error' and not (m.location or {}).get('url', '').endswith('favicon.ico') else None)
        if respaldo:
            s.pg.on('request', lambda q: s.pedidos.append([q.method, q.url.replace(respaldo, '')])
                    if q.url.startswith(respaldo + '/api/sync') else None)
        await s.pg.clock.install(time=RELOJ)
        base = base_de(APPDIR)
        if guardado:
            await s.pg.goto(base + '/manifest.webmanifest', timeout=90000)
            await s.pg.evaluate("o=>{localStorage.clear();for(const k in o)localStorage.setItem(k,o[k])}", guardado)
        await s.pg.goto(base + '/index.html', wait_until='domcontentloaded', timeout=90000)   # la app pesa ~5 MB: con la máquina cargada, 30 s no alcanzan
        await s.listo()

    async def listo(s, ms=700):
        await s.pg.wait_for_function("()=>typeof KEY==='string'&&typeof S!=='undefined'&&document.readyState==='complete'", timeout=90000)
        await s.pg.wait_for_timeout(ms)
        if s.cerrar_aviso and await s.aviso_abierto():   # el aviso de 116-Q53 tapa la bienvenida: se cierra como lo haría la persona
            s.avisos.append(len(s.avisos) + 1)
            await s.pg.click('#confirmNo', timeout=8000)
            await s.pg.wait_for_timeout(400)

    async def aviso_abierto(s):
        """La confirmación está abierta y dice bad_data (en el idioma de la app)."""
        return await s.pg.evaluate("""()=>{const c=document.getElementById('confirm'),x=document.getElementById('confirmText');
          let b=null;try{b=I18N[S.lang].bad_data}catch(e){}
          return !!c&&c.classList.contains('open')&&!!x&&!!b&&x.textContent===b}""")

    async def pasa_el_tiempo(s, ms=ESPERA_MS):
        """Varios segundos sin tocar nada: el reloj de Playwright se adelanta (corren los setTimeout de ese lapso) y se espera un poco de verdad."""
        await s.pg.clock.run_for(ms)
        await s.pg.wait_for_timeout(400)

    async def volver(s):
        """Volver a la app y volver a tener internet (los dos disparan syncNow y calResume)."""
        await s.pg.evaluate("()=>{document.dispatchEvent(new Event('visibilitychange'));window.dispatchEvent(new Event('online'))}")
        await s.pg.wait_for_timeout(2500)

    async def recargar(s):
        await s.pg.reload(wait_until='domcontentloaded', timeout=90000)
        await s.listo()

    async def ls(s, k):
        return await s.pg.evaluate("k=>localStorage.getItem(k)", k)

    async def claves_con(s, valor):
        return await s.pg.evaluate("v=>{const o=[];for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(localStorage.getItem(k)===v)o.push(k)}return o}", valor)

    async def dibuja(s):
        """La app dibujó algo: #view con contenido y texto visible más allá del encabezado (la pantalla en blanco solo dice «homecoming»)."""
        return await s.pg.evaluate("()=>{const v=document.getElementById('view');return !!v&&v.children.length>0&&(v.innerText||'').trim().length>20}")

    async def estado(s):
        return await s.pg.evaluate("""()=>{let w=null;try{w=typeof wiz==='undefined'?null:!!wiz}catch(e){}
          let o=null,d=null;try{o=typeof onb==='function'?onb():null}catch(e){o='error: '+e.message}
          try{d=(S&&Array.isArray(S.debts))?S.debts.map(x=>x&&x.name):null}catch(e){}
          return {onb:o,deudas:d,wiz:w}}""")

    async def toque(s, accion, ms=650, nth=0):
        donde = await s.pg.evaluate("()=>{const sh=document.getElementById('sheet');return sh&&sh.classList.contains('open')?'#sheet ':''}")
        await s.pg.locator(f'{donde}[data-action="{accion}"]:visible').nth(nth).click(timeout=8000)
        await s.pg.wait_for_timeout(ms)

    async def guardar(s):
        """Un guardado: en la bienvenida, el toque del tema; en Hoy (donde el tema vive en Ajustes) se llama a save(), como cualquier cambio."""
        bt = s.pg.locator('header [data-action=theme]:visible')
        if await bt.count():
            await bt.first.click(); await s.pg.wait_for_timeout(650); return 'tema'
        await s.pg.evaluate("()=>save()"); await s.pg.wait_for_timeout(300); return 'save()'

    async def ingles(s):
        await s.pg.click('[data-action=onb-lang][data-l=en]', timeout=8000)
        await s.pg.wait_for_timeout(500)
        return await s.pg.evaluate("()=>S.lang") == 'en'

    async def sin_recorrido(s):
        for _ in range(10):
            bt = s.pg.locator('#tour [data-action=tour-next]:visible')
            if not await bt.count():
                break
            await bt.first.click()
            await s.pg.wait_for_timeout(450)

    async def bienvenida(s):
        """La bienvenida entera con toques: nombre, lo que debés, lo que pagás, salario y día, horas, terminar."""
        p = s.pg
        await s.toque('onb-next'); await p.fill('#onbName', 'Ana'); await s.toque('onb-next')
        await p.fill('#onbIn', '850000'); await s.toque('onb-next')
        await p.fill('#onbIn', '60000'); await s.toque('onb-next')
        await p.fill('#onbIn', '700000')
        if await p.evaluate("()=>document.querySelector('#onbDay').tagName==='SELECT'"):
            await p.select_option('#onbDay', '15')
        else:
            await p.fill('#onbDay', '15')
        await s.toque('onb-next')
        await s.toque('onb-hw', nth=1); await s.toque('onb-next')
        if await p.locator('#view [data-action=th-sig]:visible').count():
            await s.toque('th-sig')
        await s.toque('onb-finish', ms=1500); await s.sin_recorrido()
        return await s.pg.evaluate("()=>S.onboarded===true")

    async def armar_plan(s):
        """Armá tu plan con toques: las dos deudas de NOMBRES (tarjeta y préstamo), ₡20,000 de más, ahorro 0."""
        p = s.pg
        await s.toque('wiz-open', ms=900); await s.toque('wiz-next')
        filas = ((NOMBRES[0], '300000', '36', '15000', '20', 0, False), (NOMBRES[1], '500000', '18', '40000', '25', 1, True))
        for nombre, saldo, tasa, mn, dia, tipo, ultimo in filas:
            await s.toque('wiz-type', ms=300, nth=tipo)
            await p.fill('#wName', nombre); await p.fill('#wBal', saldo); await p.fill('#wApr', tasa); await p.fill('#wMin', mn)
            if await p.evaluate("()=>document.querySelector('#wDue').tagName==='SELECT'"):
                await p.select_option('#wDue', dia)
            else:
                await p.fill('#wDue', dia)
            await s.toque('wiz-next' if ultimo else 'wiz-add', ms=700)
        await p.fill('#wBudget', '20000'); await s.toque('wiz-next'); await p.fill('#wFund', '0'); await s.toque('wiz-next')
        await s.toque('wiz-choose', ms=900); await s.toque('wiz-finish', ms=1500); await s.sin_recorrido()

    async def borrar_todo(s):
        """Ajustes › «Más ›» › «Borrar todo» › confirmar, con toques. Devuelve True si se pudo confirmar."""
        p = s.pg
        await p.evaluate("()=>{if(typeof closeSheet==='function')closeSheet(true)}"); await p.wait_for_timeout(400)
        await s.sin_recorrido()
        await p.click('header [data-action=settings]', timeout=8000); await p.wait_for_timeout(650)
        datos = p.locator('#view .aj-grupo[data-g=datos] .aj-cab.reac-ir')
        if await datos.count() and await datos.is_visible():
            await datos.click(); await p.wait_for_timeout(400)
            await p.click('#sheet [data-action=reset]', timeout=8000)
        elif await p.locator('#view [data-action=reset]').count():
            cab = await p.evaluate("()=>{const b=document.querySelector('#view [data-action=reset]'),c=b&&b.closest('.aj-cuerpo');return c&&c.hidden?'#'+c.id.replace('ajCuerpo-','ajCab-'):null}")
            if cab:
                await p.click(cab); await p.wait_for_timeout(200)
            await p.click('#view [data-action=reset]', timeout=8000)
        else:
            await p.click('#view [data-action=more], #sheet [data-action=more]', timeout=8000); await p.wait_for_timeout(500)
            await p.click('#sheet [data-action=reset]', timeout=8000)
        await p.wait_for_timeout(500)
        si = p.locator('#confirmYes')
        ok = bool(await si.count()) and await si.is_visible()
        if ok:
            await si.click(); await p.wait_for_timeout(700)
        return ok

    async def cerrar(s):
        await s.ctx.close()


async def intento(R, clave, coro):
    """Un toque o una serie de toques: si no se puede hacer, el caso falla (ok_<clave>_toque falso) y se anota por qué."""
    try:
        v = await coro
        R[f'ok_{clave}_toque'] = v is not False
        if v is False:
            R[f'info_{clave}_toque'] = 'no se pudo (devolvió False)'
        return v is not False
    except Exception as ex:
        R[f'ok_{clave}_toque'] = False
        R[f'info_{clave}_toque'] = 'no se pudo: ' + (str(ex).splitlines() or [''])[0][:160]
        return False


_SANO = {}


async def sano(b):
    """El plan sano, hecho por la app con toques (bienvenida + Armá tu plan). Una vez por corrida. Devuelve el localStorage entero."""
    if 'ls' not in _SANO:
        P = Pag()
        await P.abrir(b)
        await P.bienvenida()
        await P.armar_plan()
        await P.recargar()
        st = await P.estado()
        ls = await P.pg.evaluate("()=>{const o={};for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);o[k]=localStorage.getItem(k)}return o}")
        errs = list(P.errs)
        await P.cerrar()
        assert st['onb'] is False and all(n in (st['deudas'] or []) for n in NOMBRES), f'no se pudo sembrar el plan: {st}'
        assert KEY in ls, 'el plan sembrado no quedó guardado'
        # un plan sano no deja copias; si la app las deja (un arreglo que copia siempre), no se siembran y ctrl_sano lo cuenta como falla
        _SANO['copia_al_sembrar'] = (ls.pop(COPIA, None) is not None) | (ls.pop(COPIA2, None) is not None)
        assert not errs, f'errores al sembrar: {errs}'
        o = json.loads(ls[KEY])
        assert isinstance(o.get('debts'), list) and isinstance(o.get('payments'), list) and isinstance(o.get('fund'), dict), 'el plan sembrado no tiene la forma esperada'
        _SANO['ls'] = ls
    return dict(_SANO['ls'])


def con(ls, **cambios):
    o = dict(ls)
    for k, v in cambios.items():
        o[{'principal': KEY, 'copia': COPIA, 'copia2': COPIA2, 'wiz': KEY + '.wiz', 'cal': KEY + '.cal'}[k]] = v
    return o


def sin_copia_al_pisar(log):
    """Las escrituras de la clave principal hechas mientras tenía el texto dañado y ninguna copia lo tenía (tienen que ser 0)."""
    return [e for e in log if e.get('prev_danado') and not e.get('copia_ok')]


def tiene_el_plan(st):
    return st['onb'] is False and all(n in (st['deudas'] or []) for n in NOMBRES)


def tiene(st, nombres):
    return all(n in (st['deudas'] or []) for n in nombres)


async def abrir_danado(b, R, tag, guardado, D, **kw):
    """Abre con el dato dañado D sin tocar nada y mide al cargar y a los ESPERA_MS. Devuelve la página abierta."""
    P = Pag()
    await P.abrir(b, guardado, danado=D, **kw)
    cop = await P.ls(COPIA)
    R[f'info_{tag}'] = {'largo_danado': len(D), 'largo_copia': None if cop is None else len(cop), 'escrituras_al_cargar': len(P.log),
                        'estado': await P.estado()}
    R[f'ok_{tag}_copia_exacta'] = cop == D
    R[f'ok_{tag}_sin_segunda_copia'] = await P.ls(COPIA2) is None
    R[f'ok_{tag}_al_cargar_no_se_escribe_la_principal'] = not P.log and await P.ls(KEY) == D
    R[f'ok_{tag}_dibuja'] = await P.dibuja()
    await P.pasa_el_tiempo()
    R[f'ok_{tag}_a_los_10_s_no_se_escribio_la_principal'] = not P.log and await P.ls(KEY) == D
    R[f'ok_{tag}_a_los_10_s_copia_exacta'] = await P.ls(COPIA) == D
    R[f'ok_{tag}_a_los_10_s_dibuja'] = await P.dibuja()
    if P.log:
        R[f'info_{tag}_escrituras'] = P.log[:8]
    return P


# ---------------------------------------------------------------- casos del arreglo
async def danado_se_guarda(b):
    R = {}
    L = await sano(b)
    for nombre, f in DANOS.items():
        D = f(L[KEY])
        P = await abrir_danado(b, R, nombre, con(L, principal=D), D)
        n = len(P.cop)
        await P.recargar()   # el mismo daño otra vez: es igual a .danado, no se escribe ninguna copia (6cc.2.2)
        R[f'ok_{nombre}_al_recargar_no_se_escribe_otra_copia'] = len(P.cop) == n and await P.ls(COPIA2) is None
        R[f'ok_{nombre}_al_recargar_copia_exacta'] = await P.ls(COPIA) == D
        R[f'errores_{nombre}'] = list(P.errs)
        await P.cerrar()
    return R


CAMINOS = [('cortado_mitad', 'tema'), ('cortado_mitad', 'idioma'), ('cortado_mitad', 'bienvenida'), ('basura_inicio', 'tema')]


async def no_se_pisa(b):
    R = {}
    L = await sano(b)
    for dano, camino in CAMINOS:
        tag = f'{dano}_{camino}'
        D = DANOS[dano](L[KEY])
        P = Pag()
        await P.abrir(b, con(L, principal=D), danado=D)
        R[f'ok_{tag}_al_cargar_no_se_escribe_la_principal'] = not P.log and await P.ls(KEY) == D
        if camino == 'tema':
            await intento(R, tag, P.toque('theme'))  # en la bienvenida el tema está a la vista
        elif camino == 'idioma':
            await intento(R, tag, P.ingles())
        else:
            await intento(R, tag, P.bienvenida())
        await P.pasa_el_tiempo()
        R[f'info_{tag}_escrituras'] = P.log[:12]
        R[f'info_{tag}_hubo_un_guardado'] = len(P.log) > 0   # 116-Q52: guardar o no el ejemplo con la bienvenida a la vista no está pedido
        R[f'ok_{tag}_nunca_se_pisa_sin_copia'] = not sin_copia_al_pisar(P.log)
        R[f'ok_{tag}_copia_exacta_despues_del_toque'] = await P.ls(COPIA) == D
        await P.recargar()
        R[f'ok_{tag}_copia_exacta_al_recargar'] = await P.ls(COPIA) == D
        R[f'ok_{tag}_dibuja_al_recargar'] = await P.dibuja()
        st = await P.estado()
        R[f'info_{tag}_al_recargar'] = st
        if camino == 'bienvenida':
            R[f'ok_{tag}_la_bienvenida_queda_terminada'] = st['onb'] is False
        R[f'errores_{tag}'] = list(P.errs)
        await P.cerrar()
    return R


async def formas_raras(b):
    R = {}
    L = await sano(b)
    for nombre, (f, regla) in FORMAS.items():
        D = f(L[KEY])
        R[f'info_{nombre}_regla'] = regla
        P = await abrir_danado(b, R, nombre, con(L, principal=D), D)
        await intento(R, nombre, P.toque('theme'))
        R[f'ok_{nombre}_nunca_se_pisa_sin_copia'] = not sin_copia_al_pisar(P.log)
        await P.recargar()
        R[f'ok_{nombre}_copia_exacta_al_recargar'] = await P.ls(COPIA) == D
        R[f'ok_{nombre}_dibuja_al_recargar'] = await P.dibuja()
        R[f'errores_{nombre}'] = list(P.errs)
        await P.cerrar()
    return R


async def segundo_dano(b):
    """116-Q47: .danado = el primer daño, nunca se pisa; .danado2 = el más reciente; un texto igual a una copia no se escribe otra vez."""
    R = {}
    L = await sano(b)
    D1 = DANOS['cortado_mitad'](L[KEY])
    D2 = DANOS['basura_inicio'](L[KEY])
    assert D1 != D2
    # (a) cadena con la app: daño 1 → copia; bienvenida (plan nuevo); el plan nuevo se daña (daño 2) → .danado2; tercer daño → reemplaza .danado2
    P = Pag()
    await P.abrir(b, con(L, principal=D1), danado=D1)
    R['ok_a_pre_la_app_guardo_la_primera_copia'] = await P.ls(COPIA) == D1
    await intento(R, 'a_bienvenida', P.bienvenida())
    nuevo = await P.ls(KEY) or ''
    R['ok_a_hay_plan_nuevo'] = bool(nuevo) and nuevo != D1
    D2b = DANOS['basura_inicio'](nuevo)
    await P.pg.evaluate("a=>{sessionStorage.setItem('__gdD',a[1]);localStorage.setItem(a[0],a[1])}", [KEY, D2b])
    await P.recargar()
    R['ok_a_segundo_dano_va_a_danado2'] = await P.ls(COPIA2) == D2b
    R['ok_a_segundo_dano_danado_no_cambia'] = await P.ls(COPIA) == D1
    R['ok_a_el_plan_nuevo_no_se_pierde'] = bool(await P.claves_con(D2b))
    R['ok_a_dibuja'] = await P.dibuja()
    D3 = D2b[:-3]
    await P.pg.evaluate("a=>{sessionStorage.setItem('__gdD',a[1]);localStorage.setItem(a[0],a[1])}", [KEY, D3])
    await P.recargar()
    R['ok_a_tercer_dano_reemplaza_danado2'] = await P.ls(COPIA2) == D3
    R['ok_a_tercer_dano_danado_no_cambia'] = await P.ls(COPIA) == D1
    n = len(P.cop)
    await P.recargar()
    R['ok_a_al_recargar_con_el_mismo_dano_no_se_escribe_copia'] = len(P.cop) == n
    await P.pasa_el_tiempo()
    await P.guardar()
    await P.recargar()
    R['ok_a_tras_guardar_y_recargar_danado_sigue'] = await P.ls(COPIA) == D1
    R['ok_a_tras_guardar_y_recargar_danado2_sigue'] = await P.ls(COPIA2) == D3
    R['ok_a_nunca_se_pisa_sin_copia'] = not sin_copia_al_pisar(P.log)
    R['info_a_largos'] = {'d1': len(D1), 'd2': len(D2b), 'd3': len(D3)}
    R['errores_a'] = list(P.errs)
    await P.cerrar()
    # (b) .danado sembrada con el daño 1 y la principal con el daño 2
    P = Pag()
    await P.abrir(b, con(L, principal=D2, copia=D1), danado=D2)
    R['ok_b_danado_sigue_siendo_el_primero'] = await P.ls(COPIA) == D1
    R['ok_b_el_segundo_va_a_danado2'] = await P.ls(COPIA2) == D2
    R['ok_b_al_cargar_no_se_escribe_la_principal'] = not P.log and await P.ls(KEY) == D2
    R['ok_b_dibuja'] = await P.dibuja()
    await P.pasa_el_tiempo()
    R['ok_b_a_los_10_s_no_se_escribio_la_principal'] = not P.log and await P.ls(KEY) == D2
    await P.guardar()
    await P.recargar()
    R['ok_b_tras_guardar_y_recargar_las_dos_siguen'] = await P.ls(COPIA) == D1 and await P.ls(COPIA2) == D2
    R['errores_b'] = list(P.errs)
    await P.cerrar()
    # (c) el daño es igual a .danado: no se escribe ninguna copia
    P = Pag()
    await P.abrir(b, con(L, principal=D1, copia=D1), danado=D1)
    R['ok_c_igual_a_danado_no_se_escribe_copia'] = not P.cop and await P.ls(COPIA2) is None and await P.ls(COPIA) == D1
    R['errores_c'] = list(P.errs)
    await P.cerrar()
    # (d) las dos copias están y el daño es igual a .danado: .danado2 no se toca
    P = Pag()
    await P.abrir(b, con(L, principal=D1, copia=D1, copia2=D2), danado=D1)
    R['ok_d_igual_a_danado_danado2_no_cambia'] = not P.cop and await P.ls(COPIA2) == D2 and await P.ls(COPIA) == D1
    R['errores_d'] = list(P.errs)
    await P.cerrar()
    # (d2) las dos copias están y el daño es igual a .danado2: no se escribe otra vez
    P = Pag()
    await P.abrir(b, con(L, principal=D2, copia=D1, copia2=D2), danado=D2)
    R['ok_d2_igual_a_danado2_no_se_escribe_copia'] = not P.cop and await P.ls(COPIA2) == D2 and await P.ls(COPIA) == D1
    R['errores_d2'] = list(P.errs)
    await P.cerrar()
    # (e) plan sano con las dos copias viejas: abre normal y las copias no se tocan
    P = Pag()
    await P.abrir(b, con(L, copia=D1, copia2=D2))
    st = await P.estado()
    R['info_e_sano_con_copias_viejas'] = st
    R['ok_e_sano_con_copias_viejas_abre_el_plan'] = tiene_el_plan(st)
    await P.guardar()
    await P.recargar()
    R['ok_e_las_copias_no_cambian'] = await P.ls(COPIA) == D1 and await P.ls(COPIA2) == D2
    R['errores_e'] = list(P.errs)
    await P.cerrar()
    return R


async def borrar_todo(b):
    R = {}
    L = await sano(b)
    D = DANOS['cortado_mitad'](L[KEY])
    D2 = DANOS['basura_inicio'](L[KEY])
    # (a) las dos copias sembradas, plan sano
    P = Pag()
    await P.abrir(b, con(L, copia=D, copia2=D2))
    R['ok_pre_a_las_copias_estan'] = await P.ls(COPIA) == D and await P.ls(COPIA2) == D2
    await intento(R, 'a_borrar_todo', P.borrar_todo())
    R['ok_a_borrar_todo_quita_danado'] = await P.ls(COPIA) is None
    R['ok_a_borrar_todo_quita_danado2'] = await P.ls(COPIA2) is None
    await P.recargar()
    R['ok_a_al_recargar_sigue_sin_copias'] = await P.ls(COPIA) is None and await P.ls(COPIA2) is None
    R['errores_a'] = list(P.errs)
    await P.cerrar()
    # (b) cadena: daño → copia hecha por la app → bienvenida → Borrar todo
    P = Pag()
    await P.abrir(b, con(L, principal=D), danado=D)
    await intento(R, 'b_bienvenida', P.bienvenida())
    R['ok_b_antes_la_app_guardo_la_copia'] = await P.ls(COPIA) == D
    await intento(R, 'b_borrar_todo', P.borrar_todo())
    R['ok_b_borrar_todo_quita_las_copias'] = await P.ls(COPIA) is None and await P.ls(COPIA2) is None
    await P.recargar()
    R['ok_b_al_recargar_sigue_sin_copias'] = await P.ls(COPIA) is None and await P.ls(COPIA2) is None
    R['errores_b'] = list(P.errs)
    await P.cerrar()
    return R


async def wiz_raro(b):
    R = {}
    L = await sano(b)
    for nombre, valor in WIZ_RAROS.items():
        P = Pag()
        await P.abrir(b, con(L, wiz=valor))
        st = await P.estado()
        R[f'info_{nombre}'] = {'valor': valor, 'estado': st}
        R[f'ok_{nombre}_abre_el_plan'] = tiene_el_plan(st) and await P.dibuja()
        R[f'ok_{nombre}_se_quita_el_borrador'] = await P.ls(KEY + '.wiz') is None
        g = await P.ls(KEY) or ''
        R[f'ok_{nombre}_el_plan_guardado_sigue'] = all(n in g for n in NOMBRES)
        await P.recargar()
        R[f'ok_{nombre}_al_recargar_abre_el_plan'] = tiene_el_plan(await P.estado()) and await P.dibuja()
        R[f'errores_{nombre}'] = list(P.errs)
        await P.cerrar()
    return R


# ---------------------------------------------------------------- respaldo (6cc.2.3)
async def _activar(A):
    """A activa el respaldo con toques (Ajustes › respaldo); devuelve la clave de rescate."""
    await A.pg.evaluate("()=>{closeSheet(true);shSettings();shSync()}")
    await A.pg.wait_for_timeout(300)
    await A.pg.click('[data-action=sync-on]', timeout=8000)
    await A.pg.wait_for_timeout(300)
    clave = (await A.pg.inner_text('#syncKey')).strip()
    await A.pg.click('[data-action=sync-saved]', timeout=8000)
    await A.pg.wait_for_timeout(300)
    await A.pg.fill('#syConf', clave[-4:])
    await A.pg.click('[data-action=sync-confirm]', timeout=8000)
    await A.pg.wait_for_timeout(1500)
    return clave


async def _unir(b, clave, guardado=None):
    """Un teléfono (nuevo o con guardado) se conecta con la clave de rescate. Devuelve la página."""
    X = Pag()
    await X.abrir(b, guardado, respaldo=api())
    await X.pg.evaluate("()=>{closeSheet(true);shSyncJoin()}")
    await X.pg.wait_for_timeout(300)
    await X.pg.fill('#syIn', clave)
    await X.pg.click('[data-action=sync-join-go]', timeout=8000)
    await X.pg.wait_for_timeout(2500)
    return X


async def _respaldo_previo(b, R, L, pre, con_B=True):
    """A con el plan activa el respaldo; B se conecta. Devuelve (A, B, clave); clave None si no se pudo."""
    A = Pag()
    await A.abrir(b, L, respaldo=api())
    clave = None
    try:
        clave = await _activar(A)
    except Exception as ex:
        R[f'info_{pre}activar_toque'] = 'no se pudo: ' + (str(ex).splitlines() or [''])[0][:160]
    R[f'ok_{pre}activar_toque'] = bool(clave)
    A.errs.clear()  # al activar, el GET a una bóveda que todavía no existe da 404: es lo normal (spec 6j)
    R[f'ok_{pre}previo_A_activado'] = await A.pg.evaluate("()=>!!SY&&SY.ver!=null")
    if not clave or not con_B:
        return A, None, clave
    B = None
    try:
        B = await _unir(b, clave)
        R[f'ok_{pre}conectar_B_toque'] = True
    except Exception as ex:
        R[f'ok_{pre}conectar_B_toque'] = False
        R[f'info_{pre}conectar_B_toque'] = 'no se pudo: ' + (str(ex).splitlines() or [''])[0][:160]
    R[f'ok_{pre}previo_B_con_el_plan'] = bool(B) and tiene_el_plan(await B.estado())
    return A, B, clave


async def _boveda_y_B(b, R, pre, B, clave, nombres):
    """Lo que ve un teléfono C nuevo (la bóveda) y lo que tiene B después de sincronizar."""
    C = None
    try:
        C = await _unir(b, clave)
        stc = await C.estado()
        R[f'info_{pre}boveda_vista_por_C'] = stc
        R[f'ok_{pre}boveda_tiene_el_plan'] = tiene(stc, nombres)
        R[f'errores_{pre}C'] = list(C.errs)
    except Exception as ex:
        R[f'ok_{pre}conectar_C_toque'] = False
        R[f'info_{pre}conectar_C_toque'] = 'no se pudo: ' + (str(ex).splitlines() or [''])[0][:160]
    if B:
        await B.pg.evaluate("()=>syncNow()")
        await B.pg.wait_for_timeout(2500)
        stb = await B.estado()
        R[f'info_{pre}B_despues_de_sincronizar'] = stb
        R[f'ok_{pre}B_tiene_el_plan'] = tiene(stb, nombres)
        R[f'errores_{pre}B'] = list(B.errs)
    return C


async def _danar(A, D):
    """Daña la clave principal de A con D (la clave .sync queda sana), limpia lo anotado y abre otra vez."""
    await A.pg.evaluate("a=>{sessionStorage.setItem('__gdD',a[1]);localStorage.setItem(a[0],a[1])}", [KEY, D])
    marca = len(A.log)
    A.pedidos.clear()   # lo pedido desde que se abre otra vez
    await A.recargar()
    return marca


RESPALDO_DANOS = [('cortado', lambda T: DANOS['cortado_mitad'](T)), ('objeto_vacio', lambda T: '{}'),
                  ('debts_texto', lambda T: _con(T, debts='dos deudas'))]


async def respaldo(b):
    R = {}
    L = await sano(b)
    for nombre, f in RESPALDO_DANOS:
        pre = nombre + '_'
        A, B, clave = await _respaldo_previo(b, R, L, pre)
        if not clave:
            await A.cerrar()
            continue
        D = f(L[KEY])
        marca = await _danar(A, D)
        R[f'ok_{pre}A_copia_exacta'] = await A.ls(COPIA) == D
        R[f'ok_{pre}A_al_cargar_no_se_escribe_la_principal'] = len(A.log) == marca and await A.ls(KEY) == D
        await A.pasa_el_tiempo()
        await A.volver()
        R[f'info_{pre}A_pedidos_sin_tocar'] = list(A.pedidos)
        R[f'ok_{pre}A_sin_tocar_no_pide_nada_al_respaldo'] = not A.pedidos
        R[f'ok_{pre}A_sin_tocar_no_se_escribe_la_principal'] = len(A.log) == marca and await A.ls(KEY) == D
        await intento(R, f'{pre}A_tema', A.toque('theme'))
        await A.pasa_el_tiempo(5000)
        await A.pg.wait_for_timeout(2000)
        R[f'info_{pre}A_pedidos'] = list(A.pedidos)
        R[f'ok_{pre}A_despues_del_tema_no_pide_nada'] = not A.pedidos
        R[f'ok_{pre}A_nunca_se_pisa_sin_copia'] = not sin_copia_al_pisar(A.log[marca:])
        R[f'ok_{pre}A_copia_exacta_al_final'] = await A.ls(COPIA) == D
        R[f'ok_{pre}A_dibuja'] = await A.dibuja()
        R[f'errores_{pre}A'] = list(A.errs)
        C = await _boveda_y_B(b, R, pre, B, clave, NOMBRES)
        for X in (A, B, C):
            if X:
                await X.cerrar()
    return R


async def respaldo_tras_bienvenida(b):
    R = {}
    L = await sano(b)
    # (a) daño, bienvenida (plan chico), recargar: A no pide nada; la bóveda y B con el plan entero
    pre = 'a_'
    A, B, clave = await _respaldo_previo(b, R, L, pre)
    if clave:
        D = DANOS['cortado_mitad'](L[KEY])
        await _danar(A, D)
        R['ok_a_A_copia_exacta'] = await A.ls(COPIA) == D
        await intento(R, 'a_bienvenida', A.bienvenida())
        await A.pasa_el_tiempo()
        await A.recargar()
        R['info_a_A_tras_recargar'] = await A.estado()
        R['ok_a_A_queda_con_el_plan_nuevo'] = (R['info_a_A_tras_recargar']['onb'] is False)
        await A.pasa_el_tiempo()
        await A.volver()
        await A.pg.evaluate("()=>save()"); await A.pasa_el_tiempo(5000)   # un cambio cualquiera en el plan nuevo
        R['info_a_A_pedidos'] = list(A.pedidos)
        R['ok_a_A_no_pide_nada_al_respaldo'] = not A.pedidos
        R['errores_a_A'] = list(A.errs)
        C = await _boveda_y_B(b, R, pre, B, clave, NOMBRES)
        for X in (B, C):
            if X:
                await X.cerrar()
    await A.cerrar()
    # (b) plan sano y solo .danado2 en el teléfono: un cambio no se sube (6cc.2.3, «.danado o .danado2»)
    pre = 'b_'
    A, _, clave = await _respaldo_previo(b, R, L, pre, con_B=False)
    if clave:
        await A.pg.evaluate("a=>localStorage.setItem(a[0],a[1])", [COPIA2, DANOS['basura_inicio'](L[KEY])])
        A.pedidos.clear()
        await A.recargar()
        R['ok_b_A_abre_su_plan'] = tiene_el_plan(await A.estado())
        await A.pg.evaluate("a=>{const d=S.debts.find(x=>x&&x.name===a);if(d){d.name='Tarjeta azul';save();}}", NOMBRES[0])
        await A.pasa_el_tiempo(5000)
        await A.volver()
        R['info_b_A_pedidos'] = list(A.pedidos)
        R['ok_b_A_no_pide_nada_al_respaldo'] = not A.pedidos
        R['errores_b_A'] = list(A.errs)
    await A.cerrar()
    return R


# ---------------------------------------------------------------- calendario (6cc.2.6)
async def calendario(b):
    """6cc.2.6 con 116-Q52: con el ejemplo por daño (hay copia y la bienvenida no está terminada) calSync no sube nada, tampoco después
    de los toques que guardan (tema, «English»): se mide 10 s después de cada uno."""
    R = {}
    L = await sano(b)
    for nombre, f in (('cortado', lambda T: DANOS['cortado_mitad'](T)), ('objeto_vacio', lambda T: '{}')):
        D = f(L[KEY])
        P = Pag()
        await P.abrir(b, con(L, principal=D, cal=CAL), danado=D)
        R[f'ok_{nombre}_copia_exacta'] = await P.ls(COPIA) == D
        sube = lambda: [x for x in P.cal if x['m'] not in ('GET', 'HEAD')]
        R[f'ok_{nombre}_al_abrir_no_sube_al_calendario'] = not sube()
        await P.pasa_el_tiempo()
        R[f'ok_{nombre}_a_los_10_s_no_sube_al_calendario'] = not sube()
        await P.volver()
        await P.pasa_el_tiempo()
        R[f'ok_{nombre}_al_volver_no_sube_al_calendario'] = not sube()
        await intento(R, f'{nombre}_tema', P.toque('theme'))
        await P.pasa_el_tiempo()
        R[f'ok_{nombre}_10_s_despues_del_tema_no_sube_al_calendario'] = not sube()
        await intento(R, f'{nombre}_ingles', P.ingles())
        await P.pasa_el_tiempo()
        await P.volver()
        R[f'ok_{nombre}_10_s_despues_de_english_no_sube_al_calendario'] = not sube()
        R[f'info_{nombre}_pedidos_cal'] = P.cal[:6]
        R[f'ok_{nombre}_nunca_el_ejemplo'] = not any(x['ejemplo'] for x in P.cal)
        R[f'errores_{nombre}'] = list(P.errs)
        await P.cerrar()
    return R


async def calendario_recarga(b):
    """116-Q52: dato dañado con .cal; tocar el tema (puede dejar el ejemplo en la principal) y recargar sin terminar la bienvenida. El
    freno se calcula desde lo guardado: sigue habiendo copia y la bienvenida sin terminar, así que ningún PUT al abrir, a los 10 s ni al volver."""
    R = {}
    L = await sano(b)
    D = DANOS['cortado_mitad'](L[KEY])
    P = Pag()
    await P.abrir(b, con(L, principal=D, cal=CAL), danado=D)
    sube = lambda: [x for x in P.cal if x['m'] not in ('GET', 'HEAD')]
    R['ok_copia_exacta'] = await P.ls(COPIA) == D
    await intento(R, 'tema', P.toque('theme'))
    await P.pasa_el_tiempo()
    R['ok_antes_de_recargar_no_sube'] = not sube()
    await P.recargar()
    st = await P.estado()
    R['info_al_recargar'] = st
    R['ok_sigue_en_la_bienvenida'] = st['onb'] is True
    R['ok_al_abrir_otra_vez_no_sube'] = not sube()
    await P.pasa_el_tiempo()
    R['ok_a_los_10_s_no_sube'] = not sube()
    await P.volver()
    await P.pasa_el_tiempo()
    R['ok_al_volver_no_sube'] = not sube()
    R['ok_nunca_el_ejemplo'] = not any(x['ejemplo'] for x in P.cal)
    R['ok_la_copia_sigue'] = await P.ls(COPIA) == D
    R['info_pedidos_cal'] = P.cal[:6]
    R['errores'] = list(P.errs)
    await P.cerrar()
    return R


# ---------------------------------------------------------------- la copia no se puede escribir (6cc.2.7)
async def copia_no_se_puede(b):
    R = {}
    L = await sano(b)
    D1 = DANOS['cortado_mitad'](L[KEY])
    D2 = DANOS['basura_inicio'](L[KEY])
    for nombre, guardado, D, bloq in (('primera', con(L, principal=D1), D1, [COPIA, COPIA2]),
                                      ('segunda', con(L, principal=D2, copia=D1), D2, [COPIA2])):
        P = Pag()
        await P.abrir(b, guardado, danado=D, bloquear=bloq)
        R[f'ok_{nombre}_el_bloqueo_funciono'] = await P.ls(COPIA2) is None and (await P.ls(COPIA) is None if nombre == 'primera' else await P.ls(COPIA) == D1)
        R[f'ok_{nombre}_al_cargar_no_se_escribe_la_principal'] = not P.log and await P.ls(KEY) == D
        R[f'ok_{nombre}_dibuja'] = await P.dibuja()
        await intento(R, f'{nombre}_tema', P.toque('theme'))
        await intento(R, f'{nombre}_ingles', P.ingles())
        await P.pasa_el_tiempo()
        await intento(R, f'{nombre}_bienvenida', P.bienvenida())
        await P.pasa_el_tiempo()
        R[f'info_{nombre}_escrituras'] = P.log[:8]
        R[f'ok_{nombre}_no_se_escribe_la_principal'] = not P.log and await P.ls(KEY) == D
        await P.recargar()
        R[f'ok_{nombre}_al_recargar_la_principal_sigue'] = await P.ls(KEY) == D
        R[f'ok_{nombre}_al_recargar_dibuja'] = await P.dibuja()
        R[f'errores_{nombre}'] = list(P.errs)
        await P.cerrar()
    return R


AVISO_JS = """()=>{const c=document.getElementById('confirm');if(!c||!c.classList.contains('open'))return null;const r=c.getBoundingClientRect();
 const tx=id=>(document.getElementById(id)||{}).textContent||'';
 return {texto:tx('confirmText'),si:tx('confirmYes'),no:tx('confirmNo'),izq:r.left,der:r.right,W:innerWidth}}"""


async def _aviso_sale(P, ms=5000):
    """Espera hasta ms a que se abra la confirmación; devuelve lo que muestra (o None)."""
    try:
        await P.pg.wait_for_function("()=>{const c=document.getElementById('confirm');return !!c&&c.classList.contains('open')}", timeout=ms)
    except Exception:
        return None
    await P.pg.wait_for_timeout(300)
    return await P.pg.evaluate(AVISO_JS)


async def aviso(b):
    """116-Q53 (6cc.3): el aviso con el dato dañado. Se exige."""
    R = {}
    L = await sano(b)
    D = DANOS['cortado_mitad'](L[KEY])
    dic = None
    # (a) dato dañado a 320 px: texto, botones, cabe; «Restaurar un respaldo» abre el selector de Ajustes
    P = Pag(cerrar_aviso=False)
    await P.abrir(b, con(L, principal=D), danado=D, W=320, H=640)
    a = await _aviso_sale(P)
    R['info_a_aviso'] = a
    R['ok_a_sale_con_el_dato_danado'] = a is not None
    R['ok_a_texto_exacto'] = bool(a) and a['texto'] == AVISO_ES
    R['ok_a_boton_restaurar'] = bool(a) and a['si'] == 'Restaurar un respaldo'
    R['ok_a_boton_cerrar'] = bool(a) and a['no'] == 'Cerrar'   # el texto visible; la clave no se exige (en e8560588 no hay I18N.es.close)
    R['ok_a_cabe_a_320'] = bool(a) and a['izq'] >= 0 and a['der'] <= a['W'] + 0.5
    dic = await P.pg.evaluate("""()=>{const es=I18N.es,en=I18N.en,ke=Object.keys(es),ki=Object.keys(en);
      return {es:es.bad_data,en:en.bad_data,es_restore:es.restore_btn,close_existe:'close' in es,
              solo_es:ke.filter(k=>!(k in en)).slice(0,5),solo_en:ki.filter(k=>!(k in es)).slice(0,5)}}""")
    R['info_diccionario'] = dic
    R['ok_bad_data_es_exacto'] = dic['es'] == AVISO_ES
    R['ok_bad_data_en_exacto'] = dic['en'] == AVISO_EN
    R['ok_paridad_es_en'] = not dic['solo_es'] and not dic['solo_en']
    if a:
        try:
            async with P.pg.expect_file_chooser(timeout=5000) as fc:
                await P.pg.click('#confirmYes', timeout=8000)
            el = (await fc.value).element
            R['ok_a_restaurar_abre_el_selector_de_ajustes'] = await el.evaluate("e=>e.id") == 'restoreFile'
        except Exception as ex:
            R['ok_a_restaurar_abre_el_selector_de_ajustes'] = False
            R['info_a_restaurar'] = 'no se abrió el selector: ' + (str(ex).splitlines() or [''])[0][:160]
    else:
        R['ok_a_restaurar_abre_el_selector_de_ajustes'] = False
    # cada vez: al recargar con el mismo daño sale otra vez; «Cerrar» deja la bienvenida
    await P.recargar()
    a2 = await _aviso_sale(P)
    R['ok_a_al_recargar_sale_otra_vez'] = bool(a2) and a2['texto'] == AVISO_ES
    if a2:
        await intento(R, 'a_cerrar', P.pg.click('#confirmNo', timeout=8000))
        await P.pg.wait_for_timeout(600)
    st = await P.estado()
    R['ok_a_cerrar_deja_la_bienvenida'] = bool(a2) and not await P.pg.evaluate("()=>askOpen()") and st['onb'] is True and await P.dibuja()
    R['ok_a_cerrar_no_toca_lo_guardado'] = await P.ls(KEY) == D and await P.ls(COPIA) == D
    R['errores_a'] = list(P.errs)
    await P.cerrar()
    # (b) forma rara {} y (c) daño igual a .danado: también sale
    for tag, g, Dx in (('b_objeto_vacio', con(L, principal='{}'), '{}'), ('c_igual_a_la_copia', con(L, principal=D, copia=D), D)):
        P = Pag(cerrar_aviso=False)
        await P.abrir(b, g, danado=Dx)
        x = await _aviso_sale(P)
        R[f'ok_{tag}_sale'] = bool(x) and x['texto'] == AVISO_ES
        R[f'errores_{tag}'] = list(P.errs)
        await P.cerrar()
    # no sale: plan sano, plan sano con copias viejas, primer uso
    for tag, g in (('sano', L), ('sano_con_copias_viejas', con(L, copia=D, copia2='{}')), ('primer_uso', None)):
        P = Pag(cerrar_aviso=False)
        await P.abrir(b, g)
        x = await _aviso_sale(P, 2500)
        await P.pasa_el_tiempo()
        R[f'ok_no_sale_{tag}'] = x is None and not await P.aviso_abierto()
        R[f'errores_{tag}'] = list(P.errs)
        await P.cerrar()
    # no sale después de tocar el tema y recargar, si la principal ya no está dañada (116-Q53)
    P = Pag(cerrar_aviso=False)
    await P.abrir(b, con(L, principal=D), danado=D)
    if await _aviso_sale(P):
        await P.pg.click('#confirmNo', timeout=8000)
        await P.pg.wait_for_timeout(500)
    await intento(R, 'd_tema', P.toque('theme'))
    await P.pasa_el_tiempo()
    sigue = await P.ls(KEY) == D
    await P.recargar()
    x = await _aviso_sale(P, 2500)
    if sigue:
        R['info_d_tema_y_recargar'] = 'la principal sigue con el dato dañado: el aviso sale bien (' + ('salió' if x else 'no salió') + ')'
        R['ok_d_si_sigue_danada_sale'] = bool(x)
    else:
        R['info_d_tema_y_recargar'] = 'la principal ya no está dañada: el aviso no tiene que salir'
        R['ok_d_tras_tema_y_recargar_no_sale'] = x is None
    R['errores_d'] = list(P.errs)
    await P.cerrar()
    return R


# ---------------------------------------------------------------- controles (pasan hoy; cada uno se vio fallar con un mutante)
async def ctrl_sano(b):
    R = {}
    L = await sano(b)
    P = Pag()
    await P.abrir(b, L)
    st = await P.estado()
    R['info_estado'] = st
    R['ok_abre_en_hoy_con_sus_deudas'] = tiene_el_plan(st)
    R['ok_dibuja'] = await P.dibuja()
    R['ok_no_crea_copia'] = await P.ls(COPIA) is None and await P.ls(COPIA2) is None
    R['ok_al_armar_el_plan_con_toques_no_se_creo_copia'] = not _SANO.get('copia_al_sembrar')
    await P.pasa_el_tiempo()
    R['ok_a_los_10_s_no_crea_copia'] = await P.ls(COPIA) is None and await P.ls(COPIA2) is None
    await P.guardar()
    await P.recargar()
    R['ok_al_recargar_igual'] = tiene_el_plan(await P.estado())
    R['ok_al_recargar_no_crea_copia'] = await P.ls(COPIA) is None and await P.ls(COPIA2) is None
    R['errores'] = list(P.errs)
    await P.cerrar()
    return R


async def ctrl_forma_que_abre(b):
    """salary en texto: hoy abre bien y 6cc.2.1 dice que no es dañado. No se copia ni se cambia de pantalla."""
    R = {}
    L = await sano(b)
    T = _con(L[KEY], salary='mucho')
    P = Pag()
    await P.abrir(b, con(L, principal=T))
    st = await P.estado()
    R['info_estado'] = st
    R['ok_abre_en_hoy_con_sus_deudas'] = tiene_el_plan(st)
    R['ok_dibuja'] = await P.dibuja()
    R['ok_no_crea_copia'] = await P.ls(COPIA) is None and await P.ls(COPIA2) is None
    await P.recargar()
    R['ok_al_recargar_igual'] = tiene_el_plan(await P.estado())
    R['ok_al_recargar_no_crea_copia'] = await P.ls(COPIA) is None and await P.ls(COPIA2) is None
    R['errores'] = list(P.errs)
    await P.cerrar()
    return R


async def ctrl_primer_uso(b):
    R = {}
    P = Pag()
    await P.abrir(b)
    st = await P.estado()
    R['ok_bienvenida'] = st['onb'] is True
    R['ok_dibuja'] = await P.dibuja()
    R['ok_no_crea_copia'] = await P.ls(COPIA) is None and await P.ls(COPIA2) is None
    await intento(R, 'tema', P.toque('theme'))
    await P.recargar()
    R['ok_tras_el_tema_no_crea_copia'] = await P.ls(COPIA) is None and await P.ls(COPIA2) is None
    R['ok_sigue_en_la_bienvenida'] = (await P.estado())['onb'] is True
    R['errores'] = list(P.errs)
    await P.cerrar()
    return R


async def ctrl_borrar_todo(b):
    R = {}
    L = await sano(b)
    P = Pag()
    await P.abrir(b, L)
    await intento(R, 'borrar_todo', P.borrar_todo())
    st = await P.estado()
    R['ok_vuelve_a_la_bienvenida'] = st['onb'] is True
    R['ok_sin_las_deudas'] = not any(n in (st['deudas'] or []) for n in NOMBRES)
    g = await P.ls(KEY)
    R['ok_lo_guardado_sin_las_deudas'] = g is None or not any(n in g for n in NOMBRES)
    await P.recargar()
    st = await P.estado()
    R['ok_al_recargar_bienvenida_sin_deudas'] = st['onb'] is True and not any(n in (st['deudas'] or []) for n in NOMBRES)
    R['errores'] = list(P.errs)
    await P.cerrar()
    return R


async def ctrl_wiz_sano(b):
    """Un borrador sano de Armá tu plan (hecho por la app con toques) se queda: al abrir, Armá tu plan sigue abierto."""
    R = {}
    L = await sano(b)
    P = Pag()
    await P.abrir(b, L)

    async def abrir_wiz():
        await P.pg.evaluate("()=>wizOpen()"); await P.pg.wait_for_timeout(900)   # con plan, «Rehacer mi plan» vive en otra pestaña
        await P.toque('wiz-next')
    await intento(R, 'armar_plan', abrir_wiz())
    w = await P.ls(KEY + '.wiz')
    await P.cerrar()
    try:
        o = json.loads(w or 'null')
        R['ok_previo_hay_borrador_sano'] = isinstance(o, dict) and isinstance(o.get('debts'), list)
    except Exception:
        R['ok_previo_hay_borrador_sano'] = False
    if not R['ok_previo_hay_borrador_sano']:
        return R
    P = Pag()
    await P.abrir(b, con(L, wiz=w))
    st = await P.estado()
    R['info_estado'] = st
    R['ok_arma_tu_plan_sigue_abierto'] = st['wiz'] is True and await P.dibuja()
    R['ok_el_borrador_se_queda'] = await P.ls(KEY + '.wiz') is not None
    await P.recargar()
    R['ok_al_recargar_sigue_abierto'] = (await P.estado())['wiz'] is True
    R['errores'] = list(P.errs)
    await P.cerrar()
    return R


async def ctrl_respaldo(b):
    """Con el plan sano y el respaldo encendido, un cambio sí sube y le llega a un teléfono nuevo (el freno de 6cc.2.3 es solo con daño)."""
    R = {}
    L = await sano(b)
    A, B, clave = await _respaldo_previo(b, R, L, '')
    if not clave:
        await A.cerrar()
        return R
    A.pedidos.clear()
    nuevo = 'Tarjeta azul'
    await A.pg.evaluate("a=>{const d=S.debts.find(x=>x&&x.name===a[0]);d.name=a[1];save();}", [NOMBRES[0], nuevo])
    await A.pasa_el_tiempo(5000)
    await A.pg.wait_for_timeout(2500)
    R['info_A_pedidos'] = list(A.pedidos)
    R['ok_A_sube_el_cambio'] = any(p[0] == 'PUT' for p in A.pedidos)
    R['errores_A'] = list(A.errs)
    C = await _boveda_y_B(b, R, '', B, clave, [nuevo, NOMBRES[1]])
    for X in (A, B, C):
        if X:
            await X.cerrar()
    return R


async def ctrl_respaldo_tras_borrar(b):
    """6cc.2.3 con 116-Q52: el respaldo vuelve a funcionar con «Borrar todo», sin recargar y sin pasar por la bienvenida. Un teléfono X
    con solo el dato dañado se une con la clave (desde la bienvenida), «Borrar todo», se une otra vez y cambia algo: sube (GET y PUT)."""
    R = {}
    L = await sano(b)
    A, _, clave = await _respaldo_previo(b, R, L, '', con_B=False)
    if not clave:
        await A.cerrar()
        return R
    D = DANOS['cortado_mitad'](L[KEY])
    X = Pag()
    await X.abrir(b, {KEY: D}, danado=D, respaldo=api())
    R['info_hay_copia'] = await X.ls(COPIA) == D   # con el arreglo, sí; en la v7.116, no (por eso no es ok_)

    async def unir():
        await X.pg.evaluate("()=>{closeSheet(true);shSyncJoin()}")
        await X.pg.wait_for_timeout(300)
        await X.pg.fill('#syIn', clave)
        await X.pg.click('[data-action=sync-join-go]', timeout=8000)
        await X.pg.wait_for_timeout(2500)
        return tiene_el_plan(await X.estado())
    await intento(R, 'unir_1', unir())
    await intento(R, 'borrar_todo', X.borrar_todo())
    R['ok_borrar_todo_quito_las_copias'] = await X.ls(COPIA) is None and await X.ls(COPIA2) is None
    await intento(R, 'unir_2', unir())
    X.pedidos.clear()
    await X.pg.evaluate("a=>{const d=S.debts.find(x=>x&&x.name===a);if(d){d.name='Tarjeta azul';save();}}", NOMBRES[0])
    await X.pasa_el_tiempo(5000)
    await X.volver()
    R['info_X_pedidos'] = list(X.pedidos)
    R['ok_X_sube_el_cambio'] = any(p[0] == 'PUT' for p in X.pedidos)
    X.errs[:] = [e for e in X.errs if '404' not in e]
    R['errores_X'] = list(X.errs)
    for P in (X, A):
        await P.cerrar()
    return R


async def ctrl_calendario(b):
    """6cc.2.6: cuando la persona termina la bienvenida, el calendario sigue como siempre con el plan nuevo."""
    R = {}
    L = await sano(b)
    D = DANOS['cortado_mitad'](L[KEY])
    P = Pag()
    await P.abrir(b, con(L, principal=D, cal=CAL), danado=D)
    P.cal.clear()
    await intento(R, 'bienvenida', P.bienvenida())
    await P.pasa_el_tiempo()
    await P.volver()
    R['info_pedidos_cal'] = P.cal[:6]
    R['ok_sube_el_plan_nuevo'] = any(x['m'] == 'PUT' for x in P.cal)
    R['ok_sin_el_ejemplo'] = not any(x['ejemplo'] for x in P.cal)
    R['errores'] = list(P.errs)
    await P.cerrar()
    return R


async def ctrl_cal_restaura(b):
    """6cc.2.6 y 116-Q52: con el dato dañado y .cal, restaurar un archivo con el plan (restoreFromFile, lo que llama el botón «Restaurar
    un respaldo», y confirmar): la app abre el plan restaurado y el calendario sube ese plan, sin el ejemplo."""
    R = {}
    L = await sano(b)
    D = DANOS['cortado_mitad'](L[KEY])
    P = Pag()
    await P.abrir(b, con(L, principal=D, cal=CAL), danado=D)
    P.cal.clear()

    async def restaurar():
        await P.pg.evaluate("t=>restoreFromFile(new File([t],'respaldo.json',{type:'application/json'}))", L[KEY])
        await P.pg.wait_for_timeout(800)
        await P.pg.click('#confirmYes', timeout=8000)
        await P.pg.wait_for_timeout(800)
        return tiene_el_plan(await P.estado())
    await intento(R, 'restaurar', restaurar())
    g = await P.ls(KEY) or ''
    R['ok_la_principal_tiene_el_plan_restaurado'] = all(n in g for n in NOMBRES)
    await P.pasa_el_tiempo()
    await P.volver()
    await P.pasa_el_tiempo()
    R['info_pedidos_cal'] = P.cal[:6]
    R['ok_sube_el_plan_restaurado'] = any(x['m'] == 'PUT' for x in P.cal)
    R['ok_sin_el_ejemplo'] = not any(x['ejemplo'] for x in P.cal)
    R['errores'] = list(P.errs)
    await P.cerrar()
    return R


CASOS = [('danado_se_guarda', danado_se_guarda), ('no_se_pisa', no_se_pisa), ('formas_raras', formas_raras), ('segundo_dano', segundo_dano),
         ('borrar_todo', borrar_todo), ('wiz_raro', wiz_raro), ('respaldo', respaldo), ('respaldo_tras_bienvenida', respaldo_tras_bienvenida),
         ('calendario', calendario), ('calendario_recarga', calendario_recarga), ('copia_no_se_puede', copia_no_se_puede), ('aviso', aviso),
         ('ctrl_sano', ctrl_sano), ('ctrl_forma_que_abre', ctrl_forma_que_abre), ('ctrl_primer_uso', ctrl_primer_uso),
         ('ctrl_borrar_todo', ctrl_borrar_todo), ('ctrl_wiz_sano', ctrl_wiz_sano), ('ctrl_respaldo', ctrl_respaldo),
         ('ctrl_respaldo_tras_borrar', ctrl_respaldo_tras_borrar), ('ctrl_calendario', ctrl_calendario), ('ctrl_cal_restaura', ctrl_cal_restaura)]


async def main():
    desconocidos = [x for x in SOLO if x not in dict(CASOS)]
    if desconocidos:
        print(json.dumps({'resumen': 'guardado_danado', 'error': 'SOLO con casos que no existen: ' + ', '.join(desconocidos),
                          'casos': [n for n, _ in CASOS]}, ensure_ascii=False))
        raise SystemExit(2)
    fallan = []
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=CHROME)
            await cargar_ejemplo(b)
            print(json.dumps({'ejemplo_de_la_app': EJEMPLO['nombres'], 'summary': sorted(EJEMPLO['summary'])}, ensure_ascii=False))
            for nombre, fn in CASOS:
                if SOLO and nombre not in SOLO:
                    continue
                try:
                    R = await fn(b)
                except Exception as ex:
                    R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:300],
                         'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'guardado_danado' in l][-3:]}
                oks = [k for k in R if k.startswith('ok_')]
                m = [k for k in oks if not R[k]] + (['excepcion'] if 'excepcion' in R else []) + \
                    (['errores de consola'] if any(R.get(k) for k in R if k.startswith('errores')) else []) + \
                    (['ningún ok_ medido'] if not oks and 'excepcion' not in R else [])
                R['_resultado'] = ('FALLA: ' + ', '.join(m)) if m else 'PASA'
                print(json.dumps({'caso': nombre, 'app': APPDIR, **R}, ensure_ascii=False, indent=1))
                sys.stdout.flush()
                if m:
                    fallan.append(nombre)
            await b.close()
    finally:
        if 'pr' in _NODE:
            _NODE['pr'].terminate()
    print(json.dumps({'resumen': 'guardado_danado', 'fallan': fallan, 'nota': 'el aviso (116-Q53) y el segundo daño (116-Q47) se exigen'},
                     ensure_ascii=False))
    assert not fallan, 'guardado_danado falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(main())
