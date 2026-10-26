"""l22 · CONTROL de D2 (spec 6l S y 6l G), cambiado en la v7.66.2 (spec 6r.2; Wilmer, 26 oct, 09:13:09Z: «quiero que quitemos la opción de mas
abajo»; 09:37:05Z: «Léelo como el pill flotador que dice mas abajo o algo así, está de más»). Antes pedía «bajar la esconde y subir la trae»
y «"Más abajo" se queda como está»; ahora la píldora no sale nunca.
Deudas a 390×664: no sale al abrir (3 s), ni al bajar, ni al volver arriba; en Hoy recién salida de la bienvenida a 390×844 tampoco (6m.1 m, v7.64).
Con la v7.66.1 falla: sale en Deudas y vuelve al subir."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l04 import DEUDAS


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(W=390, H=664, reloj='2026-10-06T10:00:00-06:00')
    try:
        await inyectar(pg, estado(DEUDAS, payday=24, budget=520000, salary=1450000, essentials=800000))
        await ir(pg, 'debts')
        R['ok_deudas_no_sale_al_abrir'] = await esperar_pildora(pg, 3000) is None
        await pg.mouse.move(195, 300); await pg.mouse.wheel(0, 300); await esperar(pg, 500)
        R['scroll'] = await pg.evaluate("()=>scrollY")
        R['ok_control_la_pagina_baja'] = R['scroll'] > 24
        R['ok_bajando_no_sale'] = await pildora(pg) is None
        await pg.evaluate("()=>window.scrollTo(0,0)")
        R['ok_subir_no_la_trae'] = await esperar_pildora(pg, 2000) is None
        R['errores'] = errs
    finally:
        await ctx.close()
    ctx, pg, errs = await nueva(W=390, H=844, reloj='2026-10-02T10:00:00-06:00')
    try:
        await bienvenida(pg, '2500000', '150000', '600000')
        await ir(pg, 'today')
        R['ok_hoy_nuevo_no_sale'] = await esperar_pildora(pg) is None
        R['errores_hoy'] = errs
    finally:
        await ctx.close()
    return R

if __name__ == '__main__':
    correr('l22', caso)
