"""q11 · 6m.4 e (8f 7; C30; PM11; Q21) [aparte]: en la lista de Deudas, deslizar a la izquierda muestra «Ya pagué» solo con pago pendiente.

v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» es solo la lista; ya no hay carrusel ni «Ver todas en lista» / «Ver de a una». A la lista se llega con solo abrir Deudas
(antes, 6m.4 d, con «Ver todas en lista»); lo que se mide del deslizar no cambia.

Qué mide, con EST_PAGOS (Tarjeta BAC ya pagada este mes, Préstamo pagado a medias, Visa sin pagar), en la lista de Deudas:
  - deslizar la fila del Préstamo a la izquierda (un dedo, de 30 px antes del borde derecho, 140 px; no desde el borde izquierdo) muestra un
    botón «Ya pagué» (paid_btn) a la altura de esa fila, con fondo var(--apricot) (6m.10), de día y de noche;
  - deslizar no anota nada (los pagos guardados no cambian);
  - deslizar la fila de la Tarjeta BAC (ya pagada este mes) no muestra «Ya pagué»;
  - tocar ese «Ya pagué» abre la hoja «Ya pagué» (sh_pay_h) con el monto de ese pago (₡15,000, lo que le falta) y para esa deuda (el
    pay-confirm de la hoja lleva su id), igual que el «Ya pagué» de Hoy (que en este estado es el del Préstamo);
  - anotarlo (pay-confirm) guarda el mismo pago que anotarlo desde Hoy (deuda, total, intereses, pólizas y fecha);
  - con «reducir movimiento», la fila se abre sin animación: el botón está en su lugar apenas se levanta el dedo y no se mueve después
    (se mide a los 0, 80 y 400 ms). Sin «reducir movimiento» solo se anota.
  - a 390 y 320 en español y 440×956 en inglés.
Control: Deudas abre en la lista (leer_lista de _v764.py: una fila por deuda, sin carrusel ni «Ver todas en lista») y las filas se encuentran; Hoy abre
su hoja con 15,000.
Con la v7.63 falla: nada se desliza. Con la v7.113 falla el control: Deudas abre en carrusel, con «Ver todas en lista».

Supuestos (el spec no los fija):
  - El gesto se manda como toques de verdad (Input.dispatchTouchEvent, con pantalla táctil); si así no sale nada, se prueba con el ratón
    (apretar, mover y soltar) y se anota con cuál salió.
  - La hoja de «Ya pagué» es la de la v7.63 (la que abre Hoy): primer campo de monto y un botón pay-confirm con data-id.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import (EST_PAGOS, a_pestana, abierta, color_token, deudas_en_lista, esperar, estado_app, js, mismo_color, numero, solo_este, t,  # noqa: E402
                   titulo_hoja, tocar_marcado, tocar_texto)

FILA_JS = r"""
const [nm,titulo]=arg;const hd=busca(view(),titulo,'igual')[0];const blk=hd?bloque(hd):view();
const L=busca(view(),nm,'empieza').filter(e=>blk.contains(e));const e=L.find(x=>botonDe(x))||L[0];if(!e)return null;
let fila=botonDe(e)||e;for(let x=fila;x&&x!==blk;x=x.parentElement){const r=x.getBoundingClientRect();if(r.width>=0.7*innerWidth){fila=x;break}}
fila.scrollIntoView({block:'center'});const r=fila.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]"""

BOTON_JS = r"""
const [pb,caja]=arg;const bs=[...document.querySelectorAll('#view button,#view [role=button]')].filter(b=>vis(b)&&lo(b.textContent)===lo(pb));
const cy=(caja[1]+caja[3])/2;const b=bs.find(x=>{const r=x.getBoundingClientRect();return r.top<=cy&&r.bottom>=cy&&r.right>0&&r.left<innerWidth});
if(!b)return null;b.setAttribute('data-q11','1');const r=b.getBoundingClientRect();return {rect:[Math.round(r.left*10)/10,Math.round(r.top*10)/10,Math.round(r.right*10)/10,Math.round(r.bottom*10)/10],fondo:getComputedStyle(b).backgroundColor}"""


async def deslizar(pg, caja, por):
    x0, y = caja[2] - 30, (caja[1] + caja[3]) / 2
    pasos = [x0 - 140 * i / 10 for i in range(1, 11)]
    if por == 'toque':
        cdp = await pg.context.new_cdp_session(pg)
        await cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x0, 'y': y}]})
        for x in pasos:
            await cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x, 'y': y}]}); await pg.wait_for_timeout(16)
        await cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
    else:
        await pg.mouse.move(x0, y); await pg.mouse.down()
        for x in pasos:
            await pg.mouse.move(x, y); await pg.wait_for_timeout(16)
        await pg.mouse.up()


async def a_la_lista(pg, lang):
    # v7.114 · spec 6bq.5b 1: Deudas abre en la lista, sin tocar nada
    return (await deudas_en_lista(pg, lang, [d['name'] for d in EST_PAGOS()['debts'] if d['type'] != 'cuotas']))['lista']


async def ya_pague_al_deslizar(pg, nombre, pb):
    """Desliza la fila y devuelve (info del botón o None, con qué salió, posiciones a 0/80/400 ms)."""
    for por in ('toque', 'raton'):
        caja = await pg.evaluate(js(FILA_JS), [nombre, await t(pg, 'your_debts')])
        if not caja:
            return None, None, None
        await deslizar(pg, caja, por)
        b0 = await pg.evaluate(js(BOTON_JS), [pb, caja])
        if b0:
            await esperar(pg, 80); b1 = await pg.evaluate(js(BOTON_JS), [pb, caja])
            await esperar(pg, 320); b2 = await pg.evaluate(js(BOTON_JS), [pb, caja])
            return b2 or b0, por, [x and x['rect'] for x in (b0, b1, b2)]
        await esperar(pg, 400)
        b = await pg.evaluate(js(BOTON_JS), [pb, caja])
        if b:
            return b, por, [None, None, b['rect']]
    return None, None, None


async def hoja_pago(pg):
    return await pg.evaluate("""()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;const i=s.querySelector('input[data-amt],input[inputmode=decimal]');
      const c=s.querySelector('[data-action=pay-confirm]');return {monto:i?i.value:null,id:c?c.dataset.id:null}}""")


async def anotar(pg):
    c = pg.locator('#sheet [data-action=pay-confirm]')
    if await c.count():
        await c.first.click(); await esperar(pg, 1200)
    e = await estado_app(pg)
    p = e['payments'][-1]
    return {x: p.get(x) for x in ('debt', 'total', 'interest', 'ins', 'date')}


async def caso(nueva):
    R = {}
    for W, H, lang, tema, reducir in ((390, 844, 'es', 'light', True), (390, 844, 'es', 'dark', True), (320, 568, 'es', 'light', True),
                                      (440, 956, 'en', 'light', True), (390, 844, 'es', 'light', False)):
        k = f'{W}_{lang}_{tema}_{"reducir" if reducir else "con_movimiento"}'
        # desde Hoy, para comparar
        ctx, pg, errs = await nueva(W=W, H=H, est=EST_PAGOS(lang=lang, theme=tema), touch=True, reducir=reducir)
        await a_pestana(pg, 'today')
        await tocar_texto(pg, await t(pg, 'paid_btn'), donde='view')
        hoy = await hoja_pago(pg)
        R[f'ok_control_{k}_hoy_abre_ya_pague_con_15000'] = bool(hoy) and numero(hoy['monto']) == 15000 and hoy['id'] == 'b'
        desde_hoy = await anotar(pg) if hoy else None
        R[f'errores_{k}_hoy'] = errs; await ctx.close()
        # en la lista
        ctx, pg, errs = await nueva(W=W, H=H, est=EST_PAGOS(lang=lang, theme=tema), touch=True, reducir=reducir)
        R[f'ok_{k}_llega_a_la_lista'] = await a_la_lista(pg, lang)
        pb = await t(pg, 'paid_btn')
        n0 = len((await estado_app(pg))['payments'])
        b, por, pos = await ya_pague_al_deslizar(pg, 'Préstamo', pb)
        R[f'info_{k}_prestamo'] = {'boton': b, 'con': por, 'posiciones': pos}
        R[f'ok_{k}_deslizar_muestra_ya_pague'] = bool(b)
        R[f'ok_{k}_ya_pague_albaricoque'] = bool(b) and mismo_color(b['fondo'], await color_token(pg, '--apricot'))
        R[f'ok_{k}_deslizar_no_anota_nada'] = len((await estado_app(pg))['payments']) == n0
        if reducir:
            R[f'ok_{k}_sin_animacion'] = bool(pos) and pos[0] is not None and pos[0] == pos[1] == pos[2]
        else:
            R[f'info_{k}_con_movimiento_posiciones'] = pos
        if b:
            await tocar_marcado(pg, "return document.querySelector('[data-q11=\"1\"]')")
            h = await hoja_pago(pg)
            R[f'info_{k}_hoja'] = h
            R[f'ok_{k}_abre_ya_pague'] = await abierta(pg) and (await titulo_hoja(pg)) == await t(pg, 'sh_pay_h')
            R[f'ok_{k}_con_el_monto_y_la_deuda_de_hoy'] = bool(h and hoy) and numero(h['monto']) == numero(hoy['monto']) and h['id'] == hoy['id']
            if h:
                desde_lista = await anotar(pg)
                R[f'info_{k}_pagos'] = [desde_hoy, desde_lista]
                R[f'ok_{k}_anota_lo_mismo_que_desde_hoy'] = desde_hoy == desde_lista
        R[f'errores_{k}'] = errs; await ctx.close()
        # la ya pagada no muestra «Ya pagué»
        ctx, pg, errs = await nueva(W=W, H=H, est=EST_PAGOS(lang=lang, theme=tema), touch=True, reducir=reducir)
        if await a_la_lista(pg, lang):
            b, por, _ = await ya_pague_al_deslizar(pg, 'Tarjeta BAC', pb)
            R[f'ok_{k}_pagada_no_muestra_ya_pague'] = b is None
            R[f'ok_control_{k}_la_fila_pagada_esta'] = bool(await pg.evaluate(js(FILA_JS), ['Tarjeta BAC', await t(pg, 'your_debts')]))
        R[f'errores_{k}_pagada'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q11', caso)
