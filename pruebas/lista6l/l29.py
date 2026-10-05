"""l29 · CONTROL de D2 (spec 6l S): «se va sola a los 6,5 s y no vuelve en ESA pantalla»: el reloj de una pantalla no acorta la píldora de otra.
Propuesta del crítico (c08). Deudas a 390×664: la píldora sale; a los 2 s, Progreso: sale ahí y, 5 s después de salir en Progreso (cuando el
reloj de Deudas ya habría llegado a 6,5 s), sigue ahí. Reloj de la página (vigía de _comun.py); vale solo si se entró a Progreso entre 1,7 y
6 s después de que salió en Deudas (si no, se repite hasta 3 veces y si no, «inconcluso»). Pasa con v7.55; atrapa un único temporizador que
esconde la píldora de la pantalla en la que estés."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l04 import DEUDAS

TIEMPO = {'ok_progreso_sigue_a_los_5s'}


async def intento(nueva):
    R = {}
    ctx, pg, errs = await nueva(W=390, H=664, reloj='2026-10-06T10:00:00-06:00')
    try:
        await inyectar(pg, estado(DEUDAS, payday=24, budget=520000, salary=1450000, essentials=800000))
        await vigia(pg)
        await ir(pg, 'debts')
        td = await esperar_que_salga(pg, 'debts')
        R['ok_sale_en_deudas'] = td is not None
        if td is None:
            R['errores'] = errs; return R, True, TIEMPO
        await esperar_hora(pg, td + 2000)
        await ir(pg, 'progress')
        tp = await esperar_que_salga(pg, 'progress', desde=td, max_ms=2500)
        R['ok_sale_en_progreso'] = tp is not None
        if tp is None:
            R['errores'] = errs; return R, True, TIEMPO
        R['info_segundos_de_deudas_a_progreso'] = round((tp - td) / 1000, 2)
        await esperar_hora(pg, tp + 5300)
        log = await bitacora(pg)
        R['vigia_en_progreso'] = resumen(log, tp, tp, tp + 5300)
        R['ok_progreso_sigue_a_los_5s'] = siempre(log, tp + 4800, tp + 5200, vis=1)
        concluyente = cubre(log, tp + 4800, tp + 5200) and 1700 < tp - td < 6000
        R['errores'] = errs
        return R, concluyente, TIEMPO
    finally:
        await ctx.close()


async def caso(nueva):
    return await con_reintentos(nueva, intento)

if __name__ == '__main__':
    correr('l29', caso)
