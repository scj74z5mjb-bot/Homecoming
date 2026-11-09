"""q17 · L32 4b-a (LENGUAJE 23; 6m.2; 8e 10 A; Revisión 3; Q1, Q12): el ahorro en Tu plata, con «Agregué» y «Usé» debajo de la barra y dos
cajitas en color papel con borde --hair: «Siguiente paso ›» y «Entradas y salidas ›». Desde la v7.83 (spec 6z.1) la tarjeta está solo en Progreso.
Desde la v7.111 (spec 6cb.2, Y2): las dos cajitas pasan a dos filas finas con ›, una debajo de la otra: «Siguiente paso · faltan ₡X ›» (lo que falta, de mi
modelo) y «Entradas y salidas · N ›»; se mide eso en vez del papel, el borde por los cuatro lados, el lado a lado y el monto del escalón.

Qué mide (390, 375 y 320 en español, 375 y 440×956 en inglés, 390 de noche; y el ejemplo «base» de Ajustes a 390):
  - en la tarjeta del ahorro (la del rótulo eb_fund en Tu plata): la barra de 18 px (±1), y «Agregué»/«Usé» (sav_add, sav_use) debajo de ella;
  - debajo de esos botones, dos cajitas, cada una un botón entero con una sola «›»: la de «Siguiente paso» (sav_next_eb, texto nuevo de 8f 14)
    y la de «Entradas y salidas» (fl_open);
  - las dos con fondo --paper y borde --hair (por los cuatro lados), de día y de noche;
  - a 360 px o más van lado a lado (mismo borde de arriba ±2); debajo de 360, en columna (6m.2);
  - «Siguiente paso» dice el monto del siguiente escalón de mi modelo (semana = lo básico × 12 ÷ 52, 1, 2 y 3 meses; hacia arriba): con EST,
    ₡400,000; y abre una hoja con la frase larga sav_goal (v7.66.2, spec 6r.4 a: con sus números en cajitas), con lo que falta y el mes de mi modelo (EST: faltan ₡250,000, ₡20,000 al mes,
    13 meses → noviembre de 2027);
  - «Entradas y salidas» dice cuántas hay (EST: 1; con el ejemplo, las del estado que guardó la app) y abre la hoja fl_h;
  - sin ahorro y sin nada anotado, «Entradas y salidas» no sale (Revisión 3; ya se cumple en la v7.63, que tampoco muestra su botón).
Control: la tarjeta del ahorro, la barra y los dos botones se encuentran; el modelo da ₡400,000 y 13 meses con EST (assert al cargar).
Con la v7.63 falla: no hay cajitas (Entradas y salidas es un botón ancho sin número; el escalón está en una línea «runway» sin botón).

Supuestos: la barra es el elemento de la tarjeta de 17 a 19 px de alto y de la mitad del ancho de la tarjeta o más, sin texto; el número de
«Entradas y salidas» es el primer número del texto de la cajita fuera del rótulo; «color papel» es el token --paper (el spec no da otro).
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import (CAJITA_JS, EST, HOY, TX, abierta, a_pestana, cargar_ejemplo, cerrar_hoja, color_token, entradas_salidas, estado_app, js,  # noqa: E402
                   mismo_color, money, numero, siguiente_escalon, solo_este, t, texto_hoja, titulo_hoja, tocar_marcado)


def falta_y_mes(est):
    """Lo que falta para el siguiente escalón (hacia arriba) y el mes en que se llega guardando lo de cada mes: (falta, índice de mes, año)."""
    s = siguiente_escalon(est)
    if s is None:
        return None
    falta = math.ceil(s - est['fund']['balance'])
    m = est['fund'].get('monthly', 0)
    if m < 1:
        return falta, None, None
    n = math.ceil(falta / m)
    tot = HOY.month - 1 + n
    return falta, tot % 12, HOY.year + tot // 12


assert siguiente_escalon(EST()) == 400000 and falta_y_mes(EST()) == (250000, 10, 2027)

AHORRO_JS = CAJITA_JS + r"""
const [eb,add,use,sig,fl]=arg;const L=busca(view(),eb,'igual');const rot=L.find(e=>tarjetaDe(e))||L[0];if(!rot)return {tarjeta:null};const card=tarjetaDe(rot);if(!card)return {tarjeta:null};
const cr=card.getBoundingClientRect();
const barras=[...card.querySelectorAll('*')].filter(x=>{if(!vis(x))return false;const r=x.getBoundingClientRect();return r.height>=17&&r.height<=19&&r.width>=cr.width*.5&&!n(x.textContent)}).map(R);
const bt=k=>{const e=busca(card,k,'igual')[0];const b=e&&(botonDe(e)||e);return b?R(b):null};
const cj=k=>{const e=busca(card,k,'empieza').concat(busca(view(),k,'empieza'));for(const x of e){const b=botonDe(x);if(b&&lo(b.textContent)!==lo(k)){ /* una cajita trae algo más que el rótulo (en la v7.63, «Entradas y salidas» es un botón con solo el rótulo) */
  const q=getComputedStyle(b);const ch=(b.textContent.match(/›/g)||[]).length;const resto=n(b.textContent).replace(/›/g,' ').slice(k.length).trim();
  return {rect:R(b),fondo:q.backgroundColor,borde:['Top','Right','Bottom','Left'].map(s=>[parseFloat(q['border'+s+'Width']),q['border'+s+'Style'],q['border'+s+'Color']]),chev:ch,texto:n(b.textContent),resto,en_tarjeta:card.contains(b)}}}return null};
