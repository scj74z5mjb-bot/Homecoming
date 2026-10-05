"""l21 · D2 (spec 6l S): «"Más abajo" se va sola a los 6,5 s y no vuelve en esa pantalla.»
Deudas a 390×664 con tres deudas (la página sigue más abajo): la píldora sale (si no sale, la prueba no pasa); a los 5 s de verla sigue ahí;
desde los 7,6 s ya no está: ni se ve ni se toca (lo que hay donde estaba no es la píldora; una píldora transparente que se sigue tocando no
cuenta como ida: crítica, c07). Después no vuelve en esa pantalla: ni al bajar y subir, ni al cambiar el tema (la pantalla se vuelve a
dibujar), ni al cambiar el tamaño (el vigía mira cada 50 ms, no solo al final). En otra pantalla (Progreso o Tu plata) sí sale.
Los tiempos se cuentan con el reloj de la página (vigía de _comun.py), margen ±1,1 s; si la máquina no deja medir, se repite (hasta 3 veces)
y si no, sale «inconcluso»."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l04 import DEUDAS

TIEMPO = {'ok_a_los_5s_sigue', 'ok_a_los_7_6s_se_fue', 'ok_a_los_7_6s_ya_no_se_toca',
          'ok_no_vuelve_al_bajar_y_subir', 'ok_no_vuelve_al_cambiar_el_tema', 'ok_no_vuelve_al_cambiar_el_tamano'}


async def intento(nueva):
    R = {}
    ctx, pg, errs = await nueva(W=390, H=664, reloj='2026-10-06T10:00:00-06:00')
    try:
        await inyectar(pg, estado(DEUDAS, payday=24, budget=520000, salary=1450000, essentials=800000))
        await vigia(pg)
        await ir(pg, 'debts')
        tv = await esperar_que_salga(pg, 'debts')
        R['ok_sale'] = tv is not None
        if tv is None:
            R['errores'] = errs; return R, True, TIEMPO
        R['pildora'] = await pildora(pg)
        await esperar_hora(pg, tv + 8700)
        log = await bitacora(pg)
        R['vigia_de_0_a_8_6s'] = resumen(log, tv, tv, tv + 8600)   # [segundos, se ve, se toca] donde cambia
        R['ok_a_los_5s_sigue'] = siempre(log, tv + 4800, tv + 5200, vis=1)
        R['ok_a_los_7_6s_se_fue'] = siempre(log, tv + 7600, tv + 8600, vis=0)
        R['ok_a_los_7_6s_ya_no_se_toca'] = siempre(log, tv + 7600, tv + 8600, toca=0)
        ida = next((x[0] for x in muestras(log, tv, tv + 8600) if not x[1]), None)
        R['info_dejo_de_verse_a_los_s'] = round((ida - tv) / 1000, 2) if ida else None
        concluyente = cubre(log, tv + 4800, tv + 5200) and cubre(log, tv + 7600, tv + 8600)
        # no vuelve en esa pantalla (el vigía sigue mirando: cualquier muestra que se ve o se toca cuenta)
        t1 = await hora_pagina(pg)
        await pg.mouse.move(195, 300); await pg.mouse.wheel(0, 300); await esperar(pg, 500)
        await pg.evaluate("()=>window.scrollTo(0,0)"); await esperar(pg, 1500)
        t2 = await hora_pagina(pg)
        await pg.click('header [data-action=theme]'); await esperar(pg, 1600)
        t3 = await hora_pagina(pg)
        R['info_pestana_tras_el_tema'] = await pg.evaluate("()=>document.querySelector('.tabs .on')?.dataset.tab")
        await pg.set_viewport_size({'width': 390, 'height': 700}); await esperar(pg, 600)
        await pg.set_viewport_size({'width': 390, 'height': 664}); await esperar(pg, 1600)
        t4 = await hora_pagina(pg)
        log = await bitacora(pg)
        R['ok_no_vuelve_al_bajar_y_subir'] = siempre(log, t1, t2, vis=0, toca=0)
        R['ok_no_vuelve_al_cambiar_el_tema'] = siempre(log, t2, t3, vis=0, toca=0) and R['info_pestana_tras_el_tema'] == 'debts'
        R['ok_no_vuelve_al_cambiar_el_tamano'] = siempre(log, t3, t4, vis=0, toca=0)
        R['vigia_despues'] = resumen(log, tv, t1, t4)
        R['info_vigia_muestras'] = len(log)
        concluyente = concluyente and cubre(log, t1, t2) and cubre(log, t2, t3) and cubre(log, t3, t4)
        # otra pantalla: sí sale (Progreso o, si ahí no hace falta, Tu plata: las dos siguen más abajo a 390×664 con estos datos)
        otra = {}
        for tab in ('progress', 'savings'):
            await ir(pg, tab); otra[tab] = await esperar_pildora(pg, 2500)
            if otra[tab]: break
        R['otra_pantalla'] = otra
        R['ok_en_otra_pantalla_sale'] = any(otra.values())
        R['errores'] = errs
        return R, concluyente, TIEMPO
    finally:
        await ctx.close()


async def caso(nueva):
    return await con_reintentos(nueva, intento)

if __name__ == '__main__':
    correr('l21', caso)
