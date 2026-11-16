import asyncio, os, sys
sys.path.insert(0, '/tmp/claude-0/wbeta/pruebas/v7113')
import k001_quincena as K
from _k import abrir, async_playwright, CHROME, esperar
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for hoy in ('2026-10-31','2026-11-10','2026-11-20'):
            e = K.estado_k('es', [(300000, '2026-10-30', 'casa')])
            ctx, pg, errs = await abrir(b, 440, 956, e, 'light', 'es', reloj=hoy+'T10:00:00-06:00')
            info = await pg.evaluate("""()=>{const t=document.querySelector('.tabs [data-tab=savings]');const r=t&&t.getBoundingClientRect();
              const top=r?document.elementFromPoint(r.x+r.width/2,r.y+r.height/2):null;
              const s=document.getElementById('sheet');
              return {tab:!!t, rect:r&&[r.x,r.y,r.width,r.height], top:top&&(top.id+'|'+top.className+'|'+(top.innerText||'').slice(0,80)),
                sheetOpen:!!s&&s.classList.contains('open'), sheetTxt:s&&s.classList.contains('open')?s.innerText.slice(0,300):null,
                tabs:[...document.querySelectorAll('.tabs [data-tab]')].map(x=>x.dataset.tab), body:document.body.innerText.slice(0,300)}}""")
            print(hoy, info, errs[:3])
            await ctx.close()
        await b.close()
asyncio.run(main())
