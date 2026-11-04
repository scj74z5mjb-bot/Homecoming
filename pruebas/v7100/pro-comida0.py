"""v7100/pro-comida0.py · spec 6az.4 paso 2: «La cajita de Comida (o la primera cajita, si Comida no tiene monto)».

Como pro-primera, pero Comida se guarda en 0 (Casa 300,000, Pasajes 100,000, Familia 60,000, Gustitos 90,000). En el paso 2 (pro_t2_t) el
marco es la primera cajita (#bgCard [data-g] la primera, que es Casa y tiene monto), no la de Comida.
  · ok_*_sale, ok_*_p2_texto   sale el recorrido y su paso 2 dice pro_t2_t / pro_t2_b
  · ok_*_p2_primera            el marco del paso 2 es la primera cajita
  · ok_control_*               Comida quedó en 0 y la primera cajita no es la de Comida
A 320 y 390 en español y a 440 en inglés, de día. Uso: python v7100/pro-comida0.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import (abrir, est_base, ir, sale, recorrer, ilumina, resumen, norm, guardar_grupos, TX, ok, combos, correr_uno)  # noqa: E402

MONTOS = {'casa': '300000', 'comida': '0', 'pasajes': '100000', 'familia': '60000', 'gustos': '90000'}


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in [(320, 568, 'light', 'es'), (390, 844, 'light', 'es'), (440, 956, 'light', 'en')]:
        k = f'{W}_{tema}_{lang}'
        if os.environ.get('V7100_COMBOS') and k not in os.environ['V7100_COMBOS']:
            continue
        ctx, pg, errs = await abrir(b, W, H, est_base(), tema, lang)
        try:
            await ir(pg, 'savings')
            await guardar_grupos(pg, MONTOS)
            p0 = await sale(pg)
            c = await pg.evaluate("""()=>{const g=S.pro&&S.pro.grp||[],f=document.querySelector('#bgCard [data-g]');
              return {comida:(g.find(x=>x.id==='comida')||{}).a,primera:f?f.getAttribute('data-g'):null}}""")
            ok(R, f'control_{k}', c['comida'] == 0 and c['primera'] not in (None, 'comida'), c)
            ok(R, f'{k}_sale', p0 is not None)
            pasos = await recorrer(pg, p0) if p0 else []
            R[f'info_{k}_pasos'] = resumen(pasos)
            p2 = pasos[1] if len(pasos) > 1 else None
            ok(R, f'{k}_p2_texto', bool(p2) and norm(p2['t']) == norm(TX[lang]['pro_t2_t']) and norm(p2['b']) == norm(TX[lang]['pro_t2_b']),
               p2 and [p2['t'], p2['b']])
            if p2:
                bien, modo = ilumina(p2, p2['obj']['primera'])
                ok(R, f'{k}_p2_primera', bien, {'modo': modo, 'marco': p2['hole'], 'primera': p2['obj']['primera']})
            else:
                ok(R, f'{k}_p2_primera', False, 'no hay paso 2')
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
    return R


if __name__ == '__main__':
    correr_uno('pro-comida0', caso)