return {tarjeta:R(card),barras,add:bt(add),use:bt(use),sig:cj(sig),fl:cj(fl)}"""


async def medir(pg, R, k, est, lang, W):
    # v7.82 · spec 6w.7 («Todo», Wilmer 30 oct 04:22:21Z): en Tu plata quedan el saldo, «Agregué» y «Usé» y la fila «Cómo va tu ahorro ›»; la barra
    # de 18 px y las dos cajitas («Siguiente paso», «Entradas y salidas») pasan a la tarjeta del ahorro de Progreso, con el mismo código
    # v7.83 · spec 6z.1 (Wilmer, tarjeta 30 oct 20:05:45Z «A: todo a Progreso»): la tarjeta del ahorro sale de Tu plata entera; «Agregué» y «Usé»
    # van en la de Progreso, debajo de la barra y arriba de las cajitas. Hasta la v7.82.1: ok_control_{k}_botones (en Tu plata) y ok_{k}_tu_plata_fila_como_va
    sig_txt = TX[lang]['sav_next_eb']
    await a_pestana(pg, 'savings')
    dt = await pg.evaluate(js(AHORRO_JS), [await t(pg, 'eb_fund'), await t(pg, 'sav_add'), await t(pg, 'sav_use'), sig_txt, await t(pg, 'fl_open')])
    R[f'info_{k}_tu_plata'] = dt
    R[f'ok_{k}_tu_plata_sin_tarjeta_del_ahorro'] = dt.get('tarjeta') is None
    R[f'ok_{k}_tu_plata_sin_agregue_ni_use'] = not await pg.evaluate(js("return [arg[0],arg[1]].some(k=>busca(view(),k,'igual').some(e=>vis(botonDe(e)||e)))"), [await t(pg, 'sav_add'), await t(pg, 'sav_use')])
    await a_pestana(pg, 'progress')
    d = await pg.evaluate(js(AHORRO_JS), [await t(pg, 'eb_fund'), await t(pg, 'sav_add'), await t(pg, 'sav_use'), sig_txt, await t(pg, 'fl_open')])
    R[f'info_{k}'] = d
    R[f'ok_control_{k}_tarjeta'] = d.get('tarjeta') is not None
    bar = (d.get('barras') or [None])[0]
    R[f'ok_{k}_barra_18'] = bar is not None
    R[f'ok_{k}_agregue_y_use_debajo_de_la_barra'] = bool(bar and d.get('add') and d.get('use')) and min(d['add'][1], d['use'][1]) >= bar[3] - 1   # 6z.1
    papel, pelo = await color_token(pg, '--ink'), await color_token(pg, '--hair')  # «color papel, como en la Q»: la Q usó --ink (fondo de la página: #F6F1E7 de día)
    for nm in ('sig', 'fl'):
        c = d.get(nm)
        R[f'ok_{k}_hay_cajita_{nm}'] = c is not None
        if not c:
            continue
        R[f'ok_{k}_{nm}_una_flechita'] = c['chev'] == 1
        # v7.111 · spec 6cb.2 (Y2): «las dos cajitas pasan a dos filas finas con ›»: ya no son cajitas (sin fondo papel ni borde por los cuatro lados);
        # una fila fina: sin fondo propio y sin borde a los lados, con su raya --hair arriba o abajo, como las demás filas con ›
        R[f'ok_{k}_{nm}_fila_sin_fondo'] = c['fondo'] in ('rgba(0, 0, 0, 0)', 'transparent')
        R[f'ok_{k}_{nm}_fila_raya_hair'] = not any(w > 0 and s != 'none' for w, s, _ in (c['borde'][1], c['borde'][3])) and \
            any(w > 0 and s != 'none' and mismo_color(col, pelo) for w, s, col in (c['borde'][0], c['borde'][2]))
        R[f'ok_{k}_{nm}_debajo_de_la_barra'] = bool(bar) and c['rect'][1] >= bar[3] - 1
        R[f'ok_{k}_{nm}_debajo_de_agregue_y_use'] = bool(d.get('add') and d.get('use')) and c['rect'][1] >= max(d['add'][3], d['use'][3]) - 1   # v7.83 · 6z.1: el orden de la v7.81
    s, f = d.get('sig'), d.get('fl')
    if s and f:
        # v7.111 · 6cb.2: dos filas, una debajo de la otra, en todos los anchos (antes, 6m.2: lado a lado a 360 o más), del mismo ancho (±2)
        R[f'ok_{k}_en_columna'] = s['rect'][3] <= f['rect'][1] + 1 and abs((s['rect'][2] - s['rect'][0]) - (f['rect'][2] - f['rect'][0])) <= 2
    esc = siguiente_escalon(est)
    if s:
        # v7.111 · 6cb.2: la fila dice «Siguiente paso · faltan ₡12,308 ›»: lo que falta para el siguiente escalón de mi modelo (hacia arriba), con el texto que ya
        # existía (sav_miss, 6n.5 d); con el escalón ya cumplido (falta 0), el monto del escalón. Antes la cajita traía el monto del escalón y «faltan…»
        fm0 = falta_y_mes(est)
        esp_sig = (await t(pg, 'sav_miss', amount=money(fm0[0], est.get('cur', '₡')))) if fm0 and fm0[0] > 0 else (money(esc, est.get('cur', '₡')) if esc is not None else None)
        R[f'info_{k}_siguiente_paso_esperado'] = esp_sig
        R[f'ok_{k}_siguiente_paso_dice_cuanto_falta'] = esp_sig is not None and s['resto'] == esp_sig
    if f:
        R[f'ok_{k}_entradas_y_salidas_dice_cuantas'] = numero(f['resto']) == entradas_salidas(est)
    # las hojas
    if s and await tocar_marcado(pg, "const e=busca(view(),arg,'empieza').map(x=>botonDe(x)).filter(Boolean);return e[e.length-1]||null", sig_txt):
        txt = await texto_hoja(pg)
        R[f'info_{k}_hoja_siguiente'] = txt[:300]
        fm = falta_y_mes(est)
        if fm and fm[1] is not None:
            meses = (await t(pg, 'month_names')).split(',')
            # v7.66.2 (spec 6r.4 a y p): la hoja ya no lleva la frase larga sino sus números en cajitas: «Te faltan» {missing}, «Ahorro al mes»
            # {monthly} y «Llegás» con el mes en corto (months_abbr) y la primera letra en mayúscula (6p.7). Se piden los tres, en ese orden
            cortos = (await t(pg, 'months_abbr')).split(',')
            mes = cortos[fm[1]] + ' ' + str(fm[2]); mes = mes[0].upper() + mes[1:]
            esperado = [money(fm[0], est.get('cur', '₡')), money(est['fund']['monthly'], est.get('cur', '₡')), mes]
            R[f'info_{k}_cajitas_esperadas'] = esperado
            pos = [txt.find(x) for x in esperado]
            R[f'ok_{k}_siguiente_abre_las_cajitas_de_la_frase'] = await abierta(pg) and all(p >= 0 for p in pos) and pos == sorted(pos)
        await cerrar_hoja(pg)
    if f and await tocar_marcado(pg, "const e=busca(view(),arg,'empieza').map(x=>botonDe(x)).filter(Boolean);return e[e.length-1]||null", await t(pg, 'fl_open')):
        R[f'ok_{k}_entradas_abre_fl_h'] = await abierta(pg) and await titulo_hoja(pg) == await t(pg, 'fl_h')
        await cerrar_hoja(pg)


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (390, 844, 'es', 'dark'), (375, 667, 'es', 'light'), (320, 568, 'es', 'light'),
                             (375, 667, 'en', 'light'), (440, 956, 'en', 'dark')):
        k = f'{W}_{lang}_{tema}'
        est = EST(lang=lang, theme=tema)
        ctx, pg, errs = await nueva(W=W, H=H, est=est)
        await medir(pg, R, k, est, lang, W)
        R[f'errores_{k}'] = errs; await ctx.close()
    # Revisión 3: sin ahorro y sin nada anotado no sale «Entradas y salidas» (como hoy el botón); con lo de EST, sí (arriba)
    for lang in ('es', 'en'):
        k = f'390_{lang}_sin_ahorro'
        ctx, pg, errs = await nueva(W=390, H=844, est=EST(lang=lang, fund={'balance': 0, 'monthly': 20000, 'log': []}))
        await a_pestana(pg, 'progress')   # v7.82 · 6w.7
        R[f'ok_control_{k}_tarjeta'] = bool(await pg.evaluate(js("return busca(view(),arg,'igual').length"), await t(pg, 'eb_fund')))
        R[f'ok_{k}_sin_entradas_y_salidas'] = not await pg.evaluate(js("return busca(view(),arg,'empieza').some(e=>vis(botonDe(e)||e))"), await t(pg, 'fl_open'))
        R[f'errores_{k}'] = errs; await ctx.close()
    for lang in ('es', 'en'):
        k = f'390_{lang}_ejemplo_base'
        ctx, pg, errs = await nueva(W=390, H=844, est=EST(lang=lang, theme='light'))
        await cargar_ejemplo(pg, 'base')
        est = await estado_app(pg)
        R[f'info_{k}_modelo'] = {'escalon': siguiente_escalon(est), 'entradas': entradas_salidas(est), 'falta_y_mes': falta_y_mes(est)}
        await medir(pg, R, k, est, lang, 390)
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q17', caso)
