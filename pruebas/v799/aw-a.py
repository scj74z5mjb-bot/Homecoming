"""v799/aw-a.py · spec 6aw.2 a y 6aw.5 a: una hoja con algo escrito no se cierra al arrastrar.

Desde el texto de 6aw (sin leer el código nuevo). Un dedo (TouchEvent touchstart, 10 touchmove, touchend, despachados en #sheet) baja 200 px
desde 14 px debajo del borde de arriba de la hoja. En «Ya pagué», «Anotar un pago extra», «Gasto del año» y la hoja de Casa del PRO:
  · ok_*_escrito_no_se_cierra   con un monto escrito, al soltar la hoja sigue abierta y vuelve a su lugar (top ± 2 px), con lo escrito igual
  · ok_*_sigue_al_dedo          con el dedo abajo la hoja bajó al menos 50 px (6aw.2 a: «la hoja sigue al dedo»)
  · ok_*_volver_al_de_antes     escribir y volver al valor de antes (borrar con el teclado) cuenta como nada escrito: se cierra
  · ok_pago_extra_select_*      cambiar la deuda en el select (con el foco en él, como al tocarlo) cuenta como algo escrito: no se cierra
  · ok_gasto_del_ano_nombre_*   escribir solo el nombre del gasto también cuenta
  · ok_control_*_sin_escribir_se_cierra   sin escribir nada, se cierra (como hoy; en «Anotar un pago extra» la deuda ya viene elegida y no cuenta).
                                Es también el control de que este arrastre cierra una hoja en la v7.98.
  · ok_control_pantalla_*       una pantalla (6v: «Cuánto va a cada grupo», la de una deuda) no se cierra al arrastrar, con o sin algo escrito
Antes de arrastrar se le quita el foco al campo (sin teclado de por medio: eso es aw-b). A 320, 390 y 440, de día y de noche, ES y EN.
Uso: python v799/aw-a.py ../app   (o APP=...; SOLO=aw-a)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v799 import (HOJAS, PANTALLAS, nueva, leer, abrir_hoja, arrastrar, esperar, ok, combos, cerca, correr_uno)  # noqa: E402


async def escribir(pg, sel, texto):
    await pg.click(sel); await pg.keyboard.type(texto); await esperar(pg, 150)
    v = await pg.evaluate("(s)=>document.querySelector(s).value", sel)
    await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()"); await esperar(pg, 150)
    return v


async def borrar(pg, sel):
    """Vuelve el campo a vacío con el teclado (seleccionar todo y borrar)."""
    await pg.click(sel)
    await pg.evaluate("(s)=>{const e=document.querySelector(s);e.select()}", sel)
    await pg.keyboard.press('Backspace'); await esperar(pg, 150)
    v = await pg.evaluate("(s)=>document.querySelector(s).value", sel)
    await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()"); await esperar(pg, 150)
    return v


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in combos():
        k = f'{W}_{tema}_{lang}'
        ctx, pg, errs = await nueva(b, W, H, tema, lang)
        try:
            for nom, (js, sel, monto) in HOJAS.items():
                t = f'{k}_{nom}'
                # 1. sin escribir nada: se cierra (como hoy)
                h0 = await abrir_hoja(pg, js)
                ok(R, f'control_{t}_es_hoja', h0['abierta'] and not h0['full'], h0)
                v0 = await pg.evaluate("(s)=>{const e=document.querySelector(s);return e?e.value:null}", sel)
                ok(R, f'control_{t}_campo_vacio_al_abrir', v0 == '', v0)
                await arrastrar(pg)
                h1 = await leer(pg)
                ok(R, f'control_{t}_sin_escribir_se_cierra', not h1['abierta'], h1)
                # 2. con un monto escrito: no se cierra y vuelve a su lugar
                h0 = await abrir_hoja(pg, js)
                v = await escribir(pg, sel, monto)
                h0 = await leer(pg)
                d = await arrastrar(pg)
                h1 = await leer(pg)
                v1 = await pg.evaluate("(s)=>{const e=document.querySelector(s);return e?e.value:null}", sel)
                ok(R, f'{t}_escrito_no_se_cierra', h1['abierta'] and cerca(h1['top'], h0['top'], 2) and v1 == v,
                   {'antes': h0, 'despues': h1, 'escrito': v, 'queda': v1})
                ok(R, f'{t}_sigue_al_dedo', d and d['top_con_el_dedo'] - h0['top'] >= 50, {'antes': h0['top'], 'con_el_dedo': d and d['top_con_el_dedo']})
                # 3. volver al valor de antes: cuenta como nada escrito
                if h1['abierta']:
                    vb = await borrar(pg, sel)
                    await arrastrar(pg)
                    h2 = await leer(pg)
                    ok(R, f'{t}_volver_al_de_antes_se_cierra', vb == v0 and not h2['abierta'], {'valor': vb, 'hoja': h2})
                else:
                    ok(R, f'{t}_volver_al_de_antes_se_cierra', False, 'la hoja ya se había cerrado con lo escrito')
                # 4. otros campos que cuentan
                if nom == 'pago_extra':
                    h0 = await abrir_hoja(pg, js)
                    d0 = await pg.evaluate("()=>document.querySelector('#xDebt').value")
                    # como una persona: tocar el select (foco) y elegir otra deuda
                    await pg.focus('#xDebt'); await esperar(pg, 150)
                    await pg.select_option('#xDebt', 'd2' if d0 != 'd2' else 'd1'); await esperar(pg, 300)
                    await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()"); await esperar(pg, 150)
                    h0 = await leer(pg)
                    await arrastrar(pg)
                    h1 = await leer(pg)
                    ok(R, f'{t}_select_cambiado_no_se_cierra', h1['abierta'] and cerca(h1['top'], h0['top'], 2), {'deuda_antes': d0, 'despues': h1})
                if nom == 'gasto_del_ano':
                    await abrir_hoja(pg, js)
                    await escribir(pg, '#yName', 'Marchamo')
                    h0 = await leer(pg)
                    await arrastrar(pg)
                    h1 = await leer(pg)
                    ok(R, f'{t}_nombre_escrito_no_se_cierra', h1['abierta'] and cerca(h1['top'], h0['top'], 2), h1)
            # pantallas (6v): nunca se cierran al arrastrar
            for nom, (js, sel, letra) in PANTALLAS.items():
                t = f'{k}_pantalla_{nom}'
                h0 = await abrir_hoja(pg, js)
                ok(R, f'control_{t}_es_pantalla', h0['abierta'] and h0['full'], h0)
                await arrastrar(pg)
                h1 = await leer(pg)
                ok(R, f'control_{t}_sin_escribir_no_se_cierra', h1['abierta'] and h1['full'] and cerca(h1['top'], 0, 1.5), h1)
                s = sel or '#dBal'
                if await pg.locator(s).count():
                    await pg.locator(s).first.click(); await pg.keyboard.type(letra); await esperar(pg, 150)
                    await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()")
                    await arrastrar(pg)
                    h2 = await leer(pg)
                    ok(R, f'control_{t}_con_algo_escrito_no_se_cierra', h2['abierta'] and h2['full'] and cerca(h2['top'], 0, 1.5), h2)
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
    return R


if __name__ == '__main__':
    correr_uno('aw-a', caso)
