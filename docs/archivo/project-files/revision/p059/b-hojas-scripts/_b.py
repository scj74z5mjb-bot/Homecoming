"""_b.py · ayudas de la ronda P059 agente B (hojas, atrás, recargar, teclado). No es una prueba."""
import asyncio, json, os, sys
W = os.environ.get('WT', '/tmp/claude-0/w059b')
sys.path.insert(0, os.path.join(W, 'pruebas', 'v780'))
os.environ.setdefault('APP', os.path.join(W, 'app'))
import _v780 as V  # noqa: E402
from _v780 import est_base, grp_de, gastos_de, gasto, hacer_nueva, MAQUETA_A, esperar  # noqa: E402,F401
from playwright.async_api import async_playwright  # noqa: E402

CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')


async def navegador(p):
    return await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])


class Dedo:
    """Toques de verdad por CDP (touchstart/move/end con coordenadas de la pantalla)."""
    def __init__(self, pg):
        self.pg = pg; self.s = None

    async def _s(self):
        if not self.s:
            self.s = await self.pg.context.new_cdp_session(self.pg)
        return self.s

    async def arrastrar(self, x0, y0, x1, y1, pasos=12, pausa=16, soltar=True):
        s = await self._s()
        await s.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x0, 'y': y0}]})
        for i in range(1, pasos + 1):
            x = x0 + (x1 - x0) * i / pasos; y = y0 + (y1 - y0) * i / pasos
            await s.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x, 'y': y}]})
            await asyncio.sleep(pausa / 1000)
        if soltar:
            await s.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})

    async def tocar(self, x, y):
        s = await self._s()
        await s.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y}]})
        await s.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})


ESTADO_JS = """()=>{const sh=document.getElementById('sheet');return {abierta:sh.classList.contains('open'),full:sh.classList.contains('full'),
  n:sh.dataset.n||'',k:(typeof SHCUR!=='undefined'&&SHCUR)?SHCUR.k:null,pila:(typeof SH!=='undefined')?SH.map(x=>x.k):null,tab:typeof tab!=='undefined'?tab:null,
  h3:(document.querySelector('#sheetBody h3')||{}).textContent||'',wiz:typeof wiz!=='undefined'&&wiz?{step:wiz.step,ret:wiz.ret}:null,
  onb:typeof onb==='function'?onb():null,onbStep:typeof onbStep!=='undefined'?onbStep:null,hist:history.length,hstate:history.state,navLevels:typeof navLevels==='function'?navLevels():null,
  setScr:typeof setScr!=='undefined'?!!setScr:null,ask:document.getElementById('confirm').classList.contains('open'),theme:document.documentElement.className}}"""


async def ver(pg):
    return await pg.evaluate(ESTADO_JS)


def imprimir(nombre, d):
    print(json.dumps({'caso': nombre, **d}, ensure_ascii=False, default=str))
