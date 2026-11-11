"""t12 · 6bo.13 punto 12 · NO SALE: sin deudas, deuda en ₡0, datos de ejemplo, Armá tu plan, el recorrido, el aviso del día 1 (y con todas las filas de la ventana pagadas).

Una prueba de «no sale» que solo ve que no sale pasa con cualquier app sin la tarjeta. Por eso cada caso tiene su GEMELO: el mismo estado sin el bloqueo, donde SÍ sale (el modelo dice
«primera» y la tarjeta tiene que estar). El gemelo falla con la v7.113; el «no sale» solo se cree junto con él.
Casos: sin_deudas, deuda_en_cero (una sola deuda con ₡0; y con ₡0,40: menos de ₡1), una_en_cero (la deuda en ₡0 no tiene fila; la otra sí), todas_pagadas, datos_de_ejemplo (S.demo), armar_tu_plan
(planDone en falso: sin plan sale igual, Y16; con Armá tu plan abierto —y recargado— no sale; al salir sí), recorrido (abierto, y a medias), aviso_del_dia_1 (`k36`: primero el aviso; al cerrarlo sale).
Mutantes: no mirar `S.demo`; no mirar el recorrido (`tourI >= 0`) ni `S.tourStep` a medias; no esperar al aviso del día 1; contar deudas con ₡0,40 como con saldo; salir con todo pagado.
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403


def base(**k):
    pagos = [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25')]
    return est(D3(), pagos, payday=30, **k)


async def gemelo(nueva, e, iso, tag='g_', esperada='primera'):
    ctx, pg, errs = await abrir(nueva, e, iso)
    R, c, forma, t = await verificar(pg, None, tag, nudge={})
    R[f'ok_{tag}modelo'] = forma == esperada
    await ctx.close()
    return R, errs


async def no_sale(nueva, e, iso, tag='n_', **flags):
    ctx, pg, errs = await abrir(nueva, e, iso)
    R, c, forma, t = await verificar(pg, None, tag, nudge={}, **flags)
    R[f'ok_{tag}modelo_no_sale'] = forma is None
    await ctx.close()
    return R, errs


async def sin_deudas(nueva):
    R, e1 = await no_sale(nueva, est([], [], payday=30), '2026-10-30')
    R2, e2 = await gemelo(nueva, base(), '2026-10-30')
    R.update(R2); R['errores'] = sin_errores(e1 + e2)
    return R


async def deuda_en_cero(nueva):
    R = {}
    for k, bal in enumerate([0, 0.4]):
        d = [deuda('v', 'Visa', 'card', bal, 25000, 20, apr=36)]
        Rk, ek = await no_sale(nueva, est(d, [pago_mes('o2', 'v', '2026-10-20')], payday=30), '2026-10-30', f'b{k}_')
        R.update(Rk); R[f'errores{k}'] = sin_errores(ek)
    d = [deuda('v', 'Visa', 'card', 100000, 25000, 20, apr=36)]
    Rg, eg = await gemelo(nueva, est(d, [pago_mes('o2', 'v', '2026-10-20')], payday=30, budget=40000), '2026-10-30')   # octubre pagado: con una fila vencida la tarjeta espera (regla 3 d)
    R.update(Rg)
    return R


async def una_en_cero(nueva):
    d = [deuda('v', 'Visa', 'card', 0, 25000, 20, apr=36), deuda('p', 'Préstamo', 'loan', 1200000, 60000, 10, apr=20)]
    e = est(d, [pago_mes('o2', 'v', '2026-10-20'), pago_mes('o1', 'p', '2026-10-10')], payday=30, budget=90000)
    ctx, pg, errs = await abrir(nueva, e, '2026-10-30')
    R, c, forma, t = await verificar(pg, None, 'a_', nudge={})
    R['ok_a_modelo_sale'] = forma == 'primera'
    R['ok_a_solo_el_prestamo'] = t is not None and [r[0] for r in leidas_filas(t)] == ['p']
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def todas_pagadas(nueva):
    # 3 nov (día de pago 30; ventana 30 oct–29 nov): las tres filas de noviembre pagadas → no sale. Gemelo: la Visa sin pagar → sale.
    pagados = [pago_mes('o1', 'p', '2026-11-02'), pago_mes('o2', 'v', '2026-11-02'), pago_mes('o3', 'c', '2026-11-02')]
    R, e1 = await no_sale(nueva, est(D3(), pagados, payday=30), '2026-11-03', 'n_')
    R2, e2 = await gemelo(nueva, est(D3(), pagados[:1] + pagados[2:], payday=30), '2026-11-03')
    R.update(R2); R['errores'] = sin_errores(e1 + e2)
    return R


async def datos_de_ejemplo(nueva):
    R, e1 = await no_sale(nueva, base(demo='base'), '2026-10-30', 'n_')
    R2, e2 = await gemelo(nueva, base(), '2026-10-30')
    R.update(R2); R['errores'] = sin_errores(e1 + e2)
    return R


async def sin_cerrar_recorrido(nueva, e, iso, W=390, H=844):
    """Como `abrir`, pero sin tocar «Saltar» del recorrido: lo que sale solo se queda."""
    ctx, pg, errs = await nueva(W=W, H=H, est=None, reloj=reloj(iso))
    NUEVA[0] = nueva
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(e)])
    await pg.goto(APP)
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 1500)
    return ctx, pg, errs


async def armar_tu_plan(nueva):
    e = base(planDone=False)
    e['debts'][0]['onb'] = True
    ctx, pg, errs = await abrir(nueva, e, '2026-10-30')
    R = {}
    Rv, c, forma, t = await verificar(pg, None, 'a_', nudge={})      # sin plan armado sale igual (6bo.2 regla 9)
    R.update(Rv)
    R['ok_a_modelo_sale_sin_plan'] = forma == 'primera'
    abre = pg.locator('#view [data-action=wiz-open]')
    R['ok_hay_como_abrir_arma_tu_plan'] = await abre.count() > 0
    if await abre.count():
        await abre.first.click(); await esperar(pg, 900)
    titulo = (await textos_app(pg, 'yp_t'))[0]
    hay = lambda: pg.evaluate("(T)=>{if(!T)return false;return document.body.innerText.replace(/[\\u00a0\\u202f]/g,' ').includes(T.split('{')[0].trim())}", titulo)
    en_wiz = await pg.evaluate("()=>typeof wiz!=='undefined'&&!!wiz")
    R['ok_arma_tu_plan_esta_abierto'] = bool(en_wiz)
    R['ok_con_arma_tu_plan_no_sale'] = not await hay() if titulo else False
    await recargar(pg)
    R['ok_recargado_sigue_en_arma_tu_plan'] = bool(await pg.evaluate("()=>typeof wiz!=='undefined'&&!!wiz"))
    R['ok_recargado_no_sale'] = not await hay() if titulo else False
    salir = pg.locator('#view [data-action=wiz-exit]')
    if await salir.count():
        await salir.first.click(); await esperar(pg, 900)
    Rs, c2, f2, t2 = await verificar(pg, None, 'sale_', nudge={})
    R.update(Rs)
    R['ok_al_salir_sale'] = f2 == 'primera'
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def recorrido(nueva):
    R = {}
    # abierto: toured en falso (Hoy abre el recorrido solo)
    e = base(toured=False, tourStep={'t': 'today', 'i': 0})   # sin `tourStep` la app no abre el recorrido sola
    e['tips'] = {}
    ctx, pg, errs = await sin_cerrar_recorrido(nueva, e, '2026-10-30')
    abierto = await pg.evaluate("()=>{const t=document.getElementById('tour');return !!t&&t.getBoundingClientRect().height>0}")
    R['ok_ctrl_el_recorrido_esta_abierto'] = bool(abierto)      # el estado arma lo que dice (control: lo prepara el estado, no P006)
    R['ok_con_el_recorrido_abierto_no_sale'] = (await tarjeta(pg)) is None
    # a medias: se cierra con «Saltar»; con `tourStep` a medias para retomarlo, tampoco sale
    e2 = base(toured=False, tourStep={'t': 'today', 'i': 1})
    e2['tips'] = {}
    ctx2, pg2, errs2 = await sin_cerrar_recorrido(nueva, e2, '2026-10-30')
    R['ok_a_medias_no_sale'] = (await tarjeta(pg2)) is None
    Rg, eg = await gemelo(nueva, base(), '2026-10-30')               # gemelo: recorrido hecho → sale
    R.update(Rg)
    R['errores'] = sin_errores(errs) + sin_errores(errs2) + sin_errores(eg)
    await ctx.close(); await ctx2.close()
    return R


async def aviso_del_dia_1(nueva):
    pagos = [pago_mes('s1', 'p', '2026-09-10'), pago_mes('s2', 'v', '2026-09-20'), pago_mes('s3', 'c', '2026-09-25')]    # nada en octubre: sale el aviso del 1 nov
    ctx, pg, errs = await abrir(nueva, est(D3(), pagos, payday=30), '2026-11-01')
    R = {}
    av = await pg.evaluate("()=>{const e=document.getElementById('k36Card');return !!e&&e.getBoundingClientRect().height>0}")
    R['ok_ctrl_sale_el_aviso_del_dia_1'] = bool(av)               # 6ak.2 ya existe
    R['ok_con_el_aviso_no_sale'] = (await tarjeta(pg)) is None
    Rv, c, forma, t = await verificar(pg, None, 'a_', nudge={})
    R.update(Rv)
    R['ok_a_modelo_espera'] = forma is None
    ok = pg.locator('#k36Card [data-action=k36-ok]')
    if await ok.count():
        await ok.first.click(); await esperar(pg, 900)
    Rd, c2, f2, t2 = await verificar(pg, None, 'b_', nudge={})
    R.update(Rd)
    R['ok_b_al_cerrar_el_aviso_sale'] = f2 == 'primera'
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


CASOS = [('sin_deudas', sin_deudas), ('deuda_en_cero', deuda_en_cero), ('una_en_cero', una_en_cero), ('todas_pagadas', todas_pagadas), ('datos_de_ejemplo', datos_de_ejemplo),
         ('armar_tu_plan', armar_tu_plan), ('recorrido', recorrido), ('aviso_del_dia_1', aviso_del_dia_1)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't12_no_sale'))
