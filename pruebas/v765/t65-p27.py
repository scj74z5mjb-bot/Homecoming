"""t65-p27 · spec 6n.5 a–h (P27; L32 4b; O1 «a»; 8f 13 A y 14 A; maqueta O) [Revisión R3], con 65-Q13 y 65-Q20 (v7.65.1): la cajita
«Siguiente paso» del ahorro, en Tu plata.

  - el rótulo y el monto grande no cambian: money(Math.ceil(paso));
  - debajo, «faltan {amount} · {month}» (sav_miss_when): {amount} = Math.ceil(paso − ahorro); {month} = el mes de {when} de sav_goal (el primero
    del mes de hoy más Math.ceil(lo que falta ÷ ahorro al mes) meses), corto: «ago. 2027», «set. 2027» (8e 11 B; en inglés «Aug 2027», «Sep 2027»);
  - sin mes (ahorro al mes menor que 1, o más de 600 meses, la rama de sav_goal_nomo): solo «faltan {amount}» (sav_miss);
  - con el ahorro en el último paso, sin «faltan» (h);
  - una línea con el «·» si cabe; si no, dos renglones sin el «·» (arriba «faltan {amount}», abajo el mes). Se mide al dibujar y al cambiar el
    ancho: aquí, si va en dos, se comprueba que la línea entera no cabía en el ancho de la cajita; si va en una, que no se sale. Se abre a 320 y se
    pasa a 440 sin recargar (y al revés), y tiene que quedar igual que abriendo en ese ancho;
  - la frase larga (sav_goal) sigue en la hoja que abre la cajita (g); v7.66.2 (spec 6r.4 a y p): la hoja lleva cajitas en vez de la frase, con los
    mismos números: «Te faltan» ₡250,000, «Ahorro al mes» ₡20,000 y «Llegás» con el mes en corto y mayúscula («Nov. 2027»; EN «Nov 2027»);
  - el «·» va derecho, sin cursiva (revisión de la v7.65.1; con c3bd8db falla: iba en un <i>).
Lo esperado sale de un modelo escrito aquí desde el spec (pasos: lo básico × 12 ÷ 52, × 1, × 2, × 3; el siguiente es el primero que el ahorro no
alcanza, con media centésima de tolerancia, como siguiente_escalon de la v7.64). Los meses cortos se copian del spec (8e 11 B).
Con 015aad1 falla: la cajita no tiene línea debajo del monto.
Mutantes que tiene que agarrar: {amount} = el paso entero; Math.floor en vez de Math.ceil; el mes largo; siempre una línea.
v7.111 · spec 6cb.2 (Y2): la cajita pasó a una fila fina («Siguiente paso · faltan ₡12,308 ›»): sin monto grande, sin el mes y sin los dos
renglones. Lo que se mide de la fila está en LEER_JS y revisar(); la hoja (g) no cambia. Con la v7.111 y la v7.112 la versión de antes falla
(no hay .num ni .sub); con Math.floor en savNext fallan semana, centimos y lo_basico_con_centimos (7 nov 2026).
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, EST, a_pestana, js, t, money, esperar, RENGLONES_JS  # noqa: E402

TX = {'es': {'when': 'faltan {amount} · {month}', 'miss': 'faltan {amount}'}, 'en': {'when': '{amount} to go · {month}', 'miss': '{amount} to go'}}
ABBR = {'es': 'ene.,feb.,mar.,abr.,may.,jun.,jul.,ago.,set.,oct.,nov.,dic.'.split(','), 'en': 'Jan,Feb,Mar,Apr,May,Jun,Jul,Aug,Sep,Oct,Nov,Dec'.split(',')}
HOY = (2026, 10)


def modelo(e, lang):
    """(monto grande, línea de abajo o '' ) según 6n.5. Desde la v7.111 (6cb.2) la fila muestra fila(...) de esto."""
    ess, f, mo = e['essentials'], e['fund']['balance'], e['fund'].get('monthly', 0)
    pasos = [ess * 12 / 52, ess, ess * 2, ess * 3]
    sig = next((x for x in pasos if f < x - .005), None)
    if sig is None:
        return money(math.ceil(ess * 3)), ''
    falta = math.ceil(sig - f)
    n = math.ceil(falta / mo) if mo >= 1 else None
    if n is None or n > 600:
        return money(math.ceil(sig)), TX[lang]['miss'].replace('{amount}', money(falta))
    y, m = HOY[0], HOY[1] - 1 + n
    y, m = y + m // 12, m % 12
    return money(math.ceil(sig)), TX[lang]['when'].replace('{amount}', money(falta)).replace('{month}', f'{ABBR[lang][m]} {y}')


def est(nombre):
    e = EST()
    F = e['fund']
    if nombre == 'nov':            # 150,000 de 400,000 con 20,000 al mes: 250,000, 13 meses → nov. 2027
        pass
    elif nombre == 'ago':          # con 25,000 al mes: 10 meses → ago. 2027
        F['monthly'] = 25000
    elif nombre == 'sept':         # 180,000: faltan 220,000, 11 meses → set. 2027
        F['balance'] = 180000
    elif nombre == 'semana':       # sin ahorro: el paso de una semana, 92,307.69 → 92,308; 5 meses → mar. 2027
        F['balance'] = 0
    elif nombre == 'centimos':     # 100.40: faltan 92,207.29 → 92,208
        F['balance'] = 100.40
    elif nombre == 'lo_basico_con_centimos':   # lo básico 333,333.33 y 333,000 ahorrados: el paso de un mes, faltan 333.33 → 334; 1 mes → nov. 2026
        e['essentials'] = 333333.33; F['balance'] = 333000
    elif nombre == 'dic_a_ene':    # 3 meses → ene. 2027 (cambia el año)
        F['balance'] = 340000
    elif nombre == 'sin_al_mes':   # ahorro al mes 0 → sin mes
        F['monthly'] = 0
    elif nombre == 'al_mes_menos_de_1':
        F['monthly'] = 0.5
    elif nombre == 'mas_de_600':   # 1 al mes: 250,000 meses
        F['monthly'] = 1
    elif nombre == 'ultimo_paso':  # ya tiene los 3 meses
        F['balance'] = 1200000
    elif nombre == 'paso_2':       # 500,000: el paso de dos meses (800,000), faltan 300,000 → 15 meses → ene. 2028
        F['balance'] = 500000
    return e


def fila(grande, linea, lang):
    """v7.111 · 6cb.2: el dato de la fila. Con lo que falta: «faltan {amount}» (la línea de 6n.5 sin « · {month}»); en el último paso, la meta cumplida
    (el monto grande de antes)."""
    return linea.split(' · ')[0] if linea else grande


CASOS = ['nov', 'ago', 'sept', 'semana', 'centimos', 'lo_basico_con_centimos', 'dic_a_ene', 'sin_al_mes', 'al_mes_menos_de_1', 'mas_de_600', 'ultimo_paso', 'paso_2']

# v7.111 · spec 6cb.2 (Y2, elegida por Wilmer el 6 nov 17:36:26Z): «En Ahorro de emergencia, las dos cajitas pasan a dos filas finas con ›:
# «Siguiente paso · faltan ₡12,308 ›» y «Entradas y salidas · 0 ›».» La cajita (rótulo, monto grande y la línea «faltan {amount} · {month}» en uno o
# dos renglones, 6n.5 a–f y 65-Q13/Q20) ya no existe: #savNext es una fila (door: .dl el rótulo, .val el dato, .chev la flechita). Lo que se mide
# ahora: el rótulo de siempre; el dato, «faltan {amount}» (sav_miss) con {amount} = Math.ceil(paso − ahorro) como en 6n.5, sin el mes (la fila no
# lo lleva; el mes queda en la hoja, 6n.5 g / 6r.4 a / 6ba.9); con el ahorro en el último paso, la meta cumplida (goal_done y el monto de los tres
# meses, lo que la cajita mostraba en grande, 6n.5 h); el dato en un renglón y dentro de la fila, a 320, 375, 390 y 440 y al cambiar el ancho.
LEER_JS = RENGLONES_JS + r"""
const c=document.getElementById('savNext');if(!c)return null;c.scrollIntoView({block:'center'});
const dl=c.querySelector('.dl'),val=c.querySelector('.val'),chev=c.querySelector('.chev');
const cr=c.getBoundingClientRect();
return {fila:c.tagName==='BUTTON'&&c.classList.contains('door'),rotulo:dl?n(dl.textContent):null,valor:val?n(val.textContent):null,renglones_valor:val?renglones(val):0,
  dentro:!!val&&!!chev&&c.scrollWidth<=c.clientWidth+1&&val.getBoundingClientRect().right<=chev.getBoundingClientRect().left+.5&&chev.getBoundingClientRect().right<=cr.right+.5,
  desborda:desbordaPagina()}"""


def revisar(R, k, d, valor):
    """La fila de 6cb.2: el dato exacto, en un renglón y dentro de la fila (antes de la v7.111: la línea de la cajita, en uno o dos renglones)."""
    R[f'ok_{k}_fila_valor'] = d['valor'] == valor
    R[f'ok_{k}_fila_un_renglon'] = d['renglones_valor'] == 1
    R[f'ok_{k}_no_se_sale'] = bool(d['dentro'])


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        for nombre in CASOS:
            k = f'{lang}_{nombre}'
            e = est(nombre); e['lang'] = lang
            grande, linea = modelo(e, lang)
            valor = fila(grande, linea, lang)
            R[f'info_{k}_modelo'] = [grande, linea, valor]
            ctx, pg, errs = await nueva(390, 844, est=e)
            await a_pestana(pg, 'progress')  # v7.82 · spec 6w.7: «Siguiente paso» pasó a Progreso
            d = await pg.evaluate(js(LEER_JS))
            R[f'info_{k}'] = d
            R[f'ok_control_{k}_fila'] = d is not None and d['fila']
            if d:
                R[f'ok_{k}_rotulo'] = d['rotulo'] == await t(pg, 'goal_done' if nombre == 'ultimo_paso' else 'sav_next_eb')
                revisar(R, k, d, valor)
            # v7.111 · 6cb.2: la fila no lleva el «·» ni el mes de la cajita (el «·» sin cursiva de la v7.65.1 ya no aplica): lo cubre ok_*_fila_valor
            if nombre == 'nov':   # g, con 6r.4 a (v7.66.2): la hoja lleva las cajitas con lo de la frase larga (sav_goal), el mes en corto con mayúscula
                await pg.click('#savNext'); await esperar(pg, 650)
                caj = await pg.evaluate("()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return [];return [...s.querySelectorAll('#snRows .runway')].map(c=>[c.firstElementChild.firstChild.textContent,c.querySelector('strong').textContent].map(x=>x.replace(/[\\u00a0\\u202f]/g,' ').trim()))}")   # v7.101 · spec 6ba.9 1 a: la hoja «Siguiente paso» es de filas (#snRows .runway: rótulo y número), ya no de cajitas (.eyebrow y .num); mismas cuatro, mismo orden
                corto = {'es': 'Nov. 2027', 'en': 'Nov 2027'}[lang]
                R[f'info_{k}_hoja'] = caj
                R[f'ok_{k}_hoja_cajitas_con_lo_de_la_frase'] = [money(250000), money(20000), corto] == [c[1] for c in caj if len(c) > 1][1:4] and await t(pg, 'sav_goal') is not None
            R[f'errores_{k}'] = errs; await ctx.close()
        # anchos: 320, 375, 390, 440 y cambiar el ancho sin recargar (65-Q13)
        for nombre in ('nov', 'sept', 'paso_2'):
            e = est(nombre); e['lang'] = lang
            grande, linea = modelo(e, lang)
            valor = fila(grande, linea, lang)
            vistos = {}
            for W, H in ((320, 568), (375, 667), (390, 844), (440, 956)):
                k = f'{lang}_{nombre}_{W}'
                ctx, pg, errs = await nueva(W, H, est=e)
                await a_pestana(pg, 'progress')  # v7.82 · spec 6w.7: «Siguiente paso» pasó a Progreso
                d = await pg.evaluate(js(LEER_JS))
                R[f'info_{k}'] = d; vistos[W] = d and d['renglones_valor']
                if d:
                    revisar(R, k, d, valor)
                R[f'ok_{k}_sin_desborde'] = bool(d) and d['desborda'] is False
                R[f'errores_{k}'] = errs; await ctx.close()
            R[f'info_{lang}_{nombre}_renglones_por_ancho'] = vistos
            for W0, W1 in ((320, 440), (440, 320)):
                k = f'{lang}_{nombre}_{W0}_a_{W1}'
                ctx, pg, errs = await nueva(W0, 568 if W0 == 320 else 956, est=e)
                await a_pestana(pg, 'progress')  # v7.82 · spec 6w.7: «Siguiente paso» pasó a Progreso
                await pg.set_viewport_size({'width': W1, 'height': 568 if W1 == 320 else 956}); await esperar(pg, 500)
                d = await pg.evaluate(js(LEER_JS))
                R[f'info_{k}'] = d
                if d:
                    revisar(R, k, d, valor)
                    R[f'ok_{k}_igual_que_abriendo_en_{W1}'] = d['renglones_valor'] == vistos.get(W1)
                R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p27', caso)
