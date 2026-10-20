"""t65-nuevos · spec 6n.12 (LENGUAJE 19; X8, X9, X10; 65-P3 A, Wilmer 20 oct, 01:56:57Z): los textos nuevos de T2 que no son de ¿Y si…? con cajitas.

  - apr_note_sh (hoja de una deuda con tasa supuesta): «Supuse {rate}% al año. Si sabés tu tasa, tocá «Cambiar».» (EN «I assumed {rate}% a year.
    If you know your rate, tap “Change”.»); la hoja tiene el botón «Cambiar» (r_change).
  - apr_note (Hoy): «Supuse {rate}% al año. Si sabés tu tasa, cambiala en Deudas.» / «I assumed {rate}% a year. If you know your rate, change it in Debts.».
  - rem_hint (hoja «Pagos de este mes», debajo del botón de recordatorios): «Un recordatorio por deuda (2 días antes y el mismo día) y otro el día
    de pago. Si cambiás tus deudas, tocalo otra vez.» / «One reminder per debt (2 days before and on the day) and one on payday. If you change your
    debts, tap it again.».
  - wi_extra_how (¿Y si…?, «Pongo un pago extra» que deja una deuda en cero): «Anotalo en Hoy, en «Anotar un pago extra», una vez por deuda: {parts}.»
    / «Log it on Today, in “Log an extra payment”, once per debt: {parts}.».
Qué mide, en español y en inglés: cada texto en el diccionario, tal cual, y en su pantalla (con la tasa 20 y 36.48; con ₡1,000,000 de pago extra,
que deja Tarjeta en cero y manda el resto a Préstamo). Hoy no dice apr_note_sh; la hoja de la deuda no dice el apr_note de Hoy.
Control: la hoja abre; Hoy muestra la línea de la tasa supuesta; ¿Y si…? da la instrucción.
Con la v7.64 falla: los cuatro textos son otros. Mutantes que tiene que agarrar: apr_note_sh también en Hoy; wi_extra_how viejo en inglés.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, estado, deuda, a_pestana, diccionario, esperar, t, cerrar_hoja  # noqa: E402

SH = {'es': 'Supuse {rate}% al año. Si sabés tu tasa, tocá «Cambiar».', 'en': 'I assumed {rate}% a year. If you know your rate, tap “Change”.'}
HOY = {'es': 'Supuse {rate}% al año. Si sabés tu tasa, cambiala en Deudas.', 'en': 'I assumed {rate}% a year. If you know your rate, change it in Debts.'}
REM = {'es': 'Un recordatorio por deuda (2 días antes y el mismo día) y otro el día de pago. Si cambiás tus deudas, tocalo otra vez.',
       'en': 'One reminder per debt (2 days before and on the day) and one on payday. If you change your debts, tap it again.'}
HOW = {'es': 'Anotalo en Hoy, en «Anotar un pago extra», una vez por deuda: {parts}.', 'en': 'Log it on Today, in “Log an extra payment”, once per debt: {parts}.'}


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
        R[f'ok_{lang}_apr_note_de_hoy_nuevo'] = bool(d) and d[lang].get('apr_note') == HOY[lang]
        R[f'ok_{lang}_rem_hint_nuevo'] = bool(d) and d[lang].get('rem_hint') == REM[lang]
        R[f'ok_{lang}_wi_extra_how_nuevo'] = bool(d) and d[lang].get('wi_extra_how') == HOW[lang]
        await a_pestana(pg, 'today')
        v = await pg.evaluate("()=>document.getElementById('view').innerText.replace(/[\\u00a0\\u202f]/g,' ')")
        R[f'ok_control_{lang}_hoy_con_la_linea'] = await pg.evaluate("()=>!!document.getElementById('aprNote')")
        R[f'ok_{lang}_hoy_dice_apr_note_nuevo'] = HOY[lang].replace('{rate}', '20') in v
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
        # «Pagos de este mes»: la línea debajo del botón de recordatorios
        await cerrar_hoja(pg)
        await pg.evaluate("()=>shMonth()"); await esperar(pg, 650)
        hm = await pg.evaluate("()=>{const b=document.querySelector('#sheet [data-action=reminders]');const p=b&&b.nextElementSibling;return {hay:!!b,txt:p?p.innerText.replace(/[\\u00a0\\u202f]/g,' '):''}}")
        R[f'ok_control_{lang}_pagos_del_mes_con_boton'] = hm['hay']
        R[f'ok_{lang}_rem_hint_debajo_del_boton'] = hm['txt'] == REM[lang]
        # ¿Y si…?: ₡1,000,000 de pago extra deja Tarjeta en cero y el resto va a Préstamo
        await cerrar_hoja(pg)
        await pg.evaluate("()=>{shWhatIf('extra');const a=document.getElementById('wAmt');a.value='1,000,000';a.dispatchEvent(new Event('input',{bubbles:true}))}"); await esperar(pg, 650)
        w = await pg.evaluate("()=>{const r=document.getElementById('wRes');return r?r.innerText.replace(/[\\u00a0\\u202f]/g,' '):''}")
        R[f'info_{lang}_y_si'] = w
        pre = HOW[lang].split('{parts}')[0]
        R[f'ok_control_{lang}_y_si_con_instruccion'] = ('Tarjeta' in w) and ('Préstamo' in w)
        R[f'ok_{lang}_y_si_dice_wi_extra_how_nuevo'] = any(l.startswith(pre) and l.endswith('.') and 'Tarjeta' in l and 'Préstamo' in l for l in w.split('\n'))
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-nuevos', caso)
