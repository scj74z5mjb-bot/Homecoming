"""k7-pago · spec 6r.4 d: la hoja «Cuánto pago al mes» («Cambiar mi pago» en Deudas) con cajitas en vez de las dos frases con montos.

Estado: EST de _v764 (mínimos 15,000 + 40,000 + 8,000 = ₡63,000; pago al mes ₡100,000, o sea ₡37,000 de más). Modelo: total = 63,000 + lo de más.
Qué pide, a 320×568, 390×844 y 440×956 en español y a 390×844 en inglés:
  - arriba, a todo el ancho: «Tus pagos · ₡63,000 · al mes»; debajo, la pregunta sola «¿Cuánto más podés pagar?»; el campo con 37,000;
    debajo del campo: «Al mes, en total · ₡100,000»; al escribir 50,000, «₡113,000»;
  - con una sola deuda: tarjeta «Tu mínimo · ₡15,000», préstamo «Tu cuota · ₡40,000» (la regla de la frase de antes);
  - las frases de antes («Tus pagos suman…», «En total: …») ya no están;
  - celestes, sin «›», una por fila, dentro de la pantalla, nada cortado;
  - «Guardar» sigue guardando: con 50,000 de más, el pago al mes queda en ₡113,000;
  - control: la prueba ve el total cambiar (si no se escribe nada, el total sigue en ₡100,000).
Con la v7.66.1 (19f379c) falla: no hay cajitas.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import EST, deuda, esperar, estado_app, medir_cajitas, revisar_cajitas, solo_este  # noqa: E402

TX = {'es': {'pagos': 'Tus pagos', 'min': 'Tu mínimo', 'cuota': 'Tu cuota', 'mes': 'al mes', 'total': 'Al mes, en total', 'q': '¿Cuánto más podés pagar?',
             'viejas': ['Tus pagos suman', 'En total:', 'Tu mínimo es', 'Tu cuota es'], 'guardar': 'Guardar'},
      'en': {'pagos': 'Your payments', 'min': 'Your minimum payment', 'cuota': 'Your installment', 'mes': 'a month', 'total': 'Each month, in total', 'q': 'How much more can you pay?',
             'viejas': ['Your payments add up to', 'In total:', 'Your minimum payment is', 'Your installment is'], 'guardar': 'Save'}}


async def caso(nueva):
    R = {}
    for W, H, lang in ((320, 568, 'es'), (390, 844, 'es'), (440, 956, 'es'), (390, 844, 'en')):
        x = TX[lang]
        k = f'{W}_{lang}'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang))
        await pg.evaluate("()=>shBudget()"); await esperar(pg, 900)
        m = await medir_cajitas(pg, '#sheetBody')
        revisar_cajitas(R, k, m, 'celeste', [(x['pagos'], '₡63,000', x['mes']), (x['total'], '₡100,000', None)], [1, 1])
        txt = (m or {}).get('texto', '')
        R[f'ok_{k}_la_pregunta_sola'] = x['q'] in txt
        R[f'ok_{k}_sin_las_frases_de_antes'] = not any(v in txt for v in x['viejas'])
        R[f'ok_{k}_el_campo_con_lo_de_mas'] = (await pg.input_value('#bAmt')).replace(',', '') == '37000'
        R[f'ok_{k}_cajitas_arriba_y_abajo_del_campo'] = await pg.evaluate("()=>{const c=[...document.querySelectorAll('#sheetBody .cajita')],i=document.getElementById('bAmt');if(c.length<2||!i)return false;const r=i.getBoundingClientRect();return c[0].getBoundingClientRect().bottom<=r.top&&c[1].getBoundingClientRect().top>=r.bottom}")
        await pg.fill('#bAmt', '50000'); await esperar(pg, 300)
        m2 = await medir_cajitas(pg, '#sheetBody')
        R[f'ok_{k}_el_total_cambia_al_escribir'] = bool(m2) and [c['num'] for c in m2['caj']] == ['₡63,000', '₡113,000']
        R[f'ok_control_{k}_sin_escribir_el_total_era_otro'] = bool(m) and bool(m2) and [c['num'] for c in m['caj']] != [c['num'] for c in m2['caj']]
        await pg.click(f'#sheet button:has-text("{x["guardar"]}")'); await esperar(pg, 900)
        R[f'ok_{k}_guardar_guarda'] = (await estado_app(pg))['budget'] == 113000
        R[f'errores_{k}'] = errs; await ctx.close()
    # con una sola deuda: la palabra de esa deuda
    for nom, d, esp in (('tarjeta', deuda('a', 'Tarjeta BAC', 'card', 310000, 15000, 5, apr=36), '₡15,000'), ('prestamo', deuda('b', 'Préstamo', 'loan', 900000, 40000, 15, apr=20), '₡40,000')):
        for lang in ('es', 'en'):
            x = TX[lang]
            k = f'una_{nom}_{lang}'
            est = EST(lang=lang); est['debts'] = [d]; est['payments'] = []; est['budget'] = 60000
            ctx, pg, errs = await nueva(W=390, H=844, est=est)
            await pg.evaluate("()=>shBudget()"); await esperar(pg, 900)
            m = await medir_cajitas(pg, '#sheetBody')
            revisar_cajitas(R, k, m, 'celeste', [(x['min' if nom == 'tarjeta' else 'cuota'], esp, x['mes']), (x['total'], '₡60,000', None)], [1, 1])
            R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k7-pago', caso)
