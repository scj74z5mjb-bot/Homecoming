"""t05-dos-cierres · spec 6t.8 punto 3: «el pago se guarda una vez aunque la persona haga dos cosas seguidas (por ejemplo tocar afuera y
después atrás, o tocar «No» mientras la hoja baja)». Las dos cosas van una detrás de la otra, sin esperar a que termine la primera.
  a) «tarjeta»: afuera y enseguida Escape.
  b) «pagos»: afuera y enseguida atrás (history.back()); los dos quedan dentro de la app (atrás cierra «Pagos de este mes»).
  c) «tarjeta»: afuera y enseguida atrás. Con nada abierto, atrás puede sacar de la app (la página de antes); entonces se mide lo guardado
     desde esa página (mismo origen) y que la app no quedó con la pregunta: info_c_url dice dónde quedó. No se pide que siga en la app.
  d) «pagos»: dos toques afuera seguidos (el segundo cierra «Pagos de este mes»).
  e) «tarjeta»: Escape y enseguida «No» (el botón que ya estaba en pantalla, tocado por su referencia; si la hoja ya lo quitó, el toque no
     llega a nada).
  f) «tarjeta»: «No» y enseguida Escape (6t.8: «tocar «No» mientras la hoja baja»); pasa también con la v7.70.3.
  g) «pagos»: «No» y enseguida afuera; pasa también con la v7.70.3.
  h) «tarjeta»: «No» y enseguida un arrastre hacia abajo (el dedo baja la hoja mientras se cierra); pasa también con la v7.70.3.
En todos: UN pago, igual registro por registro al de «No», el saldo bajó una vez, el aviso de las horas, la pregunta no queda, «Tu mes»
como con un solo pago. Con la v7.70.3 fallan a, b, c, d y e (el primer cierre no guarda y el segundo tampoco: cero pagos).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7704 import (abrir_pregunta, revisar_uno, boton_pregunta, arrastrar, esperar, guardado, registros, saldo, estado_pantalla,  # noqa: E402
                    referencia_no, ESC, NO, solo_este)

TOQUE_AFUERA = {'position': {'x': 100, 'y': 8}}


async def _afuera_ya(pg):
    await pg.click('#shade', **TOQUE_AFUERA)


PANTALLA_ABIERTA = """()=>{const s=document.getElementById('sheet'),c=document.getElementById('confirm');
  return !!s&&s.classList.contains('open')&&s.classList.contains('full')&&!(c&&c.classList.contains('open'))}"""


async def _segundo_cierre_ya(pg):
    """v7.81 · spec 6v.2 d: el segundo cierre de «d» y «g» (antes: otro toque afuera, que cerraba «Pagos de este mes»). «Pagos de este mes» es una pantalla
    completa y no tiene afuera: tocar arriba a la izquierda, donde estaba el afuera, no la cierra; «‹ Atrás» sí. Si todavía queda la hoja (no la pantalla),
    el cierre es el de siempre, tocar afuera. Devuelve True/False si había una pantalla (¿siguió abierta tras tocar arriba?), o None si era la hoja."""
    if await pg.evaluate(PANTALLA_ABIERTA):
        await pg.mouse.click(100, 8)
        sigue = await pg.evaluate(PANTALLA_ABIERTA)
        await pg.click('#fullBar button', no_wait_after=True)
        return sigue
    await pg.click('#shade', **TOQUE_AFUERA)
    return None


async def _atras_ya(pg):
    await pg.evaluate("()=>{history.back()}")


async def _escape_ya(pg):
    await pg.keyboard.press('Escape')


async def _no_ya(pg):
    ok = await boton_pregunta(pg, NO)
    if ok:
        await pg.click('[data-v7704="1"]', no_wait_after=True)
    return ok


async def caso(nueva):
    R = {}
    # a, b, d: dos cierres sin elegir
    for k, esc, pasos in (('a_afuera_y_escape', 'tarjeta', (_afuera_ya, _escape_ya)),
                          ('b_afuera_y_atras', 'pagos', (_afuera_ya, _atras_ya)),
                          ('d_dos_toques_afuera', 'pagos', (_afuera_ya, _segundo_cierre_ya)),   # v7.81: el segundo cierra la pantalla con «‹ Atrás»
                          ('f_no_y_escape', 'tarjeta', (_no_ya, _escape_ya)),
                          ('g_no_y_afuera', 'pagos', (_no_ya, _segundo_cierre_ya))):   # v7.81: ídem
        ctx, pg, errs, est = await abrir_pregunta(R, k, nueva, esc)
        if R[f'ok_control_{k}_pregunta_sale']:
            for p in pasos:
                v = await p(pg)
                if p is _segundo_cierre_ya:   # v7.81 · spec 6v.2 d: tocar arriba a la izquierda no cierra la pantalla (no hay afuera); «‹ Atrás» la cierra
                    R[f'ok_{k}_tocar_arriba_no_cierra_la_pantalla'] = v is True
            await esperar(pg, 1200)
            await revisar_uno(R, k, pg, nueva, esc, est)
        R[f'errores_{k}'] = errs
        await ctx.close()

    # c) afuera y atrás con la pregunta abierta desde la tarjeta (atrás puede sacar de la app)
    k = 'c_afuera_y_atras_tarjeta'
    E = ESC['tarjeta']
    ctx, pg, errs, est = await abrir_pregunta(R, k, nueva, 'tarjeta')
    if R[f'ok_control_{k}_pregunta_sale']:
        await _afuera_ya(pg); await _atras_ya(pg)
        await esperar(pg, 1500)
        R[f'info_{k}_url'] = pg.url
        ref = await referencia_no(nueva, 'tarjeta')
        g = await guardado(pg)
        R[f'info_{k}_guardado'] = registros(g)
        R[f'ok_{k}_un_solo_pago'] = len(registros(g)) == 1
        R[f'ok_{k}_igual_que_con_no'] = registros(g) == ref['registros']
        R[f'ok_{k}_saldo_bajo_una_vez'] = saldo(g, E['did']) == E['saldo0'] - E['monto']
        P = await estado_pantalla(pg)
        R[f'info_{k}_despues'] = P
        if pg.url.endswith('/index.html'):
            R[f'ok_{k}_la_pregunta_no_queda'] = not P.get('pregunta_en_pantalla')
    R[f'errores_{k}'] = [x for x in errs if 'manifest' not in x]
    await ctx.close()

    # e) Escape y enseguida «No» (el botón por su referencia)
    k = 'e_escape_y_no'
    ctx, pg, errs, est = await abrir_pregunta(R, k, nueva, 'tarjeta')
    if R[f'ok_control_{k}_pregunta_sale'] and await boton_pregunta(pg, NO):
        h = await pg.query_selector('[data-v7704="1"]')
        await _escape_ya(pg)
        R[f'info_{k}_boton_seguia_en_la_pagina'] = await h.evaluate("b=>document.contains(b)")
        await h.evaluate("b=>b.click()")
        await esperar(pg, 1200)
        await revisar_uno(R, k, pg, nueva, 'tarjeta', est)
    R[f'errores_{k}'] = errs
    await ctx.close()

    # h) «No» y enseguida un arrastre
    k = 'h_no_y_arrastre'
    ctx, pg, errs, est = await abrir_pregunta(R, k, nueva, 'tarjeta')
    if R[f'ok_control_{k}_pregunta_sale']:
        await _no_ya(pg)
        try:
            await arrastrar(pg, dy=260, espera=1200, pasos=6)
        except Exception as ex:
            R[f'info_{k}_arrastre'] = type(ex).__name__
        await revisar_uno(R, k, pg, nueva, 'tarjeta', est)
    R[f'errores_{k}'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t05-dos-cierres', caso)
