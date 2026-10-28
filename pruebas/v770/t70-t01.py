"""t70-t01 · spec 6p.6 (nota del 26 oct, al unir la v7.66.1 en el PRO): el consejo del recorrido de Tu plata con el PRO (pp_ct_mn1_b) termina igual
que ct_mn1_b: «Tu ahorro de emergencia está abajo.» / «Your emergency savings are further down.».

  - el diccionario: pp_ct_mn1_b dice exactamente el texto de abajo (copiado del spec y del texto de la v7.70, no de la app), en español y en inglés,
    y termina con la misma oración que ct_mn1_b;
  - la pantalla: con el PRO prendido y lo básico anotado, el primer consejo de «¿Cómo funciona esta pantalla?» en Tu plata dice ese texto
    (control: el consejo sale y es el del PRO, no el de sin PRO).
Falla con 94034cb (termina en «sigue aquí, más abajo.» / «are still here, further down.»).
"""
import datetime
from _v770 import solo_este, est_pro, gasto, poner, reloj_de, deuda, a_pestana, tocar_texto, plano
from _v765 import diccionario

H = datetime.date(2026, 10, 20)
FIN = {'es': 'Tu ahorro de emergencia está abajo.', 'en': 'Your emergency savings are further down.'}
PP = {'es': 'Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por semana con lo que anotaste. ' + FIN['es'],
      'en': 'It is what is left of the month for what is not in your essentials, and how much that is per week with what you logged. ' + FIN['en']}
VIEJO = {'es': 'sigue aquí, más abajo', 'en': 'still here, further down'}
AYUDA = {'es': '¿Cómo funciona esta pantalla?', 'en': 'How does this screen work?'}


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844)
    d = await diccionario(pg) or {}
    for L in ('es', 'en'):
        v = d.get(L, {}).get('pp_ct_mn1_b')
        R[f'info_{L}_dic'] = v
        R[f'ok_{L}_dic'] = v == PP[L]
        R[f'ok_{L}_igual_que_ct_mn1_b'] = bool(v) and (d.get(L, {}).get('ct_mn1_b') or '').endswith(FIN[L]) and v.endswith(FIN[L])
    R['errores_dic'] = errs; await ctx.close()
    for L in ('es', 'en'):
        ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(H))
        est = est_pro([gasto(1, '2026-10-19', 8000, 'com')], q={'on': False, 'a': 0}, debts=[deuda('d1', 'Tarjeta', 'card', 300000, 15000, 15)],
                      budget=50000, payday=30, salary=900000, essentials=400000, lang=L)
        await poner(pg, est)
        await a_pestana(pg, 'savings')
        await tocar_texto(pg, AYUDA[L], 'igual', 'view', 900)
        tour = plano(await pg.evaluate("()=>{const c=document.getElementById('tour');return c&&!c.hidden?c.innerText:''}"))
        R[f'info_{L}_recorrido'] = tour[:260]
        R[f'ok_control_{L}_es_el_del_pro'] = ('con lo que anotaste' if L == 'es' else 'with what you logged') in tour
        R[f'ok_{L}_recorrido'] = PP[L] in tour and VIEJO[L] not in tour
        R[f'errores_{L}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-t01', caso)
