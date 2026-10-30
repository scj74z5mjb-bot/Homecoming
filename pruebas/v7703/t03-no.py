"""t03-no · spec 6t.6 «No, es el mismo»: no guarda nada y vuelve a la hoja del gasto como estaba (la pila de hojas de 6e8, closeSheet()).

390 × 844, español, de día. Riteve marcado el 28 oct 2026 con «El que pasó» (sin next) y Marchamo sin pagar; relojes 15 dic 2026 y 20 ago 2027.
Antes de tocar «Ya lo pagué»: el texto de la hoja del gasto y todo lo guardado (localStorage).
«Ya lo pagué» → la pregunta → «No, es el mismo»:
  · lo guardado es el mismo de antes, entero (no solo el gasto);
  · no sale el aviso (ni yv_paid_toast ni otro);
  · se ve la hoja del gasto con el mismo texto de antes, con «Ya lo pagué» y sin la pregunta; la cajita «Apartá al mes» sigue en ₡1,208;
  · UN toque al fondo cierra la hoja (la pregunta no queda en la pila) y no cambia lo guardado;
  · la cuenta no cambió (modelo de v7702: «Gastos del año» −₡18,708, lo que te queda, arriba, Hoy, la lista).
  · otra vez «Ya lo pagué»: la pregunta vuelve a salir (con «No» no se apagó para siempre).
Con la v7.70.1 y la v7.70.2 falla (no hay pregunta).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (RIT_PASO, NO_ES, est_con, reloj, fecha, modelo_pregunta, ir, abrir_gasto, hoja, es_otra, algo_de_otra,  # noqa: E402
                    tocar_ya_lo_pague, tocar_boton, guardado, vaciar_aviso, aviso, hoja_apartar, revisar_cuenta, textos,
                    un_toque, hoja_abierta, money, solo_este, en_la_lista_anual)

CASOS = [('a_15dic26', '2026-12-15'), ('b_20ago27', '2027-08-20')]


async def una(R, k, nueva, dia):
    est = est_con(RIT_PASO)
    hoy = fecha(reloj(dia))
    R[f'ok_control_{k}_modelo_pregunta'] = modelo_pregunta(est['yearly'][1], hoy)
    ctx, pg, errs = await nueva(est=est, reloj=reloj(dia))
    TX = await textos(pg)
    await ir(pg, 'savings')
    await abrir_gasto(pg, 'rv')
    h0 = await hoja(pg)
    s0 = await guardado(pg)
    R[f'ok_control_{k}_ofrece_ya_lo_pague'] = bool(h0) and h0['ya_lo_pague'] and not h0['todavia_no']
    await tocar_ya_lo_pague(pg, 'rv')
    h1 = await hoja(pg)
    R[f'ok_{k}_pregunta_sale'] = es_otra(h1)
    await vaciar_aviso(pg)
    R[f'ok_{k}_toca_no'] = es_otra(h1) and await tocar_boton(pg, NO_ES)
    s2 = await guardado(pg)
    if s0 != s2:
        R[f'info_{k}_cambio_guardado'] = {kk: [s0.get(kk), (s2 or {}).get(kk)] for kk in set(s0 or {}) | set(s2 or {}) if (s0 or {}).get(kk) != (s2 or {}).get(kk)}
    R[f'ok_{k}_nada_guardado'] = s0 is not None and s2 == s0
    av = await aviso(pg)
    R[f'info_{k}_aviso'] = av
    R[f'ok_{k}_sin_aviso'] = not av
    h2 = await hoja(pg)
    R[f'info_{k}_hoja'] = {'antes': (h0 or {}).get('texto', '')[:220], 'despues': (h2 or {}).get('texto', '')[:220]}
    R[f'ok_{k}_vuelve_a_la_hoja_del_gasto_como_estaba'] = bool(h0) and bool(h2) and h2['texto'] == h0['texto'] and h2['ya_lo_pague'] and not h2['todavia_no']
    R[f'ok_{k}_sin_la_pregunta'] = bool(h2) and not algo_de_otra(h2)
    R[f'ok_{k}_hoja_apartar_1208'] = await hoja_apartar(pg) == money(1208)
    await un_toque(pg)
    h3 = await hoja(pg)
    # v7.82 · spec 6w.7 y 6e8: la hoja del gasto se abre desde la lista de los gastos del año (#yrSee), así que UN toque vuelve a esa lista
    # (no a la pregunta ni a la hoja del gasto); un segundo toque deja Tu plata sin hojas.
    lista = await en_la_lista_anual(pg)
    await un_toque(pg)
    R[f'ok_{k}_un_toque_cierra'] = lista and not await hoja_abierta(pg)
    R[f'ok_{k}_un_toque_no_trae_la_pregunta'] = not algo_de_otra(h3)
    R[f'ok_{k}_un_toque_no_cambia_lo_guardado'] = await guardado(pg) == s0
    M, _ = await revisar_cuenta(R, f'{k}_despues', pg, est, hoy, TX)
    R[f'ok_control_{k}_modelo_18708'] = M['yr'] == 18708
    await abrir_gasto(pg, 'rv')
    await tocar_ya_lo_pague(pg, 'rv')
    R[f'ok_{k}_otra_vez_pregunta'] = es_otra(await hoja(pg))
    R[f'errores_{k}'] = errs
    await ctx.close()


async def caso(nueva):
    R = {}
    for k, dia in CASOS:
        await una(R, k, nueva, dia)
    return R


if __name__ == '__main__':
    solo_este('t03-no', caso)
