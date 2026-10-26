"""k11-paso3 · spec 6r.4 k: en Armá tu plan, paso 3 (el ahorro), «Te quedan ₡… al mes para todo lo demás.» pasa a una cajita blanca sin la caja de color.

Estado: EST de _v764 (salario ₡900,000, lo básico ₡400,000, gastos del año ₡17,500 al mes, pago ₡100,000, ahorro al mes ₡20,000). Modelo (spec 6l R,
las partes del mes): te quedan 900,000 − 400,000 − 17,500 − 100,000 − ahorro: con 20,000, ₡362,500; con 50,000, ₡332,500; con 400,000 no alcanza.
Qué pide, a 320×568, 390×844 y 440×956 en español y a 390×844 en inglés:
  - con 20,000: una cajita «Te quedan · ₡362,500 · al mes para todo lo demás» (EN «You have · ₡362,500 · left each month for everything else»),
    blanca (--card) con borde --hair, a todo el ancho, sin «›»; alrededor ya no está la caja de color (#wFundR sin fondo ni borde) ni la frase;
  - al escribir 50,000: ₡332,500 (control: el número cambia);
  - con 400,000: como antes, el aviso de que no alcanza (wz3_gap), sin cajita, y con su caja de color;
  - dentro de la pantalla, nada cortado.
Con la v7.66.1 (19f379c) falla: está la frase en la caja de color.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import EST, esperar, medir_cajitas, revisar_cajitas, solo_este  # noqa: E402

TX = {'es': {'rot': 'Te quedan', 'sub': 'al mes para todo lo demás'}, 'en': {'rot': 'You have', 'sub': 'left each month for everything else'}}
CAJA = r"""()=>{const r=document.getElementById('wFundR');if(!r)return null;const q=getComputedStyle(r);return {fondo:q.backgroundColor,borde:parseFloat(q.borderTopWidth),
 frase:[...r.querySelectorAll('p')].map(p=>p.textContent.replace(/[  ]/g,' ').trim()),texto:r.innerText.replace(/[  ]/g,' ').replace(/\s+/g,' ').trim()}}"""


async def caso(nueva):
    R = {}
    for W, H, lang in ((320, 568, 'es'), (390, 844, 'es'), (440, 956, 'es'), (390, 844, 'en')):
        x = TX[lang]
        k = f'{W}_{lang}'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang))
        await pg.evaluate("()=>{wizOpen();wiz.step=3;render()}"); await esperar(pg, 900)
        await pg.fill('#wFund', '20000'); await esperar(pg, 300)
        m = await medir_cajitas(pg, '#wFundR')
        revisar_cajitas(R, k, m, 'blanca', [(x['rot'], '₡362,500', x['sub'])], [1])
        R[f'ok_{k}_con_borde_hair'] = bool(m) and bool(m['caj']) and m['caj'][0]['borde_hair']
        c = await pg.evaluate(CAJA)
        R[f'info_{k}_caja'] = c
        R[f'ok_{k}_sin_la_caja_de_color'] = bool(c) and c['fondo'] in ('rgba(0, 0, 0, 0)', 'transparent') and c['borde'] == 0
        R[f'ok_{k}_sin_la_frase'] = bool(c) and c['frase'] == []
        await pg.fill('#wFund', '50000'); await esperar(pg, 300)
        m2 = await medir_cajitas(pg, '#wFundR')
        R[f'ok_control_{k}_el_numero_cambia_al_escribir'] = bool(m2) and [c2['num'] for c2 in m2['caj']] == ['₡332,500']
        await pg.fill('#wFund', '400000'); await esperar(pg, 300)
        m3 = await medir_cajitas(pg, '#wFundR'); c3 = await pg.evaluate(CAJA)
        R[f'info_{k}_no_alcanza'] = c3
        R[f'ok_{k}_no_alcanza_como_antes'] = bool(m3) and m3['caj'] == [] and bool(c3) and len(c3['frase']) >= 1 and c3['fondo'] not in ('rgba(0, 0, 0, 0)', 'transparent')
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k11-paso3', caso)
