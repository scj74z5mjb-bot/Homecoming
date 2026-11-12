"""q27 · 6m.4 e: después de deslizar una fila de la lista de Deudas, el primer toque fuera de las filas funciona.

v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» es solo la lista; ya no hay carrusel ni «Ver todas en lista» / «Ver de a una». A la lista se llega con solo abrir Deudas
(el control «la fila se abre» pide también que Deudas esté en la lista; con la v7.113 falla: abre en carrusel).

Qué mide, con EST_PAGOS, en la lista, con toques de verdad (Input.dispatchTouchEvent, pantalla táctil), a 390×844 y 320×568:
  - deslizar la primera fila a la izquierda la abre (control);
  - el primer toque en la pestaña Hoy cambia a Hoy;
  - en otra página, el primer toque en «Agregar una deuda» abre su hoja.
Con la v7.64 de 283767a falla: si el dedo se movió, el navegador no manda click, y `moved` se queda en true porque solo vuelve a false
cuando el siguiente pointerdown cae dentro de una fila; el siguiente click, en cualquier lugar, lo frena el manejador del documento.
Lo halló la revisión independiente de la v7.64 (19 oct).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import EST_PAGOS, deudas_en_lista, esperar, solo_este  # noqa: E402


async def deslizar(pg, cdp, x0, x1, y):
    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x0, 'y': y}]})
    for i in range(1, 13):
        await cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x0 + (x1 - x0) * i / 12, 'y': y}]}); await pg.wait_for_timeout(16)
    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})


async def tocar(pg, cdp, x, y):
    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y}]})
    await pg.wait_for_timeout(40)
    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})


async def abrir_fila(nueva, W, H, lang):
    ctx, pg, errs = await nueva(W=W, H=H, est=EST_PAGOS(lang=lang), touch=True, reducir=True)
    cdp = await ctx.new_cdp_session(pg)
    lista = (await deudas_en_lista(pg, lang, [d['name'] for d in EST_PAGOS()['debts'] if d['type'] != 'cuotas']))['lista']   # v7.114 · spec 6bq.5b 1
    r = await pg.evaluate("()=>{const s=document.querySelector('#view .sw-row');if(!s)return null;s.scrollIntoView({block:'center'});const b=s.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom]}")
    abierta = False
    if r:
        await esperar(pg, 300)
        await deslizar(pg, cdp, r[2] - 30, r[2] - 170, (r[1] + r[3]) / 2); await esperar(pg, 500)
        abierta = await pg.evaluate("()=>document.querySelectorAll('#view .sw-row.open').length>0")
    return ctx, pg, cdp, errs, bool(lista and abierta)


async def caso(nueva):
    R = {}
    for W, H, lang in ((390, 844, 'es'), (320, 568, 'es'), (390, 844, 'en')):
        k = f'{W}_{lang}'
        ctx, pg, cdp, errs, ok = await abrir_fila(nueva, W, H, lang)
        R[f'ok_control_{k}_tab_la_fila_se_abre'] = ok
        t = await pg.evaluate("()=>{const e=document.querySelector('.tabs [data-tab=today]');if(!e)return null;const b=e.getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2]}")
        if t:
            await tocar(pg, cdp, t[0], t[1]); await esperar(pg, 600)
        R[f'ok_{k}_primer_toque_en_hoy_cambia_de_pestana'] = bool(t) and await pg.evaluate('()=>tab') == 'today'
        R[f'errores_{k}_tab'] = errs; await ctx.close()
        ctx, pg, cdp, errs, ok = await abrir_fila(nueva, W, H, lang)
        R[f'ok_control_{k}_add_la_fila_se_abre'] = ok
        t = await pg.evaluate("()=>{const e=document.querySelector('#view .add');if(!e)return null;e.scrollIntoView({block:'center'});const b=e.getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2]}")
        if t:
            await esperar(pg, 300); t = await pg.evaluate("()=>{const b=document.querySelector('#view .add').getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2]}")
            await tocar(pg, cdp, t[0], t[1]); await esperar(pg, 700)
        R[f'ok_control_{k}_hay_agregar'] = bool(t)
        R[f'ok_{k}_primer_toque_en_agregar_abre_la_hoja'] = bool(t) and await pg.evaluate("()=>document.getElementById('sheet').classList.contains('open')")
        R[f'errores_{k}_add'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q27', caso)
