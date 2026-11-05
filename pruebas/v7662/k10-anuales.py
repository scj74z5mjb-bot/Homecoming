"""k10-anuales · spec 6r.4 j: en Tu plata, la tarjeta «Gastos del año» lleva una cajita color papel «Apartá al mes · ₡… · y ninguno te agarra
desprevenido» en vez de la frase «Apartá ₡… al mes y ninguno te agarra desprevenido.».

Estado: EST de _v764 (un gasto del año: Marchamo, ₡210,000). Modelo: 210,000 ÷ 12 = ₡17,500 al mes. Con dos gastos (más Riteve, ₡14,500): 17,500 + 1,208.33
= 18,708.33 → ₡18,708.
Qué pide, a 320×568, 390×844 y 440×956 en español y a 390×844 en inglés:
  - una cajita a todo el ancho: «Apartá al mes · ₡17,500 · y ninguno te agarra desprevenido» (EN «Set aside a month · ₡17,500 · and none of them
    catches you off guard»); con dos gastos, ₡18,708;
  - la frase de antes ya no está;
  - color papel con borde --hair (dentro de una tarjeta, 6m.2 b), sin «›», del ancho de las filas de abajo, dentro de la pantalla, nada cortado;
  - sin gastos del año, la frase de siempre (yearly_empty) y ninguna cajita en la tarjeta; las filas siguen abriendo su hoja.
Con la v7.66.1 (19f379c) falla: está la frase.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import EST, a_pestana, esperar, medir_cajitas, revisar_cajitas, solo_este  # noqa: E402

# En el PRO (proto/v770), yearly_empty es la línea corta de 6q.8 5 A; la frase larga de la v7.66.1 ya no está
TX = {'es': {'rot': 'Apartá al mes', 'sub': 'y ninguno te agarra desprevenido', 'vieja': 'ninguno te agarra desprevenido.', 'vacia': 'Marchamo, Riteve, clases, regalos de diciembre.'},
      'en': {'rot': 'Set aside a month', 'sub': 'and none of them catches you off guard', 'vieja': 'none of them catches you off guard.', 'vacia': 'Car tax, inspection, school start, December gifts.'}}
ANCHO = r"""()=>{const c=document.querySelector('#yearlyCard .cajita'),f=document.querySelector('#yearlyCard .row-btn')||document.getElementById('yrSee');if(!c||!f)return false;const a=c.getBoundingClientRect(),b=f.getBoundingClientRect();return Math.abs(a.left-b.left)<=1&&Math.abs(a.right-b.right)<=1}"""


async def caso(nueva):
    R = {}
    for W, H, lang in ((320, 568, 'es'), (390, 844, 'es'), (440, 956, 'es'), (390, 844, 'en')):
        x = TX[lang]
        for nom, yearly, monto in (('uno', None, '₡17,500'), ('dos', [{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}, {'id': 'y2', 'name': 'Riteve', 'amount': 14500, 'month': 3}], '₡18,708'), ('ninguno', [], None)):
            k = f'{nom}_{W}_{lang}'
            est = EST(lang=lang)
            if yearly is not None:
                est['yearly'] = yearly
            ctx, pg, errs = await nueva(W=W, H=H, est=est)
            await a_pestana(pg, 'savings')
            m = await medir_cajitas(pg, '#yearlyCard')
            txt = (m or {}).get('texto', '')
            if monto:
                revisar_cajitas(R, k, m, 'papel', [(x['rot'], monto, x['sub'])], [1])
                R[f'ok_{k}_sin_la_frase_de_antes'] = x['vieja'] not in txt
                R[f'ok_{k}_del_ancho_de_las_filas'] = await pg.evaluate(ANCHO)
                # v7.82 · spec 6w.7: las filas están detrás de «Ver los {n} gastos del año ›» (#yrSee), que es lo que se mide de ancho arriba
                await pg.locator('#yrSee').scroll_into_view_if_needed(); await pg.click('#yrSee'); await esperar(pg, 800)
                await pg.click('#sheet .yr-rows .row-btn >> nth=0'); await esperar(pg, 800)
                R[f'ok_{k}_la_fila_abre_su_hoja'] = await pg.evaluate("()=>!!document.getElementById('yvRows')")   # v7.101 · spec 6ba.9 1 c: la hoja del gasto abre con sus datos en filas (#yvRows), ya no en cajitas (#yvCajitas)
            else:
                R[f'ok_{k}_sin_cajitas'] = bool(m) and m['caj'] == []
                R[f'ok_{k}_la_frase_de_siempre'] = x['vacia'] in txt
            R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k10-anuales', caso)
