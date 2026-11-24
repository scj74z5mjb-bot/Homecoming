"""t70-t01 · spec 6p.6 (nota del 26 oct, al unir la v7.66.1 en el PRO): el consejo del recorrido de Tu plata con el PRO (pp_ct_mn1_b) termina igual
que ct_mn1_b: «Tu ahorro de emergencia está abajo.» / «Your emergency savings are further down.» (desde la v7.83.1, spec 6z.3: «…está en Progreso.» / «…are in Progress.»).

  - el diccionario: pp_ct_mn1_b dice exactamente el texto de abajo (copiado del spec y del texto de la v7.70, no de la app), en español y en inglés,
    y termina con la misma oración que ct_mn1_b;
  - la pantalla: con el PRO prendido y lo básico anotado, el primer consejo de «¿Cómo funciona esta pantalla?» en Tu plata dice ese texto
    (control: el consejo sale y es el del PRO, no el de sin PRO).
Falla con 94034cb (termina en «sigue aquí, más abajo.» / «are still here, further down.»).

Al día con 6u.3 (v7.80, tabla «Textos que cambian»): pp_ct_mn1_b ya no habla de «por semana»; el texto nuevo, copiado del spec, es el de abajo. Lo que se prueba
de 6p.6 sigue igual (termina como ct_mn1_b). Falla con la v7.70.4 (todavía dice «cuánto es por semana con lo que anotaste»).
"""
import datetime
from _v770 import solo_este, est_pro, gasto, poner, reloj_de, deuda, a_pestana, tocar_texto, plano
from _v765 import diccionario

H = datetime.date(2026, 10, 20)
FIN = {'es': 'Tu ahorro de emergencia está en Progreso.', 'en': 'Your emergency savings are in Progress.'}   # v7.83.1 · spec 6z.3 (tarjeta de Wilmer 31 oct 01:49:09Z): «está en Progreso.»
# 6u.3, «Textos que cambian» (copiados del spec, no de la app)
PP = {'es': 'Es lo que te llega, menos lo que sale. ' + FIN['es'],
      'en': 'It is what comes in, minus what goes out. ' + FIN['en']}
VIEJO = {'es': 'sigue aquí, más abajo', 'en': 'still here, further down'}
SEMANA = {'es': 'por semana', 'en': 'per week'}   # 6u.3: «Por semana» sale
AYUDA = {'es': '¿Cómo funciona esta pantalla?', 'en': 'How does this screen work?'}


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844)
    d = await diccionario(pg) or {}
    for L in ('es', 'en'):
        v = d.get(L, {}).get('pp_ct_mn1_b')
        R[f'info_{L}_dic'] = v
        R[f'ok_{L}_dic'] = v == PP[L] and SEMANA[L] not in (v or '')
        R[f'ok_{L}_igual_que_ct_mn1_b'] = bool(v) and (d.get(L, {}).get('ct_mn1_b') or '').endswith(FIN[L]) and v.endswith(FIN[L])
    R['errores_dic'] = errs; await ctx.close()
    for L in ('es', 'en'):
        ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(H))
        est = est_pro([gasto(1, '2026-10-19', 8000, 'comida')], q={'on': False, 'a': 0}, grp='auto', debts=[deuda('d1', 'Tarjeta', 'card', 300000, 15000, 15)],
                      budget=50000, payday=30, salary=900000, essentials=400000, lang=L)
        await poner(pg, est)
        await a_pestana(pg, 'savings')
        # v8 (K134, «Sin PRO» y la barra de la v8): «¿Cómo funciona esta pantalla?» ya no es una fila con texto; es el «?» de la barra de Tu plata
        # ([data-action=tour][data-tt=savings], en la barra de arriba y no dentro de #view). Se toca ese botón; antes se tocaba el texto AYUDA.
        await pg.locator('[data-action=tour][data-tt=savings]').filter(visible=True).first.click(); await pg.wait_for_timeout(1200)
        tour = plano(await pg.evaluate("()=>{const c=document.getElementById('tour');return c&&!c.hidden?c.innerText:''}"))
        R[f'info_{L}_recorrido'] = tour[:260]
        # control: el consejo que sale es el del PRO y no el de sin PRO. Antes se buscaba «Otros», que estaba solo en el texto del PRO; desde 6v8.69
        # el texto del PRO ya no lo dice, así que el control es que el consejo sale y no es ct_mn1_b (el de sin PRO), leído del diccionario de la app
        ct = (d.get(L, {}).get('ct_mn1_b') or '').split('. ')[0]
        R[f'info_{L}_ct_mn1_b'] = ct
        R[f'ok_control_{L}_es_el_del_pro'] = bool(tour) and bool(ct) and ct not in tour
        R[f'ok_{L}_recorrido'] = PP[L] in tour and VIEJO[L] not in tour and SEMANA[L] not in tour
        R[f'errores_{L}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-t01', caso)
