"""l19 · D7, la siguiente compra (spec 6l S), en Deudas: después de guardar una compra a cuotas con «+ Agregar una deuda», la próxima vez que
tocás «+ Agregar una deuda» la hoja ya viene con «Compra a cuotas» elegido y sus cajas a la vista."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l18 import ZAPATOS


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '100000', '50000', '900000')
    await nueva_deuda_deudas(pg)
    R['tipo_al_empezar'] = await tipo_elegido(pg, '#dType')
    await guardar_deuda_deudas(pg, ZAPATOS)
    R['ok_guardo_zapatos'] = await fila_de(pg, 'Zapatos') is not None
    await nueva_deuda_deudas(pg)
    R['tipo_siguiente'] = await tipo_elegido(pg, '#dType')
    R['ok_siguiente_viene_como_cuotas'] = R['tipo_siguiente'] == 'Compra a cuotas'
    R['ok_cajas_de_cuotas'] = await pg.evaluate(visible_js('#dLeft')) and not await pg.evaluate(visible_js('#dBal'))
    await cerrar_hoja(pg)
    R['errores'] = errs; await ctx.close(); return R

if __name__ == '__main__':
    correr('l19', caso)
