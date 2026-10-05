"""l20 · CONTROL de D7, la siguiente compra (spec 6l S): «Después de otro tipo, no cambia.» El formulario que sigue a un préstamo, o a un préstamo
guardado después de una compra a cuotas, viene con el tipo de siempre (el mismo que trae el primer formulario), en Armá tu plan y en Deudas.
Pasa con v7.55 y tiene que seguir pasando."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l18 import ZAPATOS

PRESTAMO = dict(tipo='loan', nombre='Préstamo', saldo=500000, tasa=18, minimo=25000, dia=15)
PRESTAMO2 = dict(tipo='loan', nombre='Préstamo dos', saldo=300000, tasa=16, minimo=20000, dia=12)


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '100000', '50000', '900000')
    await abrir_armar_plan(pg)
    base = await tipo_elegido(pg, '#wType'); R['wiz_tipo_de_siempre'] = base
    await anotar_wiz(pg, PRESTAMO)
    R['ok_wiz_tras_prestamo_el_de_siempre'] = await tipo_elegido(pg, '#wType') == base
    if await tipo_elegido(pg, '#wType') != 'Compra a cuotas':
        await pg.click('#wType [data-v=cuotas]'); await esperar(pg, 150)
    await anotar_wiz(pg, ZAPATOS)
    await pg.click('#wType [data-v=loan]'); await esperar(pg, 150)
    await anotar_wiz(pg, PRESTAMO2)
    R['ok_wiz_cuotas_luego_prestamo_el_de_siempre'] = await tipo_elegido(pg, '#wType') == base
    R['errores'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '100000', '50000', '900000')
    await nueva_deuda_deudas(pg)
    base = await tipo_elegido(pg, '#dType'); R['deudas_tipo_de_siempre'] = base
    await guardar_deuda_deudas(pg, PRESTAMO)
    await nueva_deuda_deudas(pg)
    R['ok_deudas_tras_prestamo_el_de_siempre'] = await tipo_elegido(pg, '#dType') == base
    await guardar_deuda_deudas(pg, ZAPATOS)
    await nueva_deuda_deudas(pg)
    await guardar_deuda_deudas(pg, PRESTAMO2)
    await nueva_deuda_deudas(pg)
    R['ok_deudas_cuotas_luego_prestamo_el_de_siempre'] = await tipo_elegido(pg, '#dType') == base
    await cerrar_hoja(pg)
    R['ok_guardo_las_tres'] = all([await fila_de(pg, n) is not None for n in ('Préstamo', 'Zapatos', 'Préstamo dos')])
    R['errores_deudas'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('l20', caso)
