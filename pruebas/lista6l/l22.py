"""l22 · CONTROL de D2 (spec 6l S y 6l G): «Antes de eso, bajar la esconde y subir la trae, como hoy.» y «"Más abajo" se queda como está» (en Hoy ya no: 6m.1 m, v7.64).
Deudas a 390×664: la píldora sale (y en Hoy recién salida de la bienvenida a 390×844 ya no sale: 6m.1 m, v7.64); en Deudas, antes de los 6 s (reloj de la página), bajar la
página la esconde y volver arriba la trae. Que todo pase antes de los 6 s no es una clave: es la condición para que la medida valga
(crítica: con «ok_antes_de_6_5s» una máquina lenta hacía fallar el control). Si no se alcanza, se repite (hasta 3 veces) y si no, sale
«inconcluso». Pasa con v7.55 y tiene que seguir pasando."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l04 import DEUDAS

TIEMPO = {'ok_bajar_la_esconde', 'ok_subir_la_trae'}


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
        await pg.mouse.move(195, 300); await pg.mouse.wheel(0, 300); await esperar(pg, 500)
        R['scroll'] = await pg.evaluate("()=>scrollY")
        R['ok_bajar_la_esconde'] = R['scroll'] > 24 and await pildora(pg) is None
        t_sube = await hora_pagina(pg)
        await pg.evaluate("()=>window.scrollTo(0,0)")
        r = await esperar_pildora(pg, 2000)
        t_fin = await hora_pagina(pg)
        R['ok_subir_la_trae'] = r is not None
        R['info_segundos_desde_que_salio'] = round((t_fin - tv) / 1000, 2)
        # vale si volvió antes de los 6 s, o si no volvió habiendo tenido al menos 2 s antes de los 6 s para hacerlo
        concluyente = (t_fin - tv < 6000) if r is not None else (t_sube - tv < 4000)
        R['errores'] = errs
    finally:
        await ctx.close()
    if not concluyente:
        return R, False, TIEMPO
    ctx, pg, errs = await nueva(W=390, H=844, reloj='2026-10-02T10:00:00-06:00')
    try:
        await bienvenida(pg, '2500000', '150000', '600000')
        await ir(pg, 'today')
        # v7.64, 6m.1 m («Que se vaya», Wilmer, 19 oct, 21:31:00Z): en Hoy la píldora ya no sale; antes se pedía que saliera
        R['ok_hoy_nuevo_no_sale'] = await esperar_pildora(pg) is None
        R['errores_hoy'] = errs
    finally:
        await ctx.close()
    return R, True, TIEMPO


async def caso(nueva):
    return await con_reintentos(nueva, intento)

if __name__ == '__main__':
    correr('l22', caso)
