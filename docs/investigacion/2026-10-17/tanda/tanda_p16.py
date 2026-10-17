# Tanda única, pregunta P16: las cajitas de la quincena dentro de «Tu mes», (a) como la Q (papel con borde) y (b) sin esa regla (como quedan con la regla general).
import sys, os, asyncio, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf_comun import *
from PIL import Image
OUT = sys.argv[1]
QUITA = """(()=>{let n=0;for(const sh of document.styleSheets){let rs;try{rs=sh.cssRules}catch(e){continue}
for(let i=rs.length-1;i>=0;i--){const t=rs[i].cssText||'';if(t.includes('.pf-qm .e1-duo > .card')&&/background/.test(t)){sh.deleteRule(i);n++}}}return n})()"""
async def una(b, tema, quitar):
    ctx, pg = await abrir(b, 'Q', 390, 844, tema, modo='pro')
    await pg.add_style_tag(content='nav.tabs{display:none!important}'); await ir(pg, 'savings', 900)
    n = await pg.evaluate(QUITA) if quitar else 0
    await pg.wait_for_timeout(300)
    bg = await pg.evaluate("getComputedStyle(document.querySelector('#view .pf-qm .e1-duo>.card')).backgroundColor")
    r = await pg.evaluate("(()=>{const e=document.querySelector('#view .pf-qm .e1-duo');const c=e.closest('.card');const a=c.getBoundingClientRect(),q=e.getBoundingClientRect();return {y0:q.top+scrollY-60,y1:q.bottom+scrollY+70}})()")
    png = await pg.screenshot(full_page=True)
    im = Image.open(io.BytesIO(png)).convert('RGB'); im = im.crop((0, int(r['y0']*2), im.width, int(r['y1']*2)))
    nom = f"p16-{'blancas' if quitar else 'papel'}-{'dia' if tema=='light' else 'noche'}.jpg"
    im.save(f'{OUT}/{nom}', quality=82); print(nom, 'reglas quitadas', n, 'fondo', bg, im.size, 'errores', pg.errs)
    await ctx.close()
async def main(b):
    for tema in ('light', 'dark'):
        for q in (False, True): await una(b, tema, q)
asyncio.run(con_navegador(main))
