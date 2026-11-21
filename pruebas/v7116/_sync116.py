"""_sync116.py · dos teléfonos con el respaldo (servidor/local.mjs) para las pruebas de la v7.116 (6bu.7 punto 13, 6bu.18, 6bu.20). No es una prueba.

Lo que se usa de la app es lo de synctest.py: window.HC_RESPALDO / HC_API, shSettings();shSync(), sync-on, #syncKey, sync-saved, #syConf,
sync-confirm, sync-pair, #syncCode, shSyncJoin(), #syIn, sync-join-go, syncNow() y shared().
"""
import os, socket, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def puerto_libre():
    s = socket.socket(); s.bind(('127.0.0.1', 0)); p = s.getsockname()[1]; s.close()
    return p


class Servidor:
    """with Servidor() as api: …  (api = 'http://127.0.0.1:PUERTO')"""
    def __enter__(self):
        self.port = puerto_libre()
        self.p = subprocess.Popen(['node', os.path.join(RAIZ, 'servidor', 'local.mjs'), str(self.port)], stdout=subprocess.PIPE, text=True)
        self.p.stdout.readline()
        return f'http://127.0.0.1:{self.port}'

    def __exit__(self, *a):
        self.p.terminate()
        try:
            self.p.wait(5)
        except Exception:
            self.p.kill()


def init(api):
    return f"window.HC_RESPALDO=true;window.HC_API='{api}';"


_VIG = {}   # página → {'404': URLs de los 404 de la consola, 'v': pedidos a /api/sync/v/ («MÉTODO url»)}; lo llena tel(), lo lee sin_el_404_de_la_boveda()


def _vigilar_boveda(pg):
    d = {'404': [], 'v': []}
    pg.on('console', lambda m: d['404'].append(m.location.get('url', '')) if m.type == 'error' and '404 (Not Found)' in m.text else None)
    pg.on('request', lambda q: d['v'].append(q.method + ' ' + q.url) if '/api/sync/v/' in q.url else None)
    _VIG[pg] = d


async def tel(b, api, est=None, carpeta=None, reloj='2026-11-13T10:00:00-06:00', **k):
    ctx, pg, errs = await C.abrir(b, est, carpeta=carpeta, reloj=reloj, init=(init(api),), **k)
    _vigilar_boveda(pg)
    return ctx, pg, errs


def sin_el_404_de_la_boveda(R, *tels):
    """tels: (página, errs) de cada teléfono del caso (de tel()). Devuelve los errores de consola que cuentan.

    Spec 6j (v7.42; synctest.py): al encender el respaldo, el primer GET a /api/sync/v/<bóveda> responde 404 porque la bóveda todavía no
    existe, y Chromium lo anota como error de consola. Ese, y solo ese, se deja pasar: exactamente un 404 en todo el caso (sumando los
    teléfonos), cuya URL (msg.location['url']) tiene /api/sync/v/, es el primer pedido de ese teléfono a /api/sync/v/, es un GET, y a esa
    misma URL ese teléfono le hace PUT después (la bóveda que se crea). Cualquier otro 404 (otra bóveda, un segundo GET, otra ruta, uno en la
    carga) o cualquier otro error se queda en la lista y el caso falla."""
    todos = [x for _, e in tels for x in e]
    s404 = [x for x in todos if '404 (Not Found)' in x]
    urls = [(pg, u) for pg, _ in tels for u in _VIG[pg]['404']]
    R['info_404_de_la_boveda'] = [u.split('/api/sync')[-1][:20] for _, u in urls] if urls else len(s404)
    bueno = False
    if len(s404) == 1 and len(urls) == 1:
        pg, u = urls[0]; v = _VIG[pg]['v']
        bueno = '/api/sync/v/' in u and bool(v) and v[0] == 'GET ' + u and ('PUT ' + u) in v[1:]
    if not bueno:
        if s404:
            R['info_404_que_no_es_el_de_la_boveda'] = {'en_la_consola': len(s404), 'urls': [u for _, u in urls],
                                                       'pedidos_a_v': [x for pg, _ in tels for x in _VIG[pg]['v']][:12]}
        return todos
    return [x for x in todos if x is not s404[0]]


async def activar(pg):
    """Enciende el respaldo en este teléfono (con la clave confirmada) y devuelve el código para conectar otro."""
    await pg.evaluate("()=>{closeSheet(true);shSettings();shSync()}"); await C.esperar(pg, 400)
    await pg.click('[data-action=sync-on]'); await C.esperar(pg, 500)
    key = await pg.inner_text('#syncKey')
    await pg.click('[data-action=sync-saved]'); await C.esperar(pg, 300)
    await pg.fill('#syConf', key[-4:].lower()); await pg.click('[data-action=sync-confirm]'); await C.esperar(pg, 2500)
    if not await pg.locator('#sheet [data-action=sync-pair]').count():
        await pg.evaluate("()=>{closeSheet(true);shSettings();shSync()}"); await C.esperar(pg, 500)
    await pg.click('[data-action=sync-pair]'); await C.esperar(pg, 2500)
    code = await pg.inner_text('#syncCode')
    await pg.evaluate("()=>closeSheet(true)"); await C.esperar(pg, 300)
    return code


async def unir(pg, code):
    """Conecta este teléfono (en la bienvenida o con datos) al plan del código."""
    await pg.evaluate("()=>{closeSheet(true);shSyncJoin()}"); await C.esperar(pg, 400)
    await pg.fill('#syIn', code); await pg.click('[data-action=sync-join-go]'); await C.esperar(pg, 3500)
    if await pg.evaluate("()=>typeof askOpen==='function'&&askOpen()"):
        await pg.click('#confirmYes'); await C.esperar(pg, 2500)
    await pg.evaluate("()=>closeSheet(true)"); await C.esperar(pg, 300)
    return await pg.evaluate("()=>!!SY")


async def juntar(*pgs, ms=1800):
    """syncNow() en cada teléfono, en orden (A, B, A…)."""
    for pg in pgs:
        await pg.evaluate("()=>{try{clearTimeout(syncT)}catch(e){};return syncNow()}"); await C.esperar(pg, ms)


async def plan(pg):
    return await pg.evaluate("()=>JSON.stringify(shared())")
