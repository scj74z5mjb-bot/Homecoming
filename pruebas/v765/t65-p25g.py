"""t65-p25g · spec 6n.9 g y la tabla T1b (P25; LENGUAJE 19): el paso 4 de Armá tu plan, las 7 frases que acorta la maqueta.

Qué mide:
  - el diccionario: wz4_why_aval, wz4_why_aval_costs, wz4_why_aval_tiny, wz4_why_first, wz4_why_snow, wz4_why_snow_cheaper y wz4_why_snow_costs
    dicen lo de T1b, en español y en inglés;
  - las otras 40 claves wz4_why_* (las de la v7.58, «de las que anotaste», W4–W6 y «solo el ahorro» de la v7.60) siguen como en la v7.64
    (paso4_40_v764.json, sacado del diccionario de la v7.64 el 19 oct);
  - en pantalla: Armá tu plan con la tasa de arriba clara (40 %), paso 4, camino «la más cara»: con ₡200,000 dice «Cobra más intereses (40% al
    año). Ahorrás ₡…» y con ₡4,000,000 «Cobra más intereses (40% al año). Da casi igual por cuál empecés.»; en inglés, lo mismo de T1b.
Control: se llega al paso 4.
Con la v7.64 falla: «Es la que cobra más intereses…» y las demás largas.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, diccionario, deuda, estado, esperar, limpio  # noqa: E402
from _comun import inyectar, abrir_armar_plan, wiz_hasta, txt  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
PASO4_ES = {
    'wz4_why_aval': 'Cobra más intereses ({apr}% al año). Ahorrás {amount} de intereses frente a empezar por la más pequeña.',
    'wz4_why_aval_costs': 'Cobra más intereses ({apr}% al año), pero empezar por la más pequeña te ahorraría {amount} de intereses.',
    'wz4_why_aval_tiny': 'Cobra más intereses ({apr}% al año). Da casi igual por cuál empecés.',
    'wz4_why_first': 'Es la más pequeña y la que cobra más intereses.',
    'wz4_why_snow': 'Es la más pequeña: la ves en cero en {m}. La más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo.',
    'wz4_why_snow_cheaper': 'Es la más pequeña y además te ahorra {amount} de intereses frente a la más cara.',
    'wz4_why_snow_costs': 'Es la más pequeña: la ves en cero en {m}. La más cara te ahorraría {amount} de intereses.',
}
PASO4_EN = {
    'wz4_why_aval': 'It charges the most interest ({apr}% a year). You save {amount} in interest compared with starting with the smallest.',
    'wz4_why_aval_costs': 'It charges the most interest ({apr}% a year), but starting with the smallest would save you {amount} in interest.',
    'wz4_why_aval_tiny': 'It charges the most interest ({apr}% a year). It hardly matters which one you start with.',
    'wz4_why_first': 'It is the smallest and the one that charges the most interest.',
    'wz4_why_snow': 'It is the smallest: you see it at zero in {m}. The most expensive would save you {amount} in interest, less than a week of your work.',
    'wz4_why_snow_cheaper': 'It is the smallest and it also saves you {amount} in interest compared with the most expensive.',
    'wz4_why_snow_costs': 'It is the smallest: you see it at zero in {m}. The most expensive would save you {amount} in interest.',
}
CLARA = [deuda('c', 'Tarjeta Chica', 'card', 300000, 15000, 5, apr=10), deuda('a', 'Tarjeta A', 'card', 2000000, 70000, 10, apr=40),
         deuda('b', 'Préstamo B', 'loan', 2400000, 80000, 20, apr=20)]
PANTALLA = {'es': {'aval': 'Cobra más intereses (40% al año). Ahorrás ₡', 'tiny': 'Cobra más intereses (40% al año). Da casi igual por cuál empecés.'},
            'en': {'aval': 'It charges the most interest (40% a year). You save ₡', 'tiny': 'It charges the most interest (40% a year). It hardly matters which one you start with.'}}
VIEJO = {'es': {'aval': 'Es la que cobra más intereses', 'tiny': 'Es la que cobra más intereses'}, 'en': {'aval': 'It saves you', 'tiny': None}}   # en inglés «tiny» ya era igual


def m6bl3(texto):
    """v7.113 · spec 6bl.3 (Wilmer, 10 nov 02:20:32Z): «el “en” pasa de la frase al número»: {m} ahora es «en 21 meses», «en 1 mes» o «este mes», así que la
    frase dice «la ves en cero {m}» («you see it at zero {m}»). Es el único cambio de texto de 6bl.3 en el paso 4; el resto de la frase no cambia."""
    return texto.replace('la ves en cero en {m}', 'la ves en cero {m}').replace('you see it at zero in {m}', 'you see it at zero {m}')


async def caso(nueva):
    R = {}
    base = json.load(open(os.path.join(AQUI, 'paso4_40_v764.json'), encoding='utf-8'))
    ctx, pg, errs = await nueva()
    d = await diccionario(pg)
    R['ok_control_diccionario'] = bool(d)
    if d:
        for lang, A in (('es', PASO4_ES), ('en', PASO4_EN)):
            A = {k: m6bl3(v) for k, v in A.items()}
            dist = {k: [v, d[lang].get(k)] for k, v in A.items() if d[lang].get(k) != v}
            R[f'info_{lang}_siete_distintas'] = dist
            R[f'ok_{lang}_siete_como_T1b'] = not dist
            otras = {k: [m6bl3(v), d[lang].get(k)] for k, v in base[lang].items() if d[lang].get(k) != m6bl3(v)}
            R[f'info_{lang}_40_cambiadas'] = otras
            R[f'ok_{lang}_las_otras_40_iguales'] = not otras and len(base[lang]) == 40
    R['errores_dic'] = errs; await ctx.close()
    for lang, loc in (('es', 'es-CR'), ('en', 'en-US')):
        ctx, pg, errs = await nueva(locale=loc)
        for nom, bud in (('aval', 200000), ('tiny', 4000000)):
            await inyectar(pg, estado(CLARA, planDone=False, budget=bud, lang=lang))
            await abrir_armar_plan(pg)
            ok = await wiz_hasta(pg, 4)
            await pg.evaluate("wiz.pick='avalanche';wiz.picked=true;render()"); await esperar(pg, 400)
            t4 = limpio(await txt(pg, '.wiz'))
            R[f'info_{lang}_{nom}'] = t4[:400]
            R[f'ok_control_{lang}_{nom}_llego_al_paso_4'] = bool(ok)
            R[f'ok_{lang}_{nom}_frase_corta'] = PANTALLA[lang][nom] in t4 and (VIEJO[lang][nom] is None or VIEJO[lang][nom] not in t4)
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p25g', caso)
