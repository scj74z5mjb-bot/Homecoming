"""t02-si · spec 6t.6 «Sí, es otro»: lo mismo que «Ya lo pagué» hoy fuera de la gracia.

390 × 844, español, de día. Riteve (₡14,500, setiembre: ₡1,208 al mes) y Marchamo (₡210,000, diciembre, sin pagar: ₡17,500 al mes).
  a_15dic26 / b_20ago27: Riteve marcado el 28 oct 2026 con «El que pasó» (sin next), relojes 15 dic 2026 y 20 ago 2027 (los del ejemplo);
  c_next25: Riteve pagado el 28 oct 2025 con «El próximo» (next = 1, cubre 2026), reloj 15 dic 2026: «Sí» tiene que BORRAR next.
Antes de tocar: la cuenta (modelo de v7702: «Tu mes», lo que te queda, arriba, Hoy, la cajita «Gastos del año» −₡18,708, la lista) y la
cajita «Apartá al mes» de la hoja (₡1,208).
«Ya lo pagué» → la pregunta → «Sí, es otro»:
  · guardado: y.paid = hoy y sin next;
  · el aviso de siempre (yv_paid_toast: «Listo: Riteve pagado ✓.»);
  · vuelve a la hoja del gasto, que dice «Pagado ✓» y ofrece «Todavía no lo pagué»; la pregunta ya no está;
  · la cajita «Apartá al mes» de la hoja dice ₡0 (6t.2, F6);
  · UN toque al fondo cierra la hoja (no queda la pregunta debajo en la pila) y no cambia lo guardado;
  · la cuenta con paid = hoy (6t.2 y 6t.5 punto 5: k = 3 o 11, cubre = Y → resta 0): «Gastos del año» −₡17,500 en «Tu mes» y en la cajita,
    lo que te queda sube ₡1,208 (arriba, Hoy), la lista dice «Pagado ✓» sin «al mes».
Con la v7.70.1 falla (no hay pregunta; en a y b, ni siquiera «Ya lo pagué»); con la v7.70.2 falla (no hay pregunta).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (RITEVE, RIT_PASO, SI_ES, LINEA_ES, est_con, reloj, fecha, modelo_pregunta, ir, abrir_gasto, hoja, es_otra, algo_de_otra,  # noqa: E402
                    tocar_ya_lo_pague, tocar_boton, guardado, guardado_js, vaciar_aviso, aviso, tx_app, hoja_apartar, revisar_cuenta, textos,
                    un_toque, hoja_abierta, money, solo_este, en_la_lista_anual)

CASOS = [('a_15dic26', '2026-12-15', RIT_PASO, LINEA_ES),
         ('b_20ago27', '2027-08-20', RIT_PASO, LINEA_ES),
         ('c_next25', '2026-12-15', dict(RITEVE, paid='2025-10-28', next=1), 'Ya anotaste el de set. 2026 el 28 de octubre de 2025. ¿Es otro pago?')]


async def una(R, k, nueva, dia, y, linea):
    est = est_con(y)
    hoy = fecha(reloj(dia))
    R[f'ok_control_{k}_modelo_pregunta'] = modelo_pregunta(est['yearly'][1], hoy)
    ctx, pg, errs = await nueva(est=est, reloj=reloj(dia))
    TX = await textos(pg)
    M, _ = await revisar_cuenta(R, f'{k}_antes', pg, est, hoy, TX)
    R[f'ok_control_{k}_antes_resta_18708'] = M['yr'] == 18708
    await abrir_gasto(pg, 'rv')
    R[f'ok_control_{k}_antes_hoja_apartar_1208'] = await hoja_apartar(pg) == money(1208)
    h0 = await hoja(pg)
    R[f'ok_control_{k}_ofrece_ya_lo_pague'] = bool(h0) and h0['ya_lo_pague'] and not h0['todavia_no']
    await vaciar_aviso(pg)
    await tocar_ya_lo_pague(pg, 'rv')
    h1 = await hoja(pg)
    R[f'ok_{k}_pregunta_sale'] = es_otra(h1, linea)
    await vaciar_aviso(pg)
    R[f'ok_{k}_toca_si'] = es_otra(h1, linea) and await tocar_boton(pg, SI_ES)
    g = await pg.evaluate(guardado_js('rv'))
    R[f'info_{k}_guardado'] = g
    R[f'ok_{k}_guardado_paid_hoy_sin_next'] = bool(g) and g.get('paid') == dia and 'next' not in g
    esp = await tx_app(pg, 'yv_paid_toast', name='Riteve')
    av = await aviso(pg)
    R[f'info_{k}_aviso'] = [av, esp]
    R[f'ok_{k}_aviso_de_siempre'] = bool(esp) and av == esp
    h2 = await hoja(pg)
    pagado = await tx_app(pg, 'yv_row_paid')
    R[f'info_{k}_hoja_despues'] = h2 and h2['texto'][:220]
    R[f'ok_{k}_vuelve_a_la_hoja_del_gasto'] = bool(h2) and h2['todavia_no'] and not h2['ya_lo_pague'] and 'Riteve' in h2['texto']
    R[f'ok_{k}_hoja_dice_pagado'] = bool(h2) and bool(pagado) and pagado in h2['texto']
    R[f'ok_{k}_sin_la_pregunta'] = bool(h2) and not algo_de_otra(h2)
    v = await hoja_apartar(pg)
    R[f'info_{k}_hoja_apartar'] = v
    R[f'ok_{k}_hoja_apartar_0'] = v == money(0)
    antes = await pg.evaluate(guardado_js('rv'))
    await un_toque(pg)
    h3 = await hoja(pg)
    despues = await pg.evaluate(guardado_js('rv'))
    R[f'info_{k}_un_toque'] = {'abierta': await hoja_abierta(pg), 'texto': (h3 or {}).get('texto', '')[:120]}
    # v7.82 · spec 6w.7 y 6e8: la hoja del gasto se abre desde la lista de los gastos del año (#yrSee), así que UN toque vuelve a esa lista
    # (no a la pregunta ni a la hoja del gasto); un segundo toque deja Tu plata sin hojas.
    lista = await en_la_lista_anual(pg)
    await un_toque(pg)
    R[f'ok_{k}_un_toque_cierra'] = lista and not await hoja_abierta(pg)
    R[f'ok_{k}_un_toque_no_trae_la_pregunta'] = not algo_de_otra(h3)
    R[f'ok_{k}_un_toque_no_cambia_lo_guardado'] = bool(antes) and antes == despues
    est['yearly'][1] = {kk: vv for kk, vv in est['yearly'][1].items() if kk != 'next'}
    est['yearly'][1]['paid'] = dia
    M, L = await revisar_cuenta(R, f'{k}_despues', pg, est, hoy, TX)
    R[f'ok_control_{k}_despues_modelo_17500'] = M['yr'] == 17500
    R[f'ok_{k}_cajita_gastos_del_anio_17500'] = (L.get('anual') or {}).get('caj') == money(17500)
    R[f'errores_{k}'] = errs
    await ctx.close()


async def caso(nueva):
    R = {}
    for k, dia, y, linea in CASOS:
        await una(R, k, nueva, dia, y, linea)
    return R


if __name__ == '__main__':
    solo_este('t02-si', caso)
