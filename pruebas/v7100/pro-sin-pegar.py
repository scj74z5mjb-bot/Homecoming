"""v7100/pro-sin-pegar.py · spec 6az.4 paso 4 («Si el botón no está, el paso no sale») con la decisión de Wilmer del 4 nov 21:19Z: en la beta
«Pegar lo del banco» no está (solo existe con window.HC_PEGAR===true). Sin la bandera, el recorrido del PRO tiene 3 pasos.

Como pro-primera, sin poner HC_PEGAR (lo que ve la beta):
  · ok_*_sale              al guardar los montos la primera vez sale el recorrido
  · ok_*_tres_pasos        3 pasos, «1 de 3» … «3 de 3»
  · ok_*_textos            pro_t1, pro_t2, pro_t3, exactos
  · ok_*_no_habla_de_pegar ningún título ni texto dice «peg…» ni «paste» (pro_t4 no sale)
  · ok_*_sin_boton         no hay ningún [data-action=pf-paste] en la página (falla con la v7.99, que lo muestra siempre)
  · ok_*_distancia         la tarjeta a 24 px o menos del marco, sin taparlo
A 320, 390 y 440, de día, ES y EN. Uso: python v7100/pro-sin-pegar.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import (abrir, est_base, ir, sale, recorrer, dist_ok, resumen, pares, cuenta, norm, guardar_grupos, PEGA,
                    ok, combos, correr_uno)  # noqa: E402

CLAVES = [('pro_t1_t', 'pro_t1_b'), ('pro_t2_t', 'pro_t2_b'), ('pro_t3_t', 'pro_t3_b')]


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in combos():
        k = f'{W}_{tema}_{lang}'
        ctx, pg, errs = await abrir(b, W, H, est_base(), tema, lang)
        try:
            await ir(pg, 'savings')
            await guardar_grupos(pg)
            p0 = await sale(pg)
            n_pegar = await pg.evaluate("()=>document.querySelectorAll('[data-action=pf-paste]').length")
            ok(R, f'{k}_sin_boton', n_pegar == 0, n_pegar)
            ok(R, f'{k}_sale', p0 is not None)
            pasos = await recorrer(pg, p0) if p0 else []
            R[f'info_{k}_pasos'] = resumen(pasos)
            ok(R, f'{k}_tres_pasos', len(pasos) == 3 and [p['n'] for p in pasos] == [cuenta(lang, i + 1, 3) for i in range(3)], [p['n'] for p in pasos])
            vistos = [(norm(p['t']), norm(p['b'])) for p in pasos]
            ok(R, f'{k}_textos', vistos == pares(lang, CLAVES), {'vistos': vistos, 'esperados': pares(lang, CLAVES)})
            ok(R, f'{k}_no_habla_de_pegar', bool(pasos) and not any(PEGA.search(p['t'] + ' ' + p['b']) for p in pasos), vistos)
            ok(R, f'{k}_distancia', len(pasos) > 0 and all(dist_ok(p) for p in pasos), resumen(pasos))
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
    return R


if __name__ == '__main__':
    correr_uno('pro-sin-pegar', caso)
