"""k4-sigpaso · spec 6r.4 a, y desde la v7.101 spec 6ba.9 1 a: la hoja «Siguiente paso» (la que abre la cajita del ahorro en Tu plata). Era de cajitas celestes (6r.4 a, Wilmer, 21 oct); 6ba.9 1 a (Wilmer, 5 nov 07:41:27Z) las pasa a filas: rótulo a la izquierda, número a la derecha, raya fina arriba y abajo, mismos rótulos, números y orden.

Estado: EST de _v764 (ahorro ₡150,000, ₡20,000 al mes, lo básico ₡400,000; reloj 2 oct 2026). Modelo (spec 6n.5 e y 6e8 B, con el estado crudo):
  escalones: una semana de lo básico (400,000 × 12 ÷ 52 = 92,308), 1, 2 y 3 meses → el siguiente es ₡400,000; te faltan ⌈400,000 − 150,000⌉ = ₡250,000;
  meses = ⌈250,000 ÷ 20,000⌉ = 13 → desde el 1 de octubre de 2026, noviembre de 2027 → «Nov. 2027» (EN «Nov 2027»; con mayúscula, 6p.7).
Qué pide, a 320×568, 390×844 y 440×956 en español y a 390×844 en inglés:
  - con ahorro al mes: cuatro filas, una debajo de otra a cualquier ancho (v7.101; antes 2 × 2 y a 320 en columna): Tenés hoy · ₡150,000 / Te faltan · ₡250,000 / Ahorro al mes · ₡20,000 / Llegás · Nov. 2027;
    la frase de antes («Te faltan ₡250,000 para el siguiente paso…») ya no está;
  - sin ahorro al mes: Tenés hoy · Te faltan y la frase «El día de pago, apartá lo que puedas.»;
  - con los tres meses (ahorro ₡1,300,000): Tenés hoy · ₡1,300,000 con «3.2 meses de lo básico» / Siguiente meta · 6 meses;
  - filas sin caja, con raya fina (la última sin raya abajo cuando es lo último de la hoja: con ahorro al mes y con los tres meses; con la frase del día de pago debajo, con raya), sin «›», dentro de la pantalla, nada cortado, números en la misma columna; control: con un número corrido 14 px, la medida lo ve.
Con la v7.66.1 (19f379c) falla: la hoja solo tiene la frase. Con la v7.100 falla: son cajitas, no hay filas.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import EST, a_pestana, esperar, medir_filas, revisar_filas, control_filas, solo_este  # noqa: E402

TX = {'es': {'now': 'Tenés hoy', 'miss': 'Te faltan', 'mo': 'Ahorro al mes', 'when': 'Llegás', 'goal': 'Siguiente meta', 'six': '6 meses',
             'tip': 'El día de pago, apartá lo que puedas.', 'vieja': 'para el siguiente paso', 'nov': 'Nov. 2027', 'meses': '3.2 meses de lo básico'},
      'en': {'now': 'You have today', 'miss': 'Still to go', 'mo': 'Savings a month', 'when': 'You get there', 'goal': 'Next goal', 'six': '6 months',
             'tip': 'On payday, set aside what you can.', 'vieja': 'more for the next step', 'nov': 'Nov 2027', 'meses': '3.2 months of essentials'}}


async def abrir(pg):
    await a_pestana(pg, 'progress')   # v7.82 · spec 6w.7: la tarjeta del ahorro, con «Siguiente paso», está en Progreso
    await pg.locator('#savNext').scroll_into_view_if_needed()
    await pg.click('#savNext'); await esperar(pg, 900)


async def caso(nueva):
    R = {}
    for W, H, lang in ((320, 568, 'es'), (390, 844, 'es'), (440, 956, 'es'), (390, 844, 'en')):
        x = TX[lang]
        for nom, fund, esp in (
                ('conmes', {'balance': 150000, 'monthly': 20000}, [(x['now'], '₡150,000', None), (x['miss'], '₡250,000', None), (x['mo'], '₡20,000', None), (x['when'], x['nov'], None)]),
                ('sinmes', {'balance': 150000, 'monthly': 0}, [(x['now'], '₡150,000', None), (x['miss'], '₡250,000', None)]),
                ('cumplida', {'balance': 1300000, 'monthly': 20000}, [(x['now'], '₡1,300,000', x['meses']), (x['goal'], x['six'], None)])):
            k = f'{nom}_{W}_{lang}'
            ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, fund=dict(fund, log=[{'id': 'f1', 'date': '2026-09-10', 'amount': fund['balance']}])))
            await abrir(pg)
            m = await medir_filas(pg, '#sheetBody')
            revisar_filas(R, k, m, esp, raya_final=(nom == 'sinmes'))   # v7.101 · 6ba.9 1: las filas son lo último de la hoja con ahorro al mes y con los tres meses
            txt = (m or {}).get('texto', '')
            R[f'ok_{k}_sin_la_frase_de_antes'] = x['vieja'] not in txt
            if nom == 'sinmes':
                R[f'ok_{k}_con_la_frase_del_dia_de_pago'] = x['tip'] in txt
            if nom == 'conmes':
                R[f'ok_control_{k}_la_medida_ve_un_numero_corrido'] = await control_filas(pg, '#sheetBody')
            R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k4-sigpaso', caso)
