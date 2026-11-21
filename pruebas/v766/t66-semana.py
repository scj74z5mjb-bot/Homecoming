"""t66-semana · spec 6o.1 b y d (C7 [aprobado]) y 6o.7: «Por semana» se va y los textos de la v7.66 entran tal cual.

Qué mide:
  - el diccionario: las claves de 6o.7 (day_*, ct_mn1_b, ct_mn1n_b, ing_*) dicen exactamente lo del spec, en español y en inglés; las de 6o.7
    «Se borran» (mn_week, sal_hint, agui_plan, agui_sub, agui_t, f_hours) ya no están en ningún idioma; ninguna frase dice «por semana» / «per week»
    salvo las de las horas de U6 y tip11 (que hablan de la semana de trabajo, no de la plata);
  - la pantalla: Tu plata no dice «por semana» / «per week» (con lo básico y sin él), y el recorrido de Tu plata («¿Cómo funciona esta pantalla?»)
    dice ct_mn1_b con lo básico y ct_mn1n_b sin él, en los dos idiomas;
  - control: el recorrido de Tu plata abre y su primer paso tiene el título «Lo que te queda» / «What you have left».
Con la v7.65 falla: mn_week y «cuánto es por semana».
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v766 import solo_este, diccionario, estado, deuda, poner, a_pestana, tx, TX, BORRADAS, esperar, plano, tocar_texto  # noqa: E402

CLAVES = ['day_eb', 'day_sub', 'day_about', 'day_days', 'day_per', 'day_round', 'day_close', 'ct_mn1_b', 'ct_mn1n_b', 'ing_month', 'ing_agui',
          'ing_agui_when', 'ing_quin', 'ing_sug_h', 'ing_sug_fund', 'ing_sug_debt', 'ing_sug_you']
# frases que pueden decir «semana» porque son de horas de trabajo (U6) o ya lo decían antes de la v7.66 sin hablar de plata
PERMITIDAS = {'ob_h_q', 'ob_h_label', 'f_hours_w', 'ob_reveal_hint_h', 'tip11', 'ob_h_err', 'ob_h_lead',
              'pp_off_1', 'px_wk_eb', 'pp_ct_mn1_b',   # v7.70, spec 6q: «Por semana» vuelve solo con el PRO prendido
              'hrs_range'}   # v7.116 · spec 6bu.2 d y 6bu.11 (T2): «Hours per week go from 1 to 112.», las horas de trabajo de Ajustes, no la plata

# v7.87 · spec 6ad.3: el consejo con tarjeta (pp_ct_mn1_b, spec 6z.3 con lo de «Otros»), tal cual
PP = {'es': 'Es lo que te queda del mes para lo que no está en lo básico, menos lo que anotaste en «Otros» y lo que te pasaste. Tu ahorro de emergencia está en Progreso.',
      'en': 'It is what is left of the month for what is not in your essentials, minus what you logged in Other and what you went over. Your emergency savings are in Progress.'}


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844)
    d = await diccionario(pg)
    for L in ('es', 'en'):
        mal = [k for k in CLAVES if (d or {}).get(L, {}).get(k) != TX[L][k]]
        R[f'ok_{L}_textos_6o7'] = not mal
        R[f'info_{L}_distintos'] = {k: (d or {}).get(L, {}).get(k) for k in mal[:6]}
        quedan = [k for k in BORRADAS if k in (d or {}).get(L, {})]
        R[f'ok_{L}_borradas'] = not quedan
        R[f'info_{L}_quedan'] = quedan
        w = 'por semana' if L == 'es' else 'per week'
        sem = [k for k, v in ((d or {}).get(L, {}) or {}).items() if isinstance(v, str) and w in v.lower() and k not in PERMITIDAS]
        R[f'ok_{L}_sin_por_semana_en_el_diccionario'] = not sem
        R[f'info_{L}_por_semana'] = sem[:6]
    R['errores_dic'] = errs; await ctx.close()
    for L in ('es', 'en'):
        for k, ess in (('con', 400000), ('sin', 0)):
            ctx, pg, errs = await nueva(390, 844)
            e = estado([deuda('a', 'Tarjeta', 'card', 300000, 15000, 15)], [], salary=900000, essentials=ess, budget=100000, payday=30, lang=L, name='Ana',
                       tips={'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}, toured=True)
            await poner(pg, e)
            await a_pestana(pg, 'savings')
            txt = plano(await pg.evaluate("()=>document.getElementById('view').innerText")).lower()
            R[f'ok_{L}_{k}_tu_plata_sin_por_semana'] = ('por semana' if L == 'es' else 'per week') not in txt
            ayuda = '¿Cómo funciona esta pantalla?' if L == 'es' else 'How does this screen work?'
            await tocar_texto(pg, ayuda, 'igual', 'doc', 900)  # v8 (6v8.2, fila 6): la fila pasa a un «?» de la barra con el mismo texto; se busca en toda la página
            tour = plano(await pg.evaluate("()=>{const c=document.getElementById('tour');return c&&!c.hidden?c.innerText:''}"))
            R[f'ok_control_{L}_{k}_recorrido'] = tx(L, 'mn_left_eb') in tour
            R[f'info_{L}_{k}_recorrido'] = tour[:220]
            # v7.87 · spec 6ad.3: con lo básico y el salario hay tarjeta (bgState().card), y el consejo es pp_ct_mn1_b también sin el PRO; ct_mn1_b solo sale sin salario
            R[f'ok_{L}_{k}_consejo'] = (PP[L] if ess else TX[L]['ct_mn1n_b']) in tour
            R[f'errores_{L}_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t66-semana', caso)
