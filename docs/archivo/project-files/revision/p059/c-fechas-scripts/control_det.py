"""Control: el detector de desbordes tiene que fallar con un texto metido a propósito que se sale a 320 px."""
import json, sys
sys.path.insert(0, '/tmp/claude-0/p059/c')
src = open('/tmp/claude-0/p059/c/desborde.py').read(); DET = src.split('DET = r"""')[1].split('"""')[0]
from _base import *
from _comun import estado
async def main(b):
    ctx, pg, errs = await pagina(b, estado([]), W=320)
    await pg.evaluate("document.querySelector('#view h1').insertAdjacentHTML('afterend','<p style=\"white-space:nowrap\">Wednesday, September 30, 2026 — a very long line that must overflow</p>')")
    print(json.dumps(await pg.evaluate(DET), ensure_ascii=False))
correr(main)
