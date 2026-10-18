"""q04 · 6m.1 f 2 (8f 2; D3; PM3; Q2): «Hasta tu día de pago» no cambia de rótulo.

Qué mide en la cajita de Hoy (390 y 320 en español, 440×956 en inglés; de día y, a 390, de noche):
  - con plata que alcanza: el rótulo es eb_until, el número es lo que te queda (modelo) y debajo «hasta el {payday}» con el próximo día de pago;
  - cuando no alcanza (lo básico más los pagos pasan lo que te llega): el rótulo sigue siendo eb_until (no «No alcanza por», mn_short, ni
    «Hasta que te paguen») y el texto es r_h_short con lo que falta (modelo);
  - sin lo básico: el rótulo sigue y el texto es until_need_ess.
  - En los tres, la cajita no dice «Hasta que te paguen» / «Until you get paid» (el rótulo viejo, escrito aquí).
Control: la cajita se encuentra por su rótulo y el modelo da lo que falta (> 0) en el caso que no alcanza.
Con la v7.63 falla: «Hasta tu día de pago» es una tarjeta, no una cajita (no es un botón entero), y no dice «hasta el {payday}».

Supuestos: el rótulo es el texto de más arriba de la cajita y se compara sin mayúsculas; el día de pago dice «30» en español y «30th» en inglés.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import EST, HOY, a_pestana, cajitas_hoy, dia_txt, lo_que_te_queda, money, proximo_pago, solo_este, t, tx  # noqa: E402

VIEJO = {'es': 'hasta que te paguen', 'en': 'until you get paid'}


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (390, 844, 'es', 'dark'), (320, 568, 'es', 'light'), (440, 956, 'en', 'light')):
        for var, extra in (('alcanza', {}), ('no_alcanza', {'essentials': 800000}), ('sin_lo_basico', {'essentials': 0})):
            k = f'{W}_{lang}_{tema}_{var}'
            est = EST(lang=lang, theme=tema, **extra)
            ctx, pg, errs = await nueva(W=W, H=H, est=est)
            await a_pestana(pg, 'today')
            c = (await cajitas_hoy(pg)).get('eb_until')
            R[f'info_{k}'] = c and {x: c[x] for x in ('texto', 'texto_sin_rotulo', 'es_boton', 'rect')}
            R[f'ok_control_{k}_esta_el_rotulo'] = bool(c)
            rot = (await t(pg, 'eb_until')).lower()
            R[f'ok_{k}_es_una_cajita'] = bool(c) and c['es_boton'] and c['texto'].lower().startswith(rot)
            texto = (c or {}).get('texto', '')
            free = lo_que_te_queda(est)
            if var == 'alcanza':
                pd = proximo_pago(HOY, est['payday'])
                R[f'ok_{k}_lo_que_te_queda'] = money(free) in texto
                R[f'ok_{k}_hasta_el_dia_de_pago'] = tx(lang, 'until_day', payday=dia_txt(pd.day, lang)) in texto
            elif var == 'no_alcanza':
                R[f'ok_control_{k}_falta_plata'] = free < 0
                R[f'ok_{k}_dice_no_alcanza_por'] = (await t(pg, 'r_h_short', amount=money(-free))) in texto
                corto = (await t(pg, 'mn_short')) or ''
                R[f'ok_{k}_el_rotulo_no_cambia'] = bool(c) and not texto.lower().startswith(corto.lower()) and texto.lower().startswith(rot)
            else:
                R[f'ok_{k}_anota_lo_basico'] = (await t(pg, 'until_need_ess')) in texto
            R[f'ok_{k}_no_dice_el_rotulo_viejo'] = VIEJO[lang] not in texto.lower()
            R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q04', caso)
