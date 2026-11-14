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


async def tel(b, api, est=None, carpeta=None, reloj='2026-11-13T10:00:00-06:00', **k):
    return await C.abrir(b, est, carpeta=carpeta, reloj=reloj, init=(init(api),), **k)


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
