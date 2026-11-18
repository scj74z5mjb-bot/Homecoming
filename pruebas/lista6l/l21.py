"""l21 · D2 (spec 6l S), cambiado en la v7.66.2 (spec 6r.2; Wilmer, 26 oct, 09:13:09Z: «quiero que quitemos la opción de mas abajo»):
«Más abajo» no sale nunca. Antes pedía: «"Más abajo" se va sola a los 6,5 s y no vuelve en esa pantalla» (salía, seguía a los 5 s y se iba a los 7,6).
Deudas a 390×664 con tres deudas: control, la página sigue más abajo con botones fuera de la vista (donde antes salía); el vigía (reloj de la
página, cada 50 ms) no la ve ni la toca en 8,6 s, ni al bajar y subir, ni al cambiar el tema, ni al cambiar el tamaño; en Progreso y en Tu plata
tampoco sale. Si la máquina no deja mirar las ventanas enteras, se repite (hasta 3 veces) y si no, sale «inconcluso».
Con la v7.66.1 falla: sale a los ~0,2 s en Deudas."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l04 import DEUDAS

TIEMPO = {'ok_no_sale_en_8_6s', 'ok_no_sale_al_bajar_y_subir', 'ok_no_sale_al_cambiar_el_tema', 'ok_no_sale_al_cambiar_el_tamano'}
SIGUE = """()=>{const tb=document.querySelector('.tabs'),vb=innerHeight-(tb?tb.getBoundingClientRect().height:0);
  return document.documentElement.scrollHeight-(scrollY+innerHeight)>=24&&[...document.querySelectorAll('#view button,#view [data-action]')].some(e=>{const q=e.getBoundingClientRect();return q.width>0&&q.bottom>vb+1})}"""


async def intento(nueva):
    R = {}
    ctx, pg, errs = await nueva(W=390, H=664, reloj='2026-10-06T10:00:00-06:00')
    try:
        await inyectar(pg, estado(DEUDAS, payday=24, budget=520000, salary=1450000, essentials=800000))
        await vigia(pg)
        await ir(pg, 'debts')
        t0 = await hora_pagina(pg)
        R['ok_control_deudas_sigue_con_botones_abajo'] = await pg.evaluate(SIGUE)
        await esperar_hora(pg, t0 + 8700)
        log = await bitacora(pg)
        R['ok_no_sale_en_8_6s'] = siempre(log, t0, t0 + 8600, vis=0, toca=0)
        concluyente = cubre(log, t0, t0 + 8600)
        t1 = await hora_pagina(pg)
        await pg.mouse.move(195, 300); await pg.mouse.wheel(0, 300); await esperar(pg, 500)
        await pg.evaluate("()=>window.scrollTo(0,0)"); await esperar(pg, 1500)
        t2 = await hora_pagina(pg)
        # v7.114 · spec 6bq.5b 3 (M3): con las pestañas no hay botón del tema arriba; se cambia en Ajustes › Tema, con toques, y se vuelve a Deudas (antes: toque en 'header [data-action=theme]')
        oscuro = await pg.evaluate("()=>isDark()")
        R['ok_control_sin_boton_del_tema_arriba'] = await pg.evaluate("()=>(e=>!e||e.getClientRects().length===0)(document.querySelector('header [data-action=theme]'))")
        await pg.click('header [data-action=settings]'); await esperar(pg, 500)
        await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=app] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla app (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open [data-action=set-f][data-k=theme]'); await esperar(pg, 500)
        await pg.click('#sheet [data-action=theme-set][data-t=%s]' % ('light' if oscuro else 'dark')); await esperar(pg, 400)
        await pg.click('#sheet [data-action=set-back]'); await esperar(pg, 500)
        await pg.click('#sheet.open .set-back [data-action=sheet-back]'); await esperar(pg, 500)   # fila 45 (6v8.40): la hoja del tema vuelve a «Preferencias»; su «Atrás», a Ajustes
        await pg.click('[data-action=set-close]'); await esperar(pg, 1600)
        R['ok_control_el_tema_cambio_y_sigue_en_deudas'] = await pg.evaluate("()=>isDark()") != oscuro and await pg.evaluate("()=>tab==='debts'&&!setScr&&!sheetOpen()")
        t3 = await hora_pagina(pg)
        await pg.set_viewport_size({'width': 390, 'height': 700}); await esperar(pg, 600)
        await pg.set_viewport_size({'width': 390, 'height': 664}); await esperar(pg, 1600)
        t4 = await hora_pagina(pg)
        log = await bitacora(pg)
        R['ok_no_sale_al_bajar_y_subir'] = siempre(log, t1, t2, vis=0, toca=0)
        R['ok_no_sale_al_cambiar_el_tema'] = siempre(log, t2, t3, vis=0, toca=0)
        R['ok_no_sale_al_cambiar_el_tamano'] = siempre(log, t3, t4, vis=0, toca=0)
        R['info_vigia_muestras'] = len(log)
        concluyente = concluyente and cubre(log, t1, t2) and cubre(log, t2, t3) and cubre(log, t3, t4)
        otra = {}
        for tab in ('progress', 'savings'):
            await ir(pg, tab); otra[tab] = await esperar_pildora(pg, 2500)
        R['otra_pantalla'] = otra
        R['ok_en_otra_pantalla_tampoco_sale'] = not any(otra.values())
        R['errores'] = errs
        return R, concluyente, TIEMPO
    finally:
        await ctx.close()


async def caso(nueva):
    return await con_reintentos(nueva, intento)

if __name__ == '__main__':
    correr('l21', caso)
