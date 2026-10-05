"""l03 · CONTROL del arreglo 2 (spec 6l S): «Donde se escribe el día (el campo y la fila «Día de pago» de Ajustes) se ve el dato, 31.»
2 de noviembre de 2026, una tarjeta del 31 y el día de pago 31. En el formulario («Cambiar» desde su hoja) el campo del día dice 31; la fila
«Día de pago» de Ajustes dice 31 y su hoja chica trae 31. Abrir el formulario y guardar sin tocar no cambia el dato: el 2 de diciembre la fila
de Deudas vuelve a decir «toca pagar el 31» (el dato guardado sigue en 31). Además (crítica: nadie lo probaba), el campo del día del paso 1 de
Armá tu plan, al tocar una deuda ya anotada del 31 para corregirla, también trae 31. Pasa con v7.55 y tiene que seguir pasando."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l28 import tocar_anotada

DEUDAS = [deuda('t31', 'Tarjeta Roja', 'card', 400000, 20000, 31, apr=30)]


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-11-02T10:00:00-06:00', reducir=True)
    await inyectar(pg, estado(DEUDAS, payday=31, budget=60000))
    await abrir_deuda(pg, 't31')
    await pg.click('#sheet [data-action=edit]'); await esperar(pg, 500)
    R['campo_dia'] = await valor_campo(pg, 'Día que toca pagar')
    R['ok_campo_dice_31'] = R['campo_dia'] == '31'
    # guardar sin tocar
    R['ok_guardo'] = await boton_texto(pg, 'Guardar', '#sheet')
    await cerrar_hoja(pg)
    await abrir_ajustes(pg)
    R['fila_dia_de_pago'] = await fila_ajustes(pg, 'Día de pago')
    R['ok_ajustes_fila_31'] = bool(R['fila_dia_de_pago']) and re.fullmatch(r'Día de pago\s*31', R['fila_dia_de_pago']) is not None
    R['ok_abre_hoja_chica'] = await tocar_fila_ajustes(pg, 'Día de pago')
    R['campo_pago'] = await valor_campo(pg, 'Día de pago')
    R['ok_hoja_chica_31'] = R['campo_pago'] == '31'
    await cerrar_hoja(pg)
    key = await la_key(pg)
    guardado = await pg.evaluate("(k)=>localStorage.getItem(k)", key)
    R['errores'] = errs; await ctx.close()
    # diciembre (31 días): el mismo dato vuelve a decir 31
    ctx, pg, errs = await nueva(reloj='2026-12-02T10:00:00-06:00', reducir=True)
    await inyectar(pg, json.loads(guardado))
    R['fila_diciembre'] = await fila_de(pg, 'Tarjeta Roja')
    R['ok_diciembre_31'] = bool(R['fila_diciembre']) and re.search(r'toca pagar el 31\b', R['fila_diciembre']) is not None
    R['errores_dic'] = errs; await ctx.close()
    # Armá tu plan, paso 1: corregir una deuda ya anotada del 31 (2 de noviembre): el campo trae el dato, 31
    ctx, pg, errs = await nueva(reloj='2026-11-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '100000', '50000', '900000')
    await abrir_armar_plan(pg)
    await anotar_wiz(pg, dict(tipo='card', nombre='Tarjeta Roja', saldo=400000, tasa=30, minimo=20000, dia=31))
    R['ok_wiz_toco_la_anotada'] = await tocar_anotada(pg, 'Tarjeta Roja')
    R['wiz_campo_dia'] = await pg.input_value('#wDue') if await pg.locator('#wDue').count() else None
    R['ok_wiz_campo_dice_31'] = R['wiz_campo_dia'] == '31'
    R['errores_wiz'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    correr('l03', caso)
