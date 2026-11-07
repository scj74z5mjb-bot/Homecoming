"""v7100/textos.py · spec 6az.6: las frases nuevas en el diccionario, en español y en inglés (regla 7), con las claves y los textos del spec.

  · ok_<lang>_<clave>    I18N[lang][clave] es exactamente el texto de 6az.3 / 6az.4 (el apóstrofo curvo vale como recto)
  · ok_paridad           cada clave nueva está en los dos idiomas
  · ok_se_quedan         ct_prog2_* y ct_prog2b_* siguen con el texto de la v7.99 (6az.6: «se quedan»; 6cb.3: ct_prog2_* en el
                         diccionario sin uso)
  · ok_6cb3_<lang>_<clave>  ct_prog1_t y ct_prog1_b con el texto de 6cb.3 («Tus horas» / «Your hours»; falla con b672fa5b)
  · ok_6cb4_<lang>_<clave>  ct_prog_int_t, ct_prog_int_b y ct_prog_int_b0 con el texto de 6cb.4, en los dos idiomas (falla con dc1176b7: no
                         existen; ct_prog_int_b0, de la corrección, falla con d4027621)
Uso: python v7100/textos.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import abrir, base_vacia, TX, NUEVAS, norm, ok, correr_uno  # noqa: E402

QUEDAN = ['ct_prog2_t', 'ct_prog2_b', 'ct_prog2b_t', 'ct_prog2b_b']
CB3 = ['ct_prog1_t', 'ct_prog1_b']   # v7.111 · spec 6cb.3: el paso 1 cambia de texto (antes «se quedaban»)
CB4 = ['ct_prog_int_t', 'ct_prog_int_b', 'ct_prog_int_b0']   # v7.111 · spec 6cb.4: claves nuevas del paso «Tus intereses» (b0: la corrección del 7 nov 04:46:15Z)


async def caso(b):
    R = {'errores': []}
    ctx, pg, errs = await abrir(b, 390, 844, base_vacia('es'))
    try:
        d = await pg.evaluate("(ks)=>{const o={};for(const l of ['es','en']){o[l]={};for(const k of ks)o[l][k]=I18N[l]&&I18N[l][k]!==undefined?I18N[l][k]:null}return o}", NUEVAS + QUEDAN + CB3 + CB4)
        for lang in ['es', 'en']:
            for k in NUEVAS:
                ok(R, f'{lang}_{k}', d[lang][k] is not None and norm(d[lang][k]) == norm(TX[lang][k]), {'app': d[lang][k], 'spec': TX[lang][k]})
        ok(R, 'paridad', all(d[l][k] is not None for l in ['es', 'en'] for k in NUEVAS), [f'{l}.{k}' for l in ['es', 'en'] for k in NUEVAS if d[l][k] is None])
        ok(R, 'se_quedan', all(d[l][k] is not None and norm(d[l][k]) == norm(TX[l][k]) for l in ['es', 'en'] for k in QUEDAN),
           {f'{l}.{k}': d[l][k] for l in ['es', 'en'] for k in QUEDAN})
        for lang in ['es', 'en']:
            for k in CB4:
                ok(R, f'6cb4_{lang}_{k}', d[lang][k] is not None and norm(d[lang][k]) == norm(TX[lang][k]), {'app': d[lang][k], 'spec': TX[lang][k]})
            for k in CB3:
                ok(R, f'6cb3_{lang}_{k}', d[lang][k] is not None and norm(d[lang][k]) == norm(TX[lang][k]), {'app': d[lang][k], 'spec': TX[lang][k]})
    finally:
        R['errores'] += errs[:3]
        await ctx.close()
    return R


if __name__ == '__main__':
    correr_uno('textos', caso)
