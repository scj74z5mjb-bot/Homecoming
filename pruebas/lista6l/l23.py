"""l23 · D2 (spec 6l S): «No tapa los avisos de error.»
Bienvenida a 320×568 (iPhone SE): deuda 100,000, pago 500,000 y lo que te llega 300,000 → sale el aviso «Pagás más de lo que te llega…».
«Más abajo», si se ve, no cae encima del aviso (ningún renglón del aviso queda debajo de la píldora). Lo mismo en inglés.
Desde la v7.66.2 (spec 6r.2; Wilmer, 26 oct, 09:13:09Z: «quiero que quitemos la opción de mas abajo») la píldora no sale nunca: ni en la
primera pantalla de la bienvenida (antes la guardia c06 pedía que saliera ahí, porque a 320×568 sigue más abajo) ni con el aviso. El aviso
tiene que salir igual (sin él, «no tapa» no mediría nada) y la primera pantalla tiene que seguir más abajo (control: donde antes salía).
Con la v7.66.1 falla: la píldora sale en la primera pantalla."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *

AVISOS = """()=>{const out=[];document.querySelectorAll('[role=alert],.onb-err').forEach(e=>{if(!e.textContent.trim())return;const rg=document.createRange();rg.selectNodeContents(e);
  [...rg.getClientRects()].forEach(q=>{if(q.width>0&&q.height>0)out.push([Math.round(q.top),Math.round(q.bottom),Math.round(q.left),Math.round(q.right)])});});return {texto:[...document.querySelectorAll('[role=alert],.onb-err')].map(e=>e.textContent.trim()).filter(Boolean),renglones:out}}"""


# Con la bienvenida viva (spec 6av = 6p) la página no se corre: el scroll es por dentro de .bz-calle (clase bz-apretado, cuando el texto no cabe).
# «Sigue más abajo» = lo que hace scroll (la calle, o la página si algún día vuelve a correrse) tiene más contenido que su alto.
SIGUE = """()=>{const c=document.querySelector('.bz-calle'),d=document.documentElement;
  return c?c.scrollHeight>c.clientHeight+4:d.scrollHeight>innerHeight+4;}"""


def tapa(p, renglones):
    if not p: return False
    return any(p[0] < q[1] and q[0] < p[1] and p[2] < q[3] and q[2] < p[3] for q in renglones)


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        ctx, pg, errs = await nueva(W=320, H=568, reloj='2026-10-02T10:00:00-06:00', locale='es-CR' if lang == 'es' else 'en-US')
        if lang == 'en':
            await pg.click('#langPill'); await esperar(pg, 400)
        # v7.66.2 · spec 6r.2: en la primera pantalla, aunque siga más abajo, la píldora no sale
        R[f'{lang}_primera_pantalla_pildora'] = await esperar_pildora(pg, 3000)
        # v8 · spec 6v8.1 fila 28: la primera pantalla de la bienvenida cabe entera a 320×568, así que ya no sigue más abajo (antes era el control).
        # El control pasa a la pantalla con el aviso, que sí sigue más abajo: ahí antes salía la píldora.
        R[f'info_{lang}_primera_pantalla_sigue'] = await pg.evaluate(SIGUE)
        R[f'ok_{lang}_no_sale_en_la_primera_pantalla'] = R[f'{lang}_primera_pantalla_pildora'] is None
        await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
        if await pg.locator('#onbName').count():
            await pg.click('[data-action=onb-skip]'); await esperar(pg, 350)
        for v in ('100000', '500000', '300000'):
            await pg.fill('#onbIn', v); await pg.select_option('#onbDay', '15') if await pg.locator('#onbDay').count() else None; await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
        await esperar(pg, 1800)
        R[f'ok_control_{lang}_con_el_aviso_sigue'] = await pg.evaluate(SIGUE)   # v8 fila 28: el control, aquí (ver arriba)
        a = await pg.evaluate(AVISOS); p = await pildora(pg)
        R[f'{lang}_aviso'] = a['texto']; R[f'{lang}_renglones'] = a['renglones']; R[f'{lang}_pildora'] = p
        R[f'ok_{lang}_hay_aviso'] = bool(a['renglones'])
        R[f'ok_{lang}_no_tapa_el_aviso'] = not tapa(p, a['renglones'])
        R[f'ok_{lang}_no_sale_con_el_aviso'] = p is None   # v7.66.2 · spec 6r.2
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('l23', caso)
