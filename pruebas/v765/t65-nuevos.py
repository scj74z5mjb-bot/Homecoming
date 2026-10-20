"""t65-nuevos · spec 6n.12 c, solo apr_note_sh (LENGUAJE 19; X10): en la hoja de una deuda con tasa supuesta, la nota dice
«Supuse {rate}% al año. Si sabés tu tasa, tocá «Cambiar».» (clave nueva apr_note_sh; EN «I assumed {rate}% a year. If you know your rate, tap
“Change”.», para ver). La hoja tiene el botón «Cambiar» (r_change) en «Sus datos».

Lo demás de 6n.12 (rem_hint, wi_extra_how y el apr_note nuevo de Hoy) es [nuevo · sin aprobar] y espera 65-P3: aquí se pide que apr_note de Hoy
siga como en la v7.64 (con el «%» pegado de 6n.2): «Supuse un {rate}% de interés al año. Si sabés tu tasa, cambiala en Deudas.».

Qué mide, en español y en inglés:
  - la hoja de una deuda de la bienvenida con su 20 % supuesto y la de una con «No la sé» (36.48) dicen apr_note_sh con su tasa, y no apr_note;
  - Hoy, con la del 20 %, sigue con apr_note (no con apr_note_sh);
  - la hoja tiene un botón con el texto de r_change.
Control: la hoja abre; Hoy muestra la línea de la tasa supuesta.
Con la v7.64 falla: la hoja dice el texto de Hoy («cambiala en Deudas»).
Mutante que tiene que agarrar: apr_note_sh también en Hoy.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, estado, deuda, a_pestana, diccionario, esperar, t, cerrar_hoja  # noqa: E402

SH = {'es': 'Supuse {rate}% al año. Si sabés tu tasa, tocá «Cambiar».', 'en': 'I assumed {rate}% a year. If you know your rate, tap “Change”.'}
HOY = {'es': 'Supuse un {rate}% de interés al año. Si sabés tu tasa, cambiala en Deudas.', 'en': 'I assumed {rate}% interest a year. If you know your rate, change it in Debts.'}


def EST_TASAS(**k):
    e = estado([deuda('o', 'Tarjeta', 'card', 300000, 15000, 5, apr=20, aprAssumed=True),
                deuda('u', 'Préstamo', 'loan', 800000, 40000, 15, apr=36.48, aprUnknown=True, aprAssumed=True)],
               fund={'balance': 50000, 'monthly': 10000, 'log': [{'id': 'f1', 'date': '2026-09-10', 'amount': 50000}]}, name='Ana', nameAsked=True)
    e.update(k)
    return e


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        ctx, pg, errs = await nueva(390, 844, est=EST_TASAS(lang=lang))
        d = await diccionario(pg)
        R[f'ok_{lang}_apr_note_sh_en_el_diccionario'] = bool(d) and d[lang].get('apr_note_sh') == SH[lang]
        R[f'ok_{lang}_apr_note_de_hoy_sin_cambio'] = bool(d) and d[lang].get('apr_note') == HOY[lang]
        await a_pestana(pg, 'today')
        v = await pg.evaluate("()=>document.getElementById('view').innerText.replace(/[\\u00a0\\u202f]/g,' ')")
        R[f'ok_control_{lang}_hoy_con_la_linea'] = HOY[lang].replace('{rate}', '20') in v
        R[f'ok_{lang}_hoy_sin_apr_note_sh'] = SH[lang].replace('{rate}', '20') not in v
        for did, rate in (('o', '20'), ('u', '36.48')):
            await cerrar_hoja(pg)
            await pg.evaluate("(i)=>shHist(i)", did); await esperar(pg, 650)
            s = await pg.evaluate("()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;return {texto:s.innerText.replace(/[\\u00a0\\u202f]/g,' '),botones:[...s.querySelectorAll('button')].map(b=>b.textContent.trim())}}")
            k = f'{lang}_{did}'
            R[f'ok_control_{k}_hoja_abre'] = bool(s)
            if s:
                R[f'ok_{k}_hoja_dice_apr_note_sh'] = SH[lang].replace('{rate}', rate) in s['texto']
                R[f'ok_{k}_hoja_sin_apr_note_de_hoy'] = HOY[lang].replace('{rate}', rate) not in s['texto']
                R[f'ok_{k}_hoja_con_boton_cambiar'] = (await t(pg, 'r_change')) in s['botones']
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-nuevos', caso)
