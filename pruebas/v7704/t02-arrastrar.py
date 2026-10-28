"""t02-arrastrar · spec 6t.8 punto 2: cerrar «¿Pagaste todo?» ARRASTRANDO LA HOJA HACIA ABAJO es lo mismo que «No, me falta pagar».

El arrastre es un dedo de verdad en Chromium (Input.dispatchTouchEvent de CDP, como tui/_tui.py dedo_arrastre), desde la manija de arriba
de #sheet. No es el iPhone: el arrastre real de Safari no se comprueba aquí.
  a) «tarjeta», arrastre de 260 px → como t01 a (un pago igual al de «No», aviso, ninguna hoja, «Tu mes», Deshacer).
  b) «pagos», arrastre de 260 px → como t01 b (vuelve a «Pagos de este mes» al día).
  c) control (pasa con las dos versiones): un arrastre corto, de 40 px, no cierra la hoja → la pregunta sigue, nada guardado, sin aviso;
     después «No» guarda un pago (la pregunta seguía viva: el arrastre corto no la gastó).
Con la v7.70.3 fallan a y b: el arrastre vuelve a «Ya pagué» sin guardar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7704 import (un_cierre, abrir_pregunta, arrastrar, estado_pantalla, guardado, registros, boton_pregunta, esperar, esperado,  # noqa: E402
                    pagos_de, ESC, NO, solo_este)


async def caso(nueva):
    R = {}
    await un_cierre(R, 'a_tarjeta', nueva, 'tarjeta', 'arrastrar')
    await un_cierre(R, 'b_pagos', nueva, 'pagos', 'arrastrar')
    # c) control: el arrastre corto no cierra
    ctx, pg, errs, est = await abrir_pregunta(R, 'c_corto', nueva, 'tarjeta')
    if R['ok_control_c_corto_pregunta_sale']:
        await arrastrar(pg, dy=40)
        P = await estado_pantalla(pg)
        R['info_c_corto_despues'] = P
        R['ok_control_c_corto_la_pregunta_sigue'] = P.get('pregunta_en_pantalla') is True and P.get('hoja_abierta') is True
        R['ok_control_c_corto_nada_guardado'] = registros(await guardado(pg)) == [] and not P.get('aviso')
        ok = await boton_pregunta(pg, NO)
        if ok:
            await pg.click('[data-v7704="1"]'); await esperar(pg, 900)
        R['ok_control_c_corto_no_despues_guarda_uno'] = ok and pagos_de(await guardado(pg)) == esperado(ESC['tarjeta'])
    R['errores_c_corto'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t02-arrastrar', caso)
