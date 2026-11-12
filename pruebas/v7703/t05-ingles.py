"""t05-ingles · spec 6t.6 «Inglés (regla 7)»: los textos en inglés y la paridad del diccionario.

390 × 844, en inglés (S.lang = 'en'), de día. Riteve marcado el 28 oct 2026 con «El que pasó», reloj 15 dic 2026.
  · el diccionario tiene yv_again_q, yv_again_yes y yv_again_no en I18N.es y en I18N.en (las claves que nombra 6t.6); yv_again_yes y
    yv_again_no dicen lo de 6t.6 en los dos idiomas; yv_again_q es distinta en los dos;
  · «I already paid it» → la línea exacta «You already marked Sep 2026 as paid on October 28, 2026. Is this a new payment?» ({month} de
    months_abbr en inglés, «Sep»; {date} de fmtLong en inglés) y los botones «Yes, it's new» / «No, same one» (el inglés de 6bh.5, v7.109, que
    reemplaza el de 6t.6; está en _v7703.py); nada del español de 6t.6 en la hoja;
  · «Yes, it's new»: guarda paid = hoy sin next, el aviso en inglés (yv_paid_toast) y la hoja del gasto dice «Paid ✓».
El apóstrofo se compara sin distinguir ' de ’ (6t.6 escribe «it's»; cualquiera de los dos es la misma frase).
Con la v7.70.1 y la v7.70.2 falla (no hay pregunta ni claves).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (RIT_PASO, LINEA_EN, SI_EN, NO_EN, SI_ES, NO_ES, LINEA_ES, est_con, reloj, ir, abrir_gasto, hoja, es_otra, norm,  # noqa: E402
                    tocar_ya_lo_pague, tocar_boton, guardado_js, vaciar_aviso, aviso, tx_app, solo_este)

DIA = '2026-12-15'


async def caso(nueva):
    R = {}
    est = est_con(RIT_PASO, lang='en')
    ctx, pg, errs = await nueva(est=est, reloj=reloj(DIA))
    D = await pg.evaluate("()=>Object.fromEntries(['yv_again_q','yv_again_yes','yv_again_no'].map(k=>[k,[(I18N.es||{})[k]||null,(I18N.en||{})[k]||null]]))")
    R['info_diccionario'] = D
    R['ok_claves_en_los_dos_idiomas'] = all(D[k][0] and D[k][1] for k in D)
    R['ok_yes_no_como_6t6'] = (norm(D['yv_again_yes'][0]) == SI_ES and norm(D['yv_again_no'][0]) == NO_ES
                               and norm(D['yv_again_yes'][1]) == SI_EN and norm(D['yv_again_no'][1]) == NO_EN)
    R['ok_q_distinta_en_los_dos'] = bool(D['yv_again_q'][0]) and bool(D['yv_again_q'][1]) and D['yv_again_q'][0] != D['yv_again_q'][1]
    await ir(pg, 'savings')
    await abrir_gasto(pg, 'rv')
    R['ok_control_ofrece_i_already_paid_it'] = await tocar_ya_lo_pague(pg, 'rv')
    h = await hoja(pg)
    R['info_pregunta'] = h and {'texto': h['texto'][:300], 'botones': [b['texto'] for b in h['botones']]}
    R['ok_pregunta_sale_en_ingles'] = es_otra(h, LINEA_EN, SI_EN, NO_EN)
    R['ok_linea_exacta'] = bool(h) and LINEA_EN in h['texto']
    R['ok_sin_espanol'] = bool(h) and not any(x in h['texto'] for x in (LINEA_ES, SI_ES, NO_ES, 'Ya anotaste', '¿Es otro pago?', 'Gasto del año'))
    await vaciar_aviso(pg)
    R['ok_toca_yes'] = es_otra(h, LINEA_EN, SI_EN, NO_EN) and await tocar_boton(pg, SI_EN)
    g = await pg.evaluate(guardado_js('rv'))
    R['info_guardado'] = g
    R['ok_guardado_paid_hoy_sin_next'] = bool(g) and g.get('paid') == DIA and 'next' not in g
    esp = await tx_app(pg, 'yv_paid_toast', name='Riteve')
    av = await aviso(pg)
    R['info_aviso'] = [av, esp]
    R['ok_aviso_en_ingles'] = bool(esp) and av == esp and esp.startswith('Done')
    h2 = await hoja(pg)
    R['ok_hoja_dice_paid'] = bool(h2) and h2['todavia_no'] and 'Paid ✓' in h2['texto']
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t05-ingles', caso)
