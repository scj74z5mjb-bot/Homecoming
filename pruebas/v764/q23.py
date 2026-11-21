"""q23 · «Textos de la v7.64» (8f 6, 8f 9, 8f 14 [Q1], P1 y P3 aprobados el 17 oct; regla 7): el diccionario.

Qué mide, leyendo I18N en la app cargada (sin pantalla):
  - cada texto que cambia o es nuevo dice lo del spec, en español y en inglés, letra por letra: set_more_sub, mp_left, f2_list, f2_one, e3_pct,
    days_n, days_one, until_day, mp_to_pay, mn_paid_nm, sav_next_eb, tot_center_h, tot_center_pct, ct_today3_b, mp_pick_row, mp_open_debt
    (las tablas del spec, copiadas en _v764.TX);
  - los que el spec dice «Ya existen (sin cambio)» dicen lo mismo que en la v7.63 (textos_v763.json, sacado de la v7.63 el 19 oct);
  - paridad: el español y el inglés tienen las mismas claves;
  - ninguna clave empieza con «px_» (plan §1, punto 4).
Control: el diccionario carga y trae eb_next en los dos idiomas.
Con la v7.63 falla: faltan las claves nuevas y set_more_sub y ct_today3_b dicen lo de antes. Lo que no cambia ya pasa.

Supuestos: las claves son las que propone el spec («Clave propuesta»); si quien construye les pone otro nombre, esta prueba lo dice y hay que
ver si el texto está con otra clave. «Los de U3» (también sin cambio) no están en la lista del spec y no se miden aquí (los mide v762test).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import AQUI, TX, solo_este  # noqa: E402

# v7.66 (spec 6o.1 d, 6o.2 a y 6o.7): estas claves de la v7.63 se borran a propósito; pueden faltar, pero si están tienen que decir lo de la v7.63
BORRADAS_V766 = {'mn_week', 'sal_hint', 'agui_t', 'agui_sub', 'agui_plan'}
# v7.116 · spec 6cd.2: la frase de la moneda
CURRENCY_HINT_6CD = {'es': 'Elegí la moneda en que están tus deudas. Cambiarla no convierte lo que ya escribiste.',
                     'en': "Pick the currency your debts are in. Switching won't convert what you've already entered."}


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva()
    d = await pg.evaluate("()=>{try{return {es:I18N.es,en:I18N.en}}catch(e){return null}}")
    R['ok_control_diccionario'] = bool(d) and bool(d['es'].get('eb_next')) and bool(d['en'].get('eb_next'))
    if d:
        for lang in ('es', 'en'):
            malos = {k: d[lang].get(k) for k, v in TX[lang].items() if d[lang].get(k) != v}
            R[f'info_{lang}_nuevos_distintos'] = malos
            R[f'ok_{lang}_nuevos_como_el_spec'] = not malos
            base = json.load(open(os.path.join(AQUI, 'textos_v763.json'), encoding='utf-8'))[lang]
            # v7.114 · spec 6n.8 c (Wilmer «b», 11 nov): en dh_zero el espacio entre «en» y «cero.» (y entre «at» y «zero.») es un espacio que no parte
            # (U+00A0); «Las palabras no cambian». Solo en esa clave se lee U+00A0 como espacio antes de comparar con la v7.63: si cambia una palabra,
            # o si otra clave gana un espacio duro, sigue fallando. Dónde caen los renglones lo mide v765/t65-p32.py
            visto = lambda k: (d[lang].get(k) or '').replace('\u00a0', ' ') if k == 'dh_zero' and d[lang].get(k) is not None else d[lang].get(k)
            # v7.116 · spec 6cd (Wil, 18 nov 09:21:32Z, opción 3): currency_hint cambia a propósito; se compara con 6cd.2, no con la v7.63
            base = dict(base, currency_hint=CURRENCY_HINT_6CD[lang])
            cambiados = {k: [v, d[lang].get(k)] for k, v in base.items() if visto(k) != v and not (k in BORRADAS_V766 and k not in d[lang])}
            R[f'info_{lang}_sin_cambio_distintos'] = cambiados
            R[f'ok_{lang}_sin_cambio_iguales_a_la_v763'] = not cambiados
            # v7.70, spec 6q.5: «px_wk_eb» («Por semana» del PRO, P1 A) es la única «px_» que vuelve
            R[f'ok_{lang}_sin_px_'] = not [k for k in d[lang] if k.startswith('px_') and k != 'px_wk_eb']
        solo_es, solo_en = sorted(set(d['es']) - set(d['en'])), sorted(set(d['en']) - set(d['es']))
        R['info_paridad'] = {'solo_es': solo_es[:20], 'solo_en': solo_en[:20]}
        R['ok_paridad_es_en'] = not solo_es and not solo_en
    R['errores'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q23', caso)
