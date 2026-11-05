"""v7100/textos.py · spec 6az.6: las frases nuevas en el diccionario, en español y en inglés (regla 7), con las claves y los textos del spec.

  · ok_<lang>_<clave>    I18N[lang][clave] es exactamente el texto de 6az.3 / 6az.4 (el apóstrofo curvo vale como recto)
  · ok_paridad           cada clave nueva está en los dos idiomas
  · ok_se_quedan         ct_prog1_*, ct_prog2_* y ct_prog2b_* siguen con el texto de la v7.99 (6az.6: «se quedan»)
Uso: python v7100/textos.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import abrir, base_vacia, TX, NUEVAS, norm, ok, correr_uno  # noqa: E402

QUEDAN = ['ct_prog1_t', 'ct_prog1_b', 'ct_prog2_t', 'ct_prog2_b', 'ct_prog2b_t', 'ct_prog2b_b']


async def caso(b):
    R = {'errores': []}
    ctx, pg, errs = await abrir(b, 390, 844, base_vacia('es'))
    try:
        d = await pg.evaluate("(ks)=>{const o={};for(const l of ['es','en']){o[l]={};for(const k of ks)o[l][k]=I18N[l]&&I18N[l][k]!==undefined?I18N[l][k]:null}return o}", NUEVAS + QUEDAN)
        for lang in ['es', 'en']:
            for k in NUEVAS:
                ok(R, f'{lang}_{k}', d[lang][k] is not None and norm(d[lang][k]) == norm(TX[lang][k]), {'app': d[lang][k], 'spec': TX[lang][k]})
        ok(R, 'paridad', all(d[l][k] is not None for l in ['es', 'en'] for k in NUEVAS), [f'{l}.{k}' for l in ['es', 'en'] for k in NUEVAS if d[l][k] is None])
        ok(R, 'se_quedan', all(d[l][k] is not None and norm(d[l][k]) == norm(TX[l][k]) for l in ['es', 'en'] for k in QUEDAN),
           {f'{l}.{k}': d[l][k] for l in ['es', 'en'] for k in QUEDAN})
    finally:
        R['errores'] += errs[:3]
        await ctx.close()
    return R


if __name__ == '__main__':
    correr_uno('textos', caso)
