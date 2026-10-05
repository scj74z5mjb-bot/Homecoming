"""l23 · D2 (spec 6l S): «No tapa los avisos de error.»
Bienvenida a 320×568 (iPhone SE): deuda 100,000, pago 500,000 y lo que te llega 300,000 → sale el aviso «Pagás más de lo que te llega…».
«Más abajo», si se ve, no cae encima del aviso (ningún renglón del aviso queda debajo de la píldora). Lo mismo en inglés.
Guardia (crítica, c06; 6l A F2, «la señal "Más abajo" cuando la pantalla sigue»): en la primera pantalla de la bienvenida, que a 320×568 sigue
más abajo, la píldora sale. Sin esta guardia, una versión que quita la píldora de toda la bienvenida pasaba este caso sin mirar nada.
Si algún día esa pantalla cabe entera (no sigue), la guardia no pide nada."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *

AVISOS = """()=>{const out=[];document.querySelectorAll('[role=alert],.onb-err').forEach(e=>{if(!e.textContent.trim())return;const rg=document.createRange();rg.selectNodeContents(e);
  [...rg.getClientRects()].forEach(q=>{if(q.width>0&&q.height>0)out.push([Math.round(q.top),Math.round(q.bottom),Math.round(q.left),Math.round(q.right)])});});return {texto:[...document.querySelectorAll('[role=alert],.onb-err')].map(e=>e.textContent.trim()).filter(Boolean),renglones:out}}"""


def tapa(p, renglones):
    if not p: return False
    return any(p[0] < q[1] and q[0] < p[1] and p[2] < q[3] and q[2] < p[3] for q in renglones)


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        ctx, pg, errs = await nueva(W=320, H=568, reloj='2026-10-02T10:00:00-06:00', locale='es-CR' if lang == 'es' else 'en-US')
        if lang == 'en':
            await pg.click('#langPill'); await esperar(pg, 400)
        # guardia: en la primera pantalla, si sigue más abajo, la píldora sale
        R[f'{lang}_primera_pantalla_pildora'] = await esperar_pildora(pg, 3000)
        R[f'info_{lang}_primera_pantalla_sigue'] = await pg.evaluate("()=>document.documentElement.scrollHeight>innerHeight+4")
        R[f'ok_{lang}_sale_en_la_primera_pantalla'] = R[f'{lang}_primera_pantalla_pildora'] is not None or not R[f'info_{lang}_primera_pantalla_sigue']
        await pg.click('[data-action=onb-next]'); await esperar(pg, 350)
        if await pg.locator('#onbName').count():
            await pg.click('[data-action=onb-skip]'); await esperar(pg, 350)
        for v in ('100000', '500000', '300000'):
            await pg.fill('#onbIn', v); await pg.click('[data-action=onb-next]'); await esperar(pg, 350)
        await esperar(pg, 1800)
        a = await pg.evaluate(AVISOS); p = await pildora(pg)
        R[f'{lang}_aviso'] = a['texto']; R[f'{lang}_renglones'] = a['renglones']; R[f'{lang}_pildora'] = p
        R[f'ok_{lang}_hay_aviso'] = bool(a['renglones'])
        R[f'ok_{lang}_no_tapa_el_aviso'] = not tapa(p, a['renglones'])
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('l23', caso)
