"""l18 · D7, la siguiente compra (spec 6l S): «Después de guardar una compra a cuotas, la siguiente ya viene como compra a cuotas.» — en Armá tu plan.
Paso 1: «Compra a cuotas» Zapatos (₡15,000 al mes, faltan 3, toca el 28) y «Guardar y agregar otra». El formulario que sigue ya tiene elegido
«Compra a cuotas» y muestra sus cajas (cuántas cuotas faltan; no el saldo ni la tasa)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *

ZAPATOS = dict(tipo='cuotas', nombre='Zapatos', minimo=15000, cuotas=3, dia=28)
ROPA = dict(tipo='cuotas', nombre='Ropa', minimo=10000, cuotas=2, dia=15)


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '100000', '50000', '900000')
    await abrir_armar_plan(pg)
    R['tipo_al_empezar'] = await tipo_elegido(pg, '#wType')
    await anotar_wiz(pg, ZAPATOS)
    R['ok_guardo_zapatos'] = 'Zapatos' in await txt(pg, '.wiz')
    R['tipo_siguiente'] = await tipo_elegido(pg, '#wType')
    R['ok_siguiente_viene_como_cuotas'] = R['tipo_siguiente'] == 'Compra a cuotas'
    R['ok_cajas_de_cuotas'] = await pg.evaluate(visible_js('#wLeft')) and not await pg.evaluate(visible_js('#wBal'))
    # y otra vez: después de la segunda compra, la tercera también
    if R['tipo_siguiente'] != 'Compra a cuotas':
        await pg.click('#wType [data-v=cuotas]'); await esperar(pg, 150)
    await anotar_wiz(pg, ROPA)
    R['tipo_tercera'] = await tipo_elegido(pg, '#wType')
    R['ok_tercera_tambien'] = R['tipo_tercera'] == 'Compra a cuotas'
    R['errores'] = errs; await ctx.close(); return R

if __name__ == '__main__':
    correr('l18', caso)
