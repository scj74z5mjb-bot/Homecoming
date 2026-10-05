"""l27 · CONTROL del arreglo 5 (spec 6l S): «si alguna deuda VENCE el mes que viene antes del día de pago». Propuesta del crítico (c04).
Una deuda en ₡0 y una compra a cuotas terminada no vencen. Lunes 26 de octubre de 2026, te pagan el 24; las dos vivas tocan el 25 y el 26
(pagadas), y una tarjeta en ₡0 (día 5) y una compra a cuotas terminada (día 6) también tienen pago en octubre. En noviembre ninguna viva vence
antes del 24: la frase completa sigue (en español y en inglés). Pasa con v7.55; atrapa una versión que mira el día de todas las deudas,
también las que ya están en cero.
La frase se busca sin atarse a «hasta que te paguen»: D3 (v7.58, `SW_NEUTRO`) puede cambiar esas palabras; lo que se pide es el total,
«Nada más que hacer» y el día de pago."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *

DEUDAS = [deuda('d1', 'Tarjeta BAC', 'card', 480000, 55500, 25, apr=36), deuda('d2', 'Préstamo', 'loan', 6235000, 165000, 26, apr=18),
          deuda('z0', 'Tarjeta vieja', 'card', 0, 10000, 5, apr=36), deuda('c0', 'Zapatos', 'cuotas', 0, 15000, 6)]
PAGOS = [pago('p1', 'd1', '2026-10-25', 55500, 14000), pago('p2', 'd2', '2026-10-26', 165000, 96000),
         pago('p3', 'z0', '2026-10-05', 30000, 0), pago('p4', 'c0', '2026-10-06', 15000, 0)]
FRASE = {'es': re.compile(r'en total\. Nada más que hacer hasta [^.]{0,40}\bel 24\.'),
         'en': re.compile(r'in total\. Nothing else to do until [^.]{0,40}\bthe 24th\.')}


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        ctx, pg, errs = await nueva(reloj='2026-10-26T15:00:00-06:00', reducir=True, locale='es-CR' if lang == 'es' else 'en-US')
        await inyectar(pg, estado(DEUDAS, PAGOS, payday=24, budget=220500, salary=1450000, essentials=800000, lang=lang))
        c = await tarjeta_pago(pg) or {'todo': ''}
        R[f'{lang}_tarjeta'] = c['todo']
        R[f'ok_{lang}_todo_pagado'] = ('Todo lo de este mes está pagado' if lang == 'es' else 'Everything for this month is paid') in c['todo']
        R[f'ok_{lang}_frase_completa'] = FRASE[lang].search(c['todo']) is not None
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('l27', caso)
