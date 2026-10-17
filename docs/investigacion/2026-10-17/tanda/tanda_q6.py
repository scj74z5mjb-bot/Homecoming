# Tanda única, pregunta 6: la bienvenida de la Q vigente a 375 × 667, (A) con la cámara a los 0 y 12 s, (B) con «reducir movimiento» (cámara quieta y centrada).
import sys, os, asyncio, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf_comun import *
from PIL import Image
OUT = sys.argv[1]
JS = "document.body.classList.add('menos-texto');S.onboarded=false;onbStep=0;save();bzOlvida();document.getElementById('view').innerHTML='';render(true);window.scrollTo(0,0)"
async def una(b, nom, reducir, espera):
    ctx, pg = await abrir(b, 'Q', 375, 667, 'light', modo='pro', reducir=reducir)
    await pg.evaluate(JS); await pg.wait_for_timeout(espera)
    tr = await pg.evaluate("(()=>{const e=document.querySelector('#view .onb-barrio *[style*=transform], #view .onb-barrio .bz-cam')||document.querySelector('#view .onb-barrio');return e?getComputedStyle(e).transform:null})()")
    im = Image.open(io.BytesIO(await pg.screenshot())).convert('RGB'); im.save(f'{OUT}/{nom}', quality=82)
    print(nom, 'transform', tr, 'errores', pg.errs); await ctx.close()
async def main(b):
    await una(b, 'q6-A-0s.jpg', False, 2200)
    await una(b, 'q6-A-12s.jpg', False, 12000)
    await una(b, 'q6-B-quieta.jpg', True, 2200)
asyncio.run(con_navegador(main))
