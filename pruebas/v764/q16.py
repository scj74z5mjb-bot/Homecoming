"""q16 · L32 1b-a y 7c-a (8f 8; Revisión 2; Q1, Q21): Tu plata sin la tarjeta del aguinaldo ni el consejo, y la cajita «Hasta tu día de pago» con los días.

Qué mide:
  - en Tu plata no está la tarjeta del aguinaldo (ni agui_t ni agui_sub ni el campo agui_amount a la vista; desde la v7.66, spec 6o.2, agui_t y agui_sub
    se borraron y se buscan ing_sug_h, ing_agui_when y agui_amount, y el campo #agui o #sAgui) ni el consejo (ninguno de los
    rótulos de consejo: mn_tip_eb, tip_eb_s, tip_eb_v);
  - debajo del rótulo de «Lo que te queda» (mn_left_eb) hay una cajita blanca (fondo --card), botón entero, con una sola «›», rótulo eb_until;
    su número es «{n} días» o «1 día» (days_n / days_one, textos de 8f 14 en los dos idiomas) y debajo «hasta el {payday}» (until_day);
  - n sale de mi modelo (Revisión 2: desde hoy hasta el próximo día de pago, mínimo 1; el día de pago abre el período nuevo; un día que el mes
    no tiene es el último del mes) y {payday} es el día de ese próximo pago («30», «30th»). Fechas (reloj fijo, hora de Costa Rica):
      2 oct 2026, día 30 → 28 días, el 30 · 30 oct 2026, día 30 (el mismo día) → 31 días, el 30 de noviembre
      30 set 2026, día 31 (mes de 30) → 31 días, el 31 de octubre · 27 feb 2027, día 30 → 1 día, el 28 · 31 ene 2027, día 30 → 28 días, el 28;
  - tocar la cajita abre la hoja del día de pago (título f_payday, con un campo).
Anchos: el 2 oct a 320, 375, 390 y 440×956 en español y a 375 y 440 en inglés, a 390 de noche; las otras fechas a 390 en los dos idiomas.
Control: el rótulo mn_left_eb está en Tu plata; mi modelo da 28, 31, 31, 1 y 28 (assert al cargar el archivo).
Con la v7.63 falla: está la tarjeta del aguinaldo y el consejo (#moneyTip), y no hay cajita de los días.

Supuestos: la cajita se busca por su rótulo eb_until dentro de la pantalla (no el del recorrido); «debajo» = su borde de arriba no queda por
encima del borde de abajo del rótulo mn_left_eb (puede ir dentro o fuera de la tarjeta, el spec no lo fija); «blanca» = el token --card,
como las de Hoy (6m.2).
"""
import datetime, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import (CAJITA_JS, EST, abierta, a_pestana, cerrar_hoja, color_token, dia_txt, dias_hasta_pago, js, mismo_color, proximo_pago,  # noqa: E402
                   solo_este, t, titulo_hoja, tocar_marcado, tx)

FECHAS = [('2026-10-02', 30), ('2026-10-30', 30), ('2026-09-30', 31), ('2027-02-27', 30), ('2027-01-31', 30)]
assert [dias_hasta_pago(datetime.date.fromisoformat(d), P) for d, P in FECHAS] == [28, 31, 31, 1, 28]

PIEZAS_JS = CAJITA_JS + r"""
const [L,izq,tips,agui]=arg;const c=cajitaDe(L);const iz=busca(view(),izq,'igual')[0]||null;
const hay=k=>busca(view(),k,'igual').length;
return {cajita:c,izq:iz?R(iz):null,tips:tips.map(hay),agui:agui.map(hay),moneyTip:!!document.getElementById('moneyTip'),campo_agui:['agui','sAgui'].some(i=>document.getElementById(i)&&vis(document.getElementById(i)))}"""


async def caso(nueva):
    R = {}
    confs = [(W, H, l, tm, FECHAS[0]) for (W, H, l, tm) in ((320, 568, 'es', 'light'), (375, 667, 'es', 'light'), (390, 844, 'es', 'light'), (390, 844, 'es', 'dark'),
                                                           (440, 956, 'es', 'light'), (375, 667, 'en', 'light'), (440, 956, 'en', 'light'))]
    confs += [(390, 844, l, 'light', f) for f in FECHAS[1:] for l in ('es', 'en')]
    for W, H, lang, tema, (dia, P) in confs:
        k = f'{W}_{lang}_{tema}_{dia}_{P}'
        hoy = datetime.date.fromisoformat(dia)
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, theme=tema, payday=P), reloj=dia + 'T10:00:00-06:00')
        await a_pestana(pg, 'savings')
        tips = [await t(pg, x) for x in ('mn_tip_eb', 'tip_eb_s', 'tip_eb_v')]
        agui = [await t(pg, x) for x in ('ing_sug_h', 'ing_agui_when', 'agui_amount')]   # v7.66 · spec 6o.2 a: agui_t y agui_sub se borraron (t() daba None); se buscan los textos de la hoja nueva
        d = await pg.evaluate(js(PIEZAS_JS), [await t(pg, 'eb_until'), await t(pg, 'mn_left_eb'), tips, agui])
        c = d['cajita']
        R[f'info_{k}'] = d
        R[f'ok_control_{k}_lo_que_te_queda'] = d['izq'] is not None
        R[f'ok_{k}_sin_tarjeta_del_aguinaldo'] = not any(d['agui']) and not d['campo_agui']
        R[f'ok_{k}_sin_consejo'] = not any(d['tips']) and not d['moneyTip']
        n = dias_hasta_pago(hoy, P)
        num = tx(lang, 'days_one') if n == 1 else tx(lang, 'days_n', n=n)
        bajo = tx(lang, 'until_day', payday=dia_txt(proximo_pago(hoy, P).day, lang))
        R[f'info_{k}_espero'] = [num, bajo]
        R[f'ok_{k}_hay_cajita'] = bool(c and c['es_boton'])
        if c:
            resto = c['texto_sin_rotulo'].replace('›', ' ')
            R[f'ok_{k}_debajo_de_lo_que_te_queda'] = bool(d['izq']) and c['rect'][1] >= d['izq'][3] - 1
            R[f'ok_{k}_blanca'] = mismo_color(c['fondo'], await color_token(pg, '--card'))
            R[f'ok_{k}_una_flechita'] = len(c['flechitas']) == 1
            R[f'ok_{k}_dice_los_dias'] = c['numero'] == num
            R[f'ok_{k}_dice_hasta_el'] = bajo in ' '.join(resto.split())
            R[f'ok_{k}_dias_antes_que_hasta_el'] = num in resto and bajo in ' '.join(resto.split()) and ' '.join(resto.split()).index(num) < ' '.join(resto.split()).index(bajo)
            if await tocar_marcado(pg, "const els=busca(view(),arg,'empieza');for(const e of els){const b=botonDe(e);if(b)return b}return null", await t(pg, 'eb_until')):
                tit = await titulo_hoja(pg)
                campo = await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&!!s.querySelector('input')}")
                R[f'info_{k}_hoja'] = tit
                R[f'ok_{k}_abre_la_hoja_del_dia_de_pago'] = await abierta(pg) and tit == await t(pg, 'f_payday') and campo
            else:
                R[f'ok_{k}_abre_la_hoja_del_dia_de_pago'] = False
            await cerrar_hoja(pg)
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q16', caso)
