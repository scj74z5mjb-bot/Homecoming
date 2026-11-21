"""l04 · arreglo 5 (spec 6l S): «Con todo pagado, si alguna deuda vence el mes que viene antes del día de pago, la tarjeta dice solo
«Todo lo de este mes está pagado». No sale «Nada más que hacer…» ni el total.»
El caso de la imagen A5: lunes 26 de octubre de 2026, te pagan el 24, tres deudas que tocan el 5, el 15 y el 20, las tres pagadas en octubre.
En noviembre tocan el 5, el 15 y el 20, antes del 24: la tarjeta de Hoy dice solo el título. Lo mismo en inglés."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *

DEUDAS = [deuda('d1', 'Tarjeta BAC', 'card', 480000, 55500, 5, apr=36),
          deuda('d2', 'Préstamo del banco', 'loan', 6235000, 165000, 15, apr=18),
          deuda('d3', 'Carro', 'loan', 9003000, 215000, 20, apr=11.5)]
PAGOS = [pago('p1', 'd1', '2026-10-05', 140000, 14000), pago('p2', 'd2', '2026-10-15', 165000, 96000), pago('p3', 'd3', '2026-10-20', 215000, 86000)]


async def caso(nueva):
    R = {}
    for lang, titulo, nada, total in (('es', 'Todo lo de este mes está pagado', 'Nada más que hacer', 'en total'),
                                      ('en', 'Everything for this month is paid', 'Nothing else to do', 'in total')):
        ctx, pg, errs = await nueva(reloj='2026-10-26T10:00:00-06:00', reducir=True, locale='es-CR' if lang == 'es' else 'en-US')
        await inyectar(pg, estado(DEUDAS, PAGOS, payday=24, budget=520000, salary=1450000, essentials=800000, lang=lang))
        c = await tarjeta_pago(pg) or {'todo': '', 'cuerpo': ''}
        R[f'{lang}_tarjeta'] = c['todo']
        R[f'ok_{lang}_todo_pagado'] = titulo in c['todo']
        R[f'ok_{lang}_sin_nada_mas_que_hacer'] = nada not in c['todo']
        R[f'ok_{lang}_sin_el_total'] = total not in c['todo']
        R[f'ok_{lang}_dice_solo_el_titulo'] = c['cuerpo'] == titulo
        R[f'info_{lang}_puerta_de_la_lista'] = await pg.locator('#view .focus-card [data-action=month]').count() > 0
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('l04', caso)
