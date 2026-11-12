"""u07 · T4c: el candado lleva un contador (hojas, confirmaciones y recorrido usan el mismo). Una confirmación encima de una hoja: al contestarla la
página sigue fija porque la hoja sigue abierta; al cerrar la hoja se suelta y vuelve a Y. Una confirmación sola también fija la página.
Escenas: Deudas bajada, hoja de «Tarjeta Promerica» → «Cambiar» → «Quitar de mi plan» → «Cancelar» → cerrar la hoja. Progreso bajada → «Deshacer» el último pago → «Cancelar».
Chromium con dedo y WebKit.
CONTROL: la confirmación abre sobre la hoja y «Cancelar» la cierra dejando la hoja (pasa con 1ab6204).
Falla con 1ab6204: el body nunca se fija."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *


async def bajar_hasta(pg, sel, centro=330):
    """Baja la página hasta que sel quede cerca de y=centro; devuelve la posición de la página (Y)."""
    y = await pg.evaluate("([s,c])=>{const e=document.querySelector(s);if(!e)return -1;const r=e.getBoundingClientRect();window.scrollTo({top:Math.max(0,scrollY+r.top-c),behavior:'instant'});return Math.round(scrollY)}", [sel, centro])
    await esperar(pg, 400)
    return y


async def caso(nueva, motor):
    R = {}
    ctx, pg, errs = await nueva(H=600)
    await inyectar(pg, estado(tres_deudas(), payments=[pago('p1', 'd3', '2026-10-02', 30000, 9000)]))
    await ir(pg, 'debts')
    # v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» es solo la lista; la deuda es su fila de #dList (antes, v7.64 · 6m.4 c: una tarjeta del carrusel, '.dcar-card'). La hoja es la misma
    FILA = '#view #dList .row-btn[data-id="d3"]'
    R['ok_control_deudas_solo_en_lista_6bq5b'] = await pg.locator('#view .dcar-card').count() == 0 and await pg.locator(FILA).count() == 1
    Y = await bajar_hasta(pg, FILA, 360)
    R['Y_deudas'] = Y
    R['ok_precondicion_pagina_bajada'] = Y >= 40
    await tocar(pg, FILA, 700)
    c_h = await candado(pg)
    if await pg.locator('#sheet [data-action=edit]').count():
        await tocar(pg, '#sheet [data-action=edit]', 600)   # «Cambiar» abre la hoja con «Quitar de mi plan»
    hay = await pg.locator('#sheet [data-action=debt-remove]').count()
    if hay:
        await tocar(pg, '#sheet [data-action=debt-remove]', 500)
    c_hc = await candado(pg); conf = await confirm_abierta(pg)
    if conf:
        await tocar(pg, '#confirmNo', 500)
    c_h2 = await candado(pg); sigue = await hoja_abierta(pg) and not await confirm_abierta(pg)
    await cerrar_hoja(pg); await esperar(pg, 400)
    c_0 = await candado(pg)
    R['deudas'] = dict(hoja=c_h, hoja_y_confirm=c_hc, hoja_tras_cancelar=c_h2, nada=c_0)
    R['ok_control_confirm_sobre_hoja_y_cancelar_deja_la_hoja'] = bool(hay) and conf and sigue
    R['ok_hoja_fija'] = fijo_en(c_h, Y)
    R['ok_hoja_y_confirm_fija'] = fijo_en(c_hc, Y)
    R['ok_contador_tras_cancelar_sigue_fija'] = fijo_en(c_h2, Y)
    R['ok_al_cerrar_la_hoja_suelta_en_Y'] = suelto_en(c_0, Y) and (fijo_en(c_h2, Y))
    # confirmación sola
    await ir(pg, 'progress')
    # v7.111 (spec 6cb.2 y 6bj.2): «Deshacer el último pago» pasó a la hoja «Historial de pagos»; ya no hay en la pantalla una confirmación sin hoja.
    # Se baja la página hasta la fila del historial y se abre la misma confirmación (ask) a mano, sin hoja: se mide el mismo candado.
    Y2 = await bajar_hasta(pg, '#view [data-action=pays]', 360)
    R['Y_progreso'] = Y2
    hay2 = Y2 >= 0 and await pg.locator('#view [data-action=pays]').count()
    if hay2:
        await pg.evaluate("()=>{ask(t('undo_confirm',{amount:money(30000)}),t('undo'));}"); await esperar(pg, 500)
    c_c = await candado(pg); conf2 = await confirm_abierta(pg) and not await hoja_abierta(pg)
    if conf2:
        await tocar(pg, '#confirmNo', 500)
    c_c0 = await candado(pg)
    R['progreso'] = dict(confirm=c_c, nada=c_c0)
    R['ok_precondicion_confirm_sola'] = bool(hay2) and conf2 and Y2 >= 40
    R['ok_confirm_sola_fija'] = fijo_en(c_c, Y2)
    R['ok_confirm_sola_suelta_en_Y'] = fijo_en(c_c, Y2) and suelto_en(c_c0, Y2)
    R['errores'] = errs; await ctx.close()
    # crítica: hojas una sobre otra (6e8: «una hoja abierta desde otra vuelve a ella») y una hoja que se vuelve a dibujar. Un contador que suma en
    # cada openSheet() y resta una sola vez al cerrar deja la página fija para siempre. Escena: Hoy bajada → «Ver los 3 pagos del mes» → «Ya pagué»
    # de una fila (otra hoja encima) → «Anotar el pago» (vuelve a la del mes, dibujada otra vez) → cerrar: suelta en Y. Y otra vez sin pagar:
    # mes → «Ya pagué» → cerrar todo de un toque en lo oscuro.
    for pagar in (True, False):
        k = 'anidadas_' + ('pagando' if pagar else 'sin_pagar')
        ctx, pg, errs = await nueva()
        await inyectar(pg, estado(tres_deudas()))
        await pg.evaluate("()=>window.scrollTo({top:250,behavior:'instant'})"); await esperar(pg, 400)
        Yh = await pg.evaluate("()=>Math.round(scrollY)")
        await tocar(pg, '#view [data-action=month]', 700)
        mes_full = (await candado(pg)).get('full')   # v7.83.1 · 6z.6: «Ver los 3 pagos del mes» es pantalla completa
        await tocar(pg, '#sheet [data-action=pay]', 700)
        c_a = await candado(pg); h_a = await hoja_abierta(pg)
        if pagar:
            await tocar(pg, '#sheet [data-action=pay-confirm]', 1200)
        await cerrar_hoja(pg); await esperar(pg, 500)
        c_b = await candado(pg)
        R[k] = dict(Y=Yh, encima=c_a, al_final=c_b, pagos=await pg.evaluate("()=>S.payments.length"))
        R[f'ok_{k}_control'] = h_a and Yh >= 200 and not await hoja_abierta(pg) and R[k]['pagos'] == (1 if pagar else 0)
        R[k]['mes_pantalla_completa'] = mes_full
        R[f'ok_{k}_fija_y_suelta_en_Y'] = fijo_en(c_a, Yh, pantalla=bool(mes_full)) and suelto_en(c_b, Yh)
        R['errores_' + k] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('u07', caso, motores=('chromium', 'webkit'))
