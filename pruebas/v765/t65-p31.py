"""t65-p31 · spec 6n.2 (P31; N58-5 «b»; O10 A): «36%» sin espacio.

Qué mide:
  - en el diccionario, ninguna frase (español e inglés) tiene un espacio antes de «%» (el normal, U+00A0 o U+202F; 6n.2 c), salvo el rótulo sin
    número f_apr («Tasa anual %», 6n.2 d), que se queda igual;
  - las 13 claves de 6n.2 b tienen «%» y ninguna lleva espacio antes; las que no cambian por otro punto dicen lo mismo de la v7.64 con solo el
    espacio quitado (6n.2 f): st_rate_b, wz_rate_unknown_h, tip05 y las cuatro pay_int_est_*; tip23 dice lo de la tabla T1, con comas (6n.2 e).
    (apr_note, demo_cards_b, demo_cuotas_b, demo_house_b y ob_reveal_hint cambian además por 6n.9 o 6n.12: aquí solo se mira el espacio);
  - en pantalla: Hoy, con una deuda de «No la sé» (36.48), el paso «Revisá una tasa» dice «36.48%,» pegado.
Control: el diccionario carga, y la pantalla muestra el paso de la tasa.
Con la v7.64 falla: las 13 claves llevan «␠%» y tip23 dice «₡100 000».
Mutante que tiene que agarrar: una clave con U+00A0 antes del «%».
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, diccionario, estado, deuda, a_pestana, limpio, js  # noqa: E402

TRECE = ['apr_note', 'demo_cards_b', 'demo_cuotas_b', 'demo_house_b', 'ob_reveal_hint', 'pay_int_est_assumed', 'pay_int_est_card',
         'pay_int_est_guess', 'pay_int_est_loan', 'st_rate_b', 'tip05', 'tip23', 'wz_rate_unknown_h']
EXACTO = {
    'st_rate_b': '{name} usa {rate}%, el máximo legal, porque no sabías la tasa. Con la real, tu plan es más exacto.',
    'wz_rate_unknown_h': 'Usamos {rate}%, el máximo que permite la ley en Costa Rica. Tu tasa real es igual o menor, así el plan no te queda corto. Después la podés cambiar.',
    'tip05': 'El tope legal de intereses, de julio a diciembre de 2026, es 36,48% en colones y 30,11% en dólares.',
    'tip23': 'Con 36% de interés al año, cada ₡100,000 de deuda generan cerca de ₡3,000 de intereses al mes.',
    'pay_int_est_card': 'Calculado con tu tasa ({apr}%). Si tu estado de cuenta dice otro número, cambialo.',
    'pay_int_est_loan': 'Calculado con tu tasa ({apr}%). Si tu comprobante dice otro número, cambialo.',
    'pay_int_est_guess': 'Calculado con {apr}% porque no sabés tu tasa. Buscala en tu estado de cuenta o en tu comprobante.',
    'pay_int_est_assumed': 'Calculado con {apr}%, una tasa que supusimos. Buscá la tuya en tu estado de cuenta o en tu comprobante.',
}
ROTULOS = {'es': {'f_apr': 'Tasa anual %'}, 'en': {'f_apr': 'Annual rate %'}}
ESP = re.compile('[   ]%')


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva()
    d = await diccionario(pg)
    R['ok_control_diccionario'] = bool(d) and len(d['es']) > 500
    if d:
        for lang in ('es', 'en'):
            con = {k: v for k, v in d[lang].items() if isinstance(v, str) and ESP.search(v) and k not in ROTULOS[lang]}
            R[f'info_{lang}_con_espacio'] = con
            R[f'ok_{lang}_ninguna_con_espacio_antes_del_pct'] = not con
            R[f'ok_{lang}_rotulo_f_apr_igual'] = d[lang].get('f_apr') == ROTULOS[lang]['f_apr']
        malas = {k: d['es'].get(k) for k in TRECE if not d['es'].get(k) or '%' not in d['es'][k] or ESP.search(d['es'][k])}
        R['info_trece_malas'] = malas
        R['ok_trece_con_pct_pegado'] = not malas
        dist = {k: d['es'].get(k) for k, v in EXACTO.items() if d['es'].get(k) != v}
        R['info_exactas_distintas'] = dist
        R['ok_exactas_como_el_spec'] = not dist
    await ctx.close()
    # en pantalla: el paso «Revisá una tasa» de Hoy, con «No la sé» (36.48)
    e = estado([deuda('a', 'Tarjeta', 'card', 300000, 15000, 5, apr=36.48, aprUnknown=True)], name='Ana', nameAsked=True,
               fund={'balance': 50000, 'monthly': 10000, 'log': [{'id': 'f1', 'date': '2026-09-10', 'amount': 50000}]})
    ctx, pg, errs2 = await nueva(390, 844, est=e)
    await a_pestana(pg, 'today')
    txt = await pg.evaluate("()=>document.getElementById('view').innerText.replace(/[\\u00a0\\u202f]/g,' ')")
    R['ok_control_paso_de_la_tasa'] = 'el máximo legal' in txt
    R['info_paso'] = (re.search(r'Tarjeta usa[^\n]*', txt) or [None])[0]
    R['ok_pantalla_36_48_pegado'] = 'usa 36.48%,' in txt and '36.48 %' not in txt
    R['errores'] = errs + errs2; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p31', caso)
