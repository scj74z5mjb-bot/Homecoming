"""l29 · CONTROL de D2 (spec 6l S), cambiado en la v7.66.2 (spec 6r.2; Wilmer, 26 oct, 09:13:09Z: «quiero que quitemos la opción de mas abajo»).
Antes (propuesta del crítico, c08): «el reloj de una pantalla no acorta la píldora de otra» (salía en Deudas y, 5 s después de salir en Progreso,
seguía ahí). Ahora la píldora no sale nunca: el vigía (reloj de la página, cada 50 ms) no la ve en Deudas los primeros 2 s ni en Progreso los
5,3 s siguientes. Vale si la página miró esas ventanas enteras (si no, se repite hasta 3 veces y si no, «inconcluso»).
Con la v7.66.1 falla: sale en Deudas y en Progreso."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l04 import DEUDAS

TIEMPO = {'ok_no_sale_en_deudas', 'ok_no_sale_en_progreso'}


async def intento(nueva):
    R = {}
    ctx, pg, errs = await nueva(W=390, H=664, reloj='2026-10-06T10:00:00-06:00')
    try:
        await inyectar(pg, estado(DEUDAS, payday=24, budget=520000, salary=1450000, essentials=800000))
        await vigia(pg)
        await ir(pg, 'debts')
        td = await hora_pagina(pg)
        await esperar_hora(pg, td + 2000)
        await ir(pg, 'progress')
        tp = await hora_pagina(pg)
        await esperar_hora(pg, tp + 5300)
        log = await bitacora(pg)
        R['ok_no_sale_en_deudas'] = siempre(log, td, td + 2000, vis=0, toca=0)
        R['ok_no_sale_en_progreso'] = siempre(log, tp, tp + 5300, vis=0, toca=0)
        R['info_vigia_muestras'] = len(log)
        concluyente = cubre(log, td, td + 2000) and cubre(log, tp, tp + 5300)
        R['errores'] = errs
        return R, concluyente, TIEMPO
    finally:
        await ctx.close()


async def caso(nueva):
    return await con_reintentos(nueva, intento)

if __name__ == '__main__':
    correr('l29', caso)
