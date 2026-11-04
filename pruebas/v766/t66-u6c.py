"""t66-u6c · spec 6o.3 a y f (C29) y la prueba 8 de U6: los textos de las horas.

Qué mide:
  - cada clave de la tabla de U6 (sin ob_h_note_d1 ni ob_h_note_dn) dice lo del spec, en español y en inglés, con el espacio duro en «No sé» /
    «I don't know»; ob_reveal_hint_h con «20%» sin espacio (6n.2, 66-Q8);
  - ob_h_note_d1 y ob_h_note_dn no están (C29);
  - los marcadores ({hourly}) son los mismos en los dos idiomas; ob_warn_pay contiene el texto de ob_next («Siguiente» / «Next»); ob_warn_low no nombra
    ningún botón entre comillas; el botón entre comillas de ob_h_err y ob_h_pick es igual a ob_h_skip en cada idioma;
  - en pantalla, la pregunta de horas muestra ob_h_q, ob_h_lead, las cuatro frases, «Otro número» y «No sé»; con «Otro número», ob_h_label y ob_h_note;
  - Ajustes dice «Horas que trabajás a la semana» y no «al mes».
Con la v7.65 falla: no están las claves.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v766 import solo_este, diccionario, U6, NB, hasta_horas, vista, boton, abrir_ajustes, estado, deuda, esperar  # noqa: E402

COMILLAS = re.compile(r'[«“]([^»”]+)[»”]')


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844)
    d = await diccionario(pg) or {'es': {}, 'en': {}}
    for L in ('es', 'en'):
        D = d.get(L, {})
        mal = {k: D.get(k) for k, v in U6[L].items() if D.get(k) != v}
        R[f'ok_{L}_textos_u6'] = not mal
        R[f'info_{L}_distintos'] = dict(list(mal.items())[:5])
        R[f'ok_{L}_sin_notas_de_u5'] = 'ob_h_note_d1' not in D and 'ob_h_note_dn' not in D
        R[f'ok_{L}_no_se_sin_corte'] = NB in (D.get('ob_h_skip') or '') and ' ' not in (D.get('ob_h_skip') or ' ')
        q = [m.group(1) for k in ('ob_h_err', 'ob_h_pick') for m in [COMILLAS.search(D.get(k) or '')] if m]
        R[f'ok_{L}_comillas_igual_al_boton'] = len(q) == 2 and all(x == D.get('ob_h_skip') for x in q)
        R[f'ok_{L}_warn_pay_dice_el_boton'] = bool(D.get('ob_next')) and D.get('ob_next') in (D.get('ob_warn_pay') or '')
        R[f'ok_{L}_warn_low_sin_boton'] = not COMILLAS.search(D.get('ob_warn_low') or '«')
    marc = lambda s: sorted(re.findall(r'\{\w+\}', s or ''))
    R['ok_marcadores_iguales'] = all(marc(d['es'].get(k)) == marc(d['en'].get(k)) for k in U6['es']) and marc(d['es'].get('ob_warn_low')) == ['{hourly}']
    R['errores_dic'] = errs; await ctx.close()
    for L in ('es', 'en'):
        ctx, pg, errs = await nueva(390, 844)
        await hasta_horas(pg, ingles=(L == 'en'))
        v = await vista(pg)
        faltan = [k for k in ('ob_h_q', 'ob_h_lead', 'ob_h_c20', 'ob_h_c40', 'ob_h_c48', 'ob_h_c60', 'ob_h_other') if U6[L][k] not in v]
        R[f'ok_{L}_pantalla'] = not faltan and U6[L]['ob_h_skip'].replace(NB, ' ') in v
        R[f'info_{L}_faltan'] = faltan
        await boton(pg, U6[L]['ob_h_other'])
        v = await vista(pg)
        R[f'ok_{L}_campo_con_nota'] = U6[L]['ob_h_note'] in v and U6[L]['ob_h_label'] in await pg.evaluate("()=>[...document.querySelectorAll('#view label')].map(l=>l.textContent).join(' | ')")
        R[f'errores_{L}'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(390, 844, est=estado([deuda('a', 'Tarjeta', 'card', 300000, 15000, 15)], [], name='Ana', toured=True,
                                                     tips={'today': True, 'debts': True, 'money': True, 'pro': True, 'savings': True, 'progress': True, 'progress2': True}))
    await abrir_ajustes(pg)
    v = await vista(pg)
    R['ok_ajustes_a_la_semana'] = U6['es']['f_hours_w'] in v and 'Horas que trabajás al mes' not in v
    R['errores_aj'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t66-u6c', caso)
