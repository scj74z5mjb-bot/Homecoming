"""y02-ingles · spec 6s.3 (inglés, regla 7): el atajo en inglés, tal cual la tabla, con su número.

Qué mide, con la app en inglés («reducir movimiento», 390 × 844):
  a) «How does this screen work?» en Deudas: «1 of 3» Your plan, «2 of 3» Which one goes first, «3 of 3» «Shortcut for “I paid”» con
     «In the list, swipe a debt to the left and tap “I paid”. Swiping alone records nothing.» y «Done»;
  b) con ₡0 de más: «1 of 2» Your plan, «2 of 2» el atajo.
Comillas: “ ” (U+201C, U+201D), como en la tabla de 6s.3. Con la v7.70 falla: no hay atajo.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7701 import TX, base, sin_extra, ir, como_funciona, pasos, revisar_pasos, de, tx_app, solo_este  # noqa: E402

ATAJO = TX['en']['ct_debts3_t']


async def caso(nueva):
    R = {}
    for k, est, n in (('a_en', base(lang='en'), 3), ('b_en_cero_de_mas', sin_extra(lang='en'), 2)):
        ctx, pg, errs = await nueva(est=est, reducir=True)
        T1, T2 = await tx_app(pg, 'ct_debts1_t'), await tx_app(pg, 'ct_debts2_t')
        R[f'ok_control_{k}_ingles'] = T1 == 'Your plan'
        await ir(pg, 'debts')
        R[f'ok_control_{k}_abre'] = await como_funciona(pg)
        esp = [(de(1, 3, 'en'), T1), (de(2, 3, 'en'), T2), (de(3, 3, 'en'), ATAJO)] if n == 3 else [(de(1, 2, 'en'), T1), (de(2, 2, 'en'), ATAJO)]
        await revisar_pasos(R, k, pg, await pasos(pg), esp, 'en')
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('y02-ingles', caso)
