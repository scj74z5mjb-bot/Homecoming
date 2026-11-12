"""u06 · T4c: un solo candado. Con una hoja abierta la página de atrás queda fija: el body con position:fixed y top:−Y; al soltar vuelve con
scrollTo(Y). No se apoya en touchmove+preventDefault. Corre con dedo (Chromium con has_touch e is_mobile; arrastre con eventos táctiles de verdad por CDP)
y en WebKit (con la rueda: WebKit de Playwright no trae dedo de verdad).
Escena (E06 de videos-HALLAZGOS): Hoy bajada 250 px, «Ver los 3 pagos del mes» (hoja corta), un dedo hacia arriba sobre la hoja y la rueda.
CONTROL: la hoja abre, y al abrirla la página no salta (pasa con 1ab6204).
Falla con 1ab6204: el body nunca se fija y el dedo sobre la hoja corta mueve la página de atrás (Chromium: ~245 px)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *

Y = 250


async def caso(nueva, motor):
    R = {}
    ctx, pg, errs = await nueva()
    await inyectar(pg, estado(tres_deudas()))
    await pg.evaluate("(y)=>window.scrollTo({top:y,behavior:'instant'})", Y); await esperar(pg, 400)
    r0 = (await rect(pg, '#hoursCard'))['top']
    await tocar(pg, '#view [data-action=month]', 700)
    abierta = await hoja_abierta(pg)
    c1 = await candado(pg); r1 = (await rect(pg, '#hoursCard'))['top']
    R['al_abrir'] = dict(candado=c1, ref=[r0, r1])
    R['ok_control_hoja_abierta'] = abierta
    R['ok_body_fijo_con_top_menos_Y'] = fijo_en(c1, Y)
    R['ok_al_fijar_no_salta'] = abs(r1 - r0) <= 1
    sh = await rect(pg, '#sheet')
    x = 195; yA = min(sh['bottom'] - 40, 680); yB = max(sh['top'] + 20, yA - 300)
    como = await dedo_arrastre(pg, x, yA, yB)
    r2 = (await rect(pg, '#hoursCard'))['top']; c2 = await candado(pg)
    R['dedo'] = dict(como=como, de=yA, a=yB, ref=r2, candado=c2, hoja=await hoja_abierta(pg))
    R['ok_dedo_sobre_la_hoja_no_mueve_lo_de_atras'] = abs(r2 - r1) <= 1
    await rueda(pg, x, (sh['top'] + sh['bottom']) / 2, 400)
    r3 = (await rect(pg, '#hoursCard'))['top']
    R['rueda'] = r3
    R['ok_rueda_no_mueve_lo_de_atras'] = abs(r3 - r1) <= 1
    R['ok_sigue_fijo'] = fijo_en(await candado(pg), Y)
    await cerrar_hoja(pg); await esperar(pg, 400)
    c4 = await candado(pg); r4 = (await rect(pg, '#hoursCard'))['top']
    R['al_cerrar'] = dict(candado=c4, ref=r4)
    R['ok_cerrada_y_en_Y'] = not await hoja_abierta(pg) and abs(c4['scrollY'] - Y) <= 2
    R['ok_suelto_en_Y_y_sin_salto'] = suelto_en(c4, Y) and abs(r4 - r0) <= 1
    R['errores'] = errs; await ctx.close()
    # CONTROL (crítica): el candado no frena lo de adentro de la hoja. Hoja larga (la de «Tarjeta BAC» con dos pagos, a 320×568): el dedo (o la rueda
    # en WebKit) la desliza por dentro. Atrapa un candado que corta todo touchmove o pone touch-action:none donde no debe. Pasa con 1ab6204
    # (Chromium: ~340 px); se vio fallar con un touchmove+preventDefault en window (critica/CRITICA.md).
    ctx, pg, errs = await nueva(W=320, H=568)
    await inyectar(pg, estado(tres_deudas(), payments=[pago('p1', 'd1', '2026-09-15', 140000, 20000), pago('p2', 'd1', '2026-08-15', 140000, 20000)]))
    await ir(pg, 'debts')
    # v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» es solo la lista; la hoja de la deuda se abre desde su fila de #dList (antes, v7.64 · 6m.4 c: la tarjeta del carrusel, '.dcar-card')
    R['ok_control_deudas_solo_en_lista_6bq5b'] = await pg.locator('#view .dcar-card').count() == 0 and await pg.locator('#view #dList .row-btn[data-id="d1"]').count() == 1
    await tocar(pg, '#view #dList .row-btn[data-id="d1"]', 700)
    sh = await rect(pg, '#sheet')
    L0 = await pg.evaluate("()=>{const s=document.getElementById('sheet');return s?[s.scrollHeight,s.clientHeight,s.scrollTop]:null}")
    if sh and L0:
        await dedo_arrastre(pg, 160, min(sh['bottom'] - 30, 538), max(sh['top'] + 40, 200))
    L1 = await pg.evaluate("()=>{const s=document.getElementById('sheet');return s?s.scrollTop:null}")
    R['hoja_larga'] = dict(antes=L0, despues=L1)
    R['ok_control_la_hoja_larga_se_desliza_por_dentro'] = bool(L0) and L0[0] > L0[1] + 40 and (L1 or 0) - L0[2] >= 40
    R['errores_hoja_larga'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('u06', caso, motores=('chromium', 'webkit'))
