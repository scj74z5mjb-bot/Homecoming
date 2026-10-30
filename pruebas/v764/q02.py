"""q02 · 6m.1 f y 6m.2 (P18; LENGUAJE 2): las cuatro cajitas de Hoy, con los mismos números que la v7.63.

Qué mide, en Hoy, con EST (390 de día y de noche, 320, 375 y 440×956, español; 390 y 440 en inglés) y con tres ejemplos de Ajustes
(«Lo de siempre», «Compras a cuotas» y «Justo»; 390, español):
  - están las cuatro, por su rótulo: eb_hours, eb_until, eb_fund y eb_way, en ese orden (1 a 4 del spec);
  - cada una es un botón entero, sin otro botón ni enlace adentro y sin texto «Ver …»; una sola «›», arriba a la derecha;
  - el rótulo arriba y el número debajo; 44 px de alto o más; letra de 14 px o más (el spec, «Siempre»);
  - en 2 × 2 a 375, 390 y 440; en columna a 320 (debajo de 360);
  - blancas: el fondo es el de var(--card), de día y de noche (supuesto de p16: «blancas» = como una tarjeta);
  - los números, contra el modelo de _v764.py con el estado crudo: horas = deuda ÷ (salario ÷ horas), sin las compras a cuotas cuando hay
    una deuda con intereses (6l D2, que no cambia); lo que te queda (freeCash, 6l R regla 10) o «No alcanza por {amount}» (r_h_short);
    el ahorro; el % del camino (capital pagado ÷ (deuda + capital pagado));
  - debajo del número de «Hasta tu día de pago», «hasta el {payday}» (until_day, Q2) con el próximo día de pago; en el ahorro con lo básico,
    la línea de sav_months;
  - de Hoy se fueron «a {hourly} la hora de trabajo», la línea de las compras a cuotas, «Horas a casa» y «Ver de dónde sale» (6m.1 g).
Control: la pantalla es Hoy (está «Tu próximo pago») y el modelo da un número para cada cajita; los ejemplos se cargaron (el estado guardado
trae S.demo). Con la v7.63 falla porque no hay cajitas (los rótulos están en tarjetas con «Ver …» adentro).

Supuestos (el spec no los fija):
  - El rótulo se busca sin mayúsculas (6m.7 deja la mayúscula al CSS). El número es el texto con dígitos de letra más grande dentro de la cajita.
  - «En 2 × 2»: la 1 y la 2 en la misma fila (la 2 a la derecha), la 3 y la 4 en la fila de abajo. «En columna»: mismo borde izquierdo, una
    debajo de la otra, en el orden 1 a 4.
  - Las horas se comparan redondeadas (como hrs(): Math.round); el % del camino, redondeado a entero.
  - Los textos que se van se buscan con el texto de la v7.63 (escrito aquí), porque sus claves pueden salir del diccionario.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import (ANCHOS, EST, HOY, a_pestana, cajitas_hoy, cargar_ejemplo, color_token, dia_txt, estado_app, horas_hoy, js,  # noqa: E402
                   lo_que_te_queda, mismo_color, money, numero, pct_camino, proximo_pago, solo_este, t, tx, vivas)

ORDEN = ('eb_hours', 'eb_until', 'eb_fund', 'hoy_first')   # v7.82 · spec 6w.7: la cuarta cajita es «Se va primero» (antes eb_way, el %)
SE_FUERON = {'es': ['la hora de trabajo', 'no entran en estas horas', 'Horas a casa', 'Ver de dónde sale'],
             'en': ['per hour of work', 'they are not counted in these hours', 'Hours home', 'See how it adds up']}


def en_2x2(c):
    a, b, d, e = (c[k]['rect'] for k in ORDEN)
    return abs(a[1] - b[1]) <= 1.5 and b[0] >= a[2] - 0.5 and abs(d[1] - e[1]) <= 1.5 and e[0] >= d[2] - 0.5 and d[1] >= a[3] - 0.5 and abs(a[0] - d[0]) <= 1.5


def en_columna(c):
    rs = [c[k]['rect'] for k in ORDEN]
    return all(abs(r[0] - rs[0][0]) <= 1.5 for r in rs) and all(rs[i + 1][1] >= rs[i][3] - 0.5 for i in range(3))


async def medir(pg, R, k, est, lang, W):
    c = await cajitas_hoy(pg)
    R[f'info_{k}'] = {x: (v and {y: v[y] for y in ('texto', 'rect', 'numero', 'fondo', 'flechitas', 'letras_chicas')}) for x, v in c.items()}
    R[f'ok_control_{k}_es_hoy'] = await pg.evaluate(js("return busca(view(),arg,'empieza').length>0"), await t(pg, 'eb_next')) or \
        await pg.evaluate(js("return busca(view(),arg,'empieza').length>0"), await t(pg, 'focus_done_t'))
    hay = all(c.get(x) for x in ORDEN)
    R[f'ok_{k}_estan_las_cuatro'] = hay
    if not hay:
        return
    its = [c[x] for x in ORDEN]
    R[f'ok_{k}_boton_entero_sin_enlace'] = all(i['es_boton'] and i['botones_dentro'] == 0 and not i['enlace_ver'] for i in its)
    R[f'ok_{k}_una_flechita_arriba_a_la_derecha'] = all(i['flecha_arriba_derecha'] for i in its)
    R[f'ok_{k}_rotulo_arriba_numero_debajo'] = all(i['rotulo_arriba'] and i['numero_debajo'] for i in its if i['numero'])
    R[f'ok_{k}_44_de_alto'] = all(i['rect'][3] - i['rect'][1] >= 44 for i in its)
    R[f'ok_{k}_letra_14_o_mas'] = all(not i['letras_chicas'] for i in its)
    R[f'ok_{k}_{"en_columna" if W < 360 else "en_2x2"}_en_orden'] = en_columna(c) if W < 360 else en_2x2(c)
    R[f'ok_{k}_dentro_de_la_pantalla'] = all(i['rect'][0] >= -0.5 and i['rect'][2] <= W + 0.5 for i in its)
    card = await color_token(pg, '--card')
    R[f'ok_{k}_blancas'] = all(mismo_color(i['fondo'], card) for i in its)
    # números contra el modelo
    cur = est.get('cur', '₡')
    h = horas_hoy(est)
    R[f'info_{k}_modelo'] = {'horas': round(h, 2), 'te_queda': lo_que_te_queda(est), 'ahorro': est['fund']['balance'], 'camino': round(pct_camino(est), 2)}
    R[f'ok_{k}_horas'] = numero(c['eb_hours']['numero']) == int(h + 0.5)
    free = lo_que_te_queda(est)
    tu = c['eb_until']['texto']
    if not (est['essentials'] > 0):
        R[f'ok_{k}_hasta_sin_lo_basico'] = (await t(pg, 'until_need_ess')) in tu
    elif free >= 0:
        R[f'ok_{k}_hasta_lo_que_te_queda'] = numero(c['eb_until']['numero']) == free and money(free, cur) in tu
        pd = proximo_pago(HOY, est['payday'])
        R[f'ok_{k}_hasta_el_dia_de_pago'] = tx(lang, 'until_day', payday=dia_txt(pd.day, lang)) in tu
    else:
        R[f'ok_{k}_hasta_no_alcanza'] = (await t(pg, 'r_h_short', amount=money(-free, cur))) in tu
    R[f'ok_{k}_ahorro'] = numero(c['eb_fund']['numero']) == est['fund']['balance'] and money(est['fund']['balance'], cur) in c['eb_fund']['texto']
    if est['essentials'] > 0 and est['fund']['balance'] > 0:
        suf = (await t(pg, 'sav_months', months='§')).split('§')[-1].strip()
        R[f'ok_{k}_ahorro_con_meses_de_lo_basico'] = suf in c['eb_fund']['texto']
    R[f'ok_{k}_se_va_primero'] = bool(__import__('re').search(r'\b20\d\d\b', c['hoy_first']['texto'])) and '%' not in c['hoy_first']['texto']   # v7.82 · 6w.7: mes corto y año de la próxima (lo exacto lo mide v782test c21)
    vista = await pg.evaluate(js("return n(view().innerText)"))
    R[f'ok_{k}_se_fueron_las_lineas_de_las_tarjetas'] = [s for s in SE_FUERON[lang] if s in vista] == []


async def caso(nueva):
    R = {}
    corridas = [(W, H, 'light', 'es') for W, H in ANCHOS] + [(390, 844, 'dark', 'es'), (390, 844, 'light', 'en'), (440, 956, 'dark', 'en')]
    for W, H, tema, lang in corridas:
        k = f'{W}_{tema}_{lang}'
        est = EST(theme=tema, lang=lang)
        ctx, pg, errs = await nueva(W=W, H=H, est=est)
        await a_pestana(pg, 'today')
        await medir(pg, R, k, est, lang, W)
        R[f'errores_{k}'] = errs; await ctx.close()
    for ej in ('base', 'cuotas', 'tight'):
        k = f'ejemplo_{ej}'
        ctx, pg, errs = await nueva(W=390, H=844, est=EST(theme='light'))
        await cargar_ejemplo(pg, ej)
        est = await estado_app(pg)
        R[f'ok_control_{k}_cargado'] = bool(est and est.get('demo') == ej and vivas(est))
        if est:
            await medir(pg, R, k, est, 'es', 390)
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q02', caso)
