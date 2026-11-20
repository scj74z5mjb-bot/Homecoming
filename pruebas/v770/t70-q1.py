"""t70-q1 · spec 6q.10 70-Q1 DECIDIDO (Wilmer, 27 oct 09:03Z, «1 Sí»): la frase del ✓ sale una sola vez.

Con el PRO prendido y lo básico y lo que te llega anotados (pfReady), «Tu mes» trae la frase (#pfOkHint) y el consejo «Tu mes» del recorrido
(paso 2 de Tu plata) va sin ella: «Lo que te llega, menos lo que sale, es lo que te queda.» (ct_mn2p_b, ES y EN, a 390 y 440).
Sin el PRO, o con el PRO sin lo básico, «Tu mes» no la trae y el consejo sigue con ella (ct_mn2_b).
6ad.3 (v7.87, «anotar gratis»): la frase del ✓ y los consejos dependen de que haya tarjeta (salario y lo básico), no del PRO. Sin el PRO pero con
salario y lo básico (sinpro) va como con el PRO: «Tu mes» la trae y el consejo va sin ella. Con el PRO sin lo básico (sin tarjeta), como antes.
Se lee el texto que sale de verdad en el recuadro del recorrido (#tour), no solo la clave.
Falla con 7718b26 (el consejo con el PRO listo todavía dice la frase: sale dos veces) y con 8b298021 (la frase de antes de 6v8.29 d). Escrita por quien construye (regla 12): lo esperado sale del spec y de la maqueta de la tanda.
"""
import datetime
from _v770 import solo_este, est_pro, poner, reloj_de

H = datetime.date(2026, 10, 20)
# v8, spec 6v8.29 (d) (Wil 16 nov 23:08:07Z): la primera frase del consejo es otra (rec_mn2p_b / rec_mn2_b); la regla de 70-Q1 sigue igual: la del ✓ una sola vez.
# Antes: 'Lo que te llega, menos lo que sale, es lo que te queda.' (ct_mn2p_b). Con la app de antes de la fila 39 (8b298021) esta prueba falla.
ESP = {'es': 'Lo que te llega y lo que sale cada mes.', 'en': 'What comes in and what goes out each month.'}
LEE = r"""()=>{const h=document.getElementById('pfOkHint');const tu=document.getElementById('tour');
  return {ready:pfReady(),hint:t('mn_o_hint'),enTuMes:!!h&&h.offsetParent!==null&&h.textContent.trim()===t('mn_o_hint'),
    paso:tourI,tab:tourTab,tour:tu?tu.innerText.replace(/\s+/g,' ').trim():''}}"""


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        for W, Hh in ((390, 844), (440, 956)):
            for modo in ('pro', 'sinpro', 'pro_sin_basico'):
                k = f'{lang}{W}_{modo}'
                ctx, pg, errs = await nueva(W, Hh, reloj=reloj_de(H))
                extra = {'essentials': 0} if modo == 'pro_sin_basico' else {}
                await poner(pg, est_pro([], on=(modo != 'sinpro'), lang=lang, **extra))
                await pg.evaluate("()=>{S.tips={today:true,debts:true,progress:true};delete S.tourStep;save(true);tab='savings';render();startTour('savings',1)}")
                await pg.wait_for_timeout(900)
                a = await pg.evaluate(LEE)
                R[f'info_{k}'] = a
                frase = a['hint']
                R[f'ok_control_{k}_paso_2_de_tu_plata'] = a['paso'] == 1 and a['tab'] == 'savings'
                if modo == 'sinpro':   # 20 nov (spec 6v8.45 punto 1, sin PRO): guardado apagado, la app lo prende; antes se pedía que no estuviera listo
                    R[f'ok_control_{k}_sinpro_queda_listo'] = a['ready'] is True
                if modo in ('pro', 'sinpro'):   # 6ad.3: con tarjeta, con el PRO o sin él (antes sinpro iba con pro_sin_basico)
                    if modo == 'pro':
                        R[f'ok_control_{k}_pro_listo'] = a['ready'] is True
                    R[f'ok_{k}_tu_mes_trae_la_frase'] = a['enTuMes']
                    R[f'ok_{k}_consejo_sin_la_frase'] = frase not in a['tour'] and '✓' not in a['tour']
                    R[f'ok_{k}_consejo_dice_lo_de_la_maqueta'] = ESP[lang] in a['tour']
                else:
                    R[f'ok_control_{k}_pro_no_listo'] = a['ready'] is False
                    R[f'ok_{k}_tu_mes_sin_la_frase'] = not a['enTuMes']
                    R[f'ok_{k}_consejo_con_la_frase'] = frase in a['tour'] and ESP[lang] in a['tour']
                R[f'errores_{k}'] = errs
                await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-q1', caso)
