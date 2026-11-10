"""v797/an5.py · prueba independiente de la v7.97, spec 6an.5 (del 1 al 15 la cajita de la quincena en Tu plata es q1' + mín(0, q2'); del 16 sigue 6an.4).

Regla 12: la escribió un agente que NO construyó el cambio, desde el texto de 6an.5 (y 6an.1, 6an.2, 6an.4, 6ad.2 nota E y 6q.3 N6 para q1' y q2').
De la app se usa solo lo que ya existía para LLEGAR y LEER (como v795/an4.py): estado en localStorage (est_base de pruebas/v780/_v780.py con la quincena
encendida, PRO apagado, gastos en «Otros», día de pago 30), pestaña Tu plata, la cajita (.cajita con rótulo «Esta quincena…»/«This paycheck…»: .num y .sub),
shQuin() y las cajas #pfQB1 y #pfQB2 de la hoja (que 6an.5.3 dice que no cambian).

Cómo salen q1' y q2' (modelo propio, sin llamar a nada de la app): inc ₡1,150,000; lo básico ₡800,000 (e1 = e2 = ₡400,000); ahorro ₡100,000 entero en la
segunda; a1 = lo que entra del 1 al 15. q1 = a1 − 400,000; q2 = (inc − a1) − 400,000 − 100,000 = 650,000 − a1. G = lo de «Otros» desde el día de pago (30 del
mes anterior) hasta hoy; del 1 al 15, G1 = G y G2 = 0; desde el 16, G1 = lo de antes del 16 y G2 = lo del 16 en adelante. q1' = q1 − G1; q2' = q2 − G2.
Ejemplo de la tarjeta (6an.5): q1' = 150,000 y q2' = −300,000 salen de a1 = 950,000 (q1 = 550,000; q2 = −300,000) y ₡400,000 en «Otros» el 8 (q1' = 150,000).
Cajita esperada: h = 1 → q1' + mín(0, q2')  (6an.5.1); h = 2 → q2' + mín(0, q1')  (6an.4.1). Segundo control: la misma regla sobre los «Te queda» que
muestra la hoja (shQuin), que no cambia.
Spec 6bl.1, v7.113: del 16 al fin de mes la cajita es «Lo que te queda» del mes. El modelo lo calcula aparte, sin pasar por las quincenas:
queda = inc − lo básico − ahorro − lo de «Otros» desde el día de pago (6bl.1: es lo mismo que q1' + q2', y el modelo lo comprueba). La regla sobre la hoja,
del 16, es q1' + q2'. Del 1 al 15 no cambia. «Desde el 16 lo que sobró no se suma» ya no aplica y se reemplazó por «desde el 16 es lo que te queda».

Casos: numero (cajita contra el modelo y contra la hoja, ES y EN) y hoja (tocar la cajita abre la hoja con sus dos «Te queda» sin cambio).
Falla con la v7.96 solo en los del 1 al 15 con q2' < 0. Desde la v7.113 (spec 6bl.1) también falla con la v7.112 en los del 16 en adelante con q1' > 0.
Todo caso exige cero errores de consola.
Uso:  cd pruebas && CHROME=... python v797/an5.py [carpeta de la app]   (por defecto ../app; o APP=ruta/index.html o carpeta; mismo manejo que _v790)
"""
import asyncio, json, os, re, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
sys.path.insert(0, os.path.join(AQUI, '..', 'v780'))
from _v790 import (esperar, ok, resultado, es_control, async_playwright, CHROME, SOLO, FUENTE, LETRA)  # noqa: E402
from _v780 import hacer_nueva, est_base, gasto  # noqa: E402

QN = {'es': {1: 'Esta quincena · del 1 al 15', 2: 'Esta quincena · del 16 al fin de mes'},      # 6an.2
      'en': {1: 'This paycheck · 1st to 15th', 2: 'This paycheck · 16th to end of month'}}       # 6an.4.2
FALTA = {'es': 'te falta', 'en': 'short'}
QUEDA = {'es': 'te queda', 'en': 'left'}
RE_ROTULO = r'^(Esta quincena|This half|This paycheck)'
INC, E1, E2, FONDO = 1150000, 400000, 400000, 100000


def modelo(hoy, a1, gastos):
    dia = int(hoy[8:10]); h = 1 if dia <= 15 else 2
    q1 = a1 - E1; q2 = (INC - a1) - E2 - FONDO
    en_per = [(m, d) for m, d in gastos if d <= hoy]
    if h == 1:
        g1, g2 = sum(m for m, _ in en_per), 0
    else:
        g1 = sum(m for m, d in en_per if int(d[8:10]) < 16); g2 = sum(m for m, d in en_per if int(d[8:10]) >= 16)
    q1p, q2p = q1 - g1, q2 - g2
    # «Lo que te queda» del mes, sin pasar por las quincenas: lo que entra − lo básico − el ahorro − lo gastado desde el día de pago
    queda = INC - (E1 + E2) - FONDO - sum(m for m, _ in en_per)
    assert queda == q1p + q2p, (queda, q1p, q2p)        # spec 6bl.1: es lo mismo que q1' + q2' (6ad)
    # spec 6an.5: del 1 al 15, q1' + mín(0, q2'). Spec 6bl.1, v7.113: del 16 al fin de mes, «Lo que te queda» (antes, 6an.4: q2' + mín(0, q1'))
    return {'h': h, 'q1p': q1p, 'q2p': q2p, 'queda': queda, 'caj': q1p + min(0, q2p) if h == 1 else queda}


def cajita_de(h, q1p, q2p):
    # la regla aplicada a los dos «Te queda» de la hoja; del 16, desde la v7.113 (spec 6bl.1), q1' + q2' (antes q2' + mín(0, q1'))
    return q1p + min(0, q2p) if h == 1 else q1p + q2p


def plata(n):
    return ('−' if n < 0 else '') + '₡' + f'{abs(n):,}'


def cifra(s):
    if not s:
        return None
    m = re.search(r'(\d[\d,]*)(\.\d+)?', s)
    if not m or (m.group(2) and float(m.group(2)) != 0):
        return None
    v = int(m.group(1).replace(',', ''))
    return -v if s.strip().startswith(('−', '-')) else v


# (nombre, hoy, a1, [(monto «Otros», fecha)], qué prueba)
ESC = [
    ('d10_tarjeta',        '2026-10-10', 950000, [(400000, '2026-10-08')], "el ejemplo de la tarjeta: q1' 150,000 y q2' −300,000 → −150,000 «te falta»"),
    ('d10_suma_queda',     '2026-10-10', 700000, [],                       "q1' 300,000 y q2' −50,000 → 250,000 «te queda» (suma > 0)"),
    ('d10_suma_cero',      '2026-10-10', 700000, [(250000, '2026-10-08')], "q1' 50,000 y q2' −50,000 → 0 «te queda»"),
    ('d10_las_dos_cortas', '2026-10-10', 700000, [(400000, '2026-10-08')], "q1' −100,000 y q2' −50,000 → −150,000 «te falta»"),
    ('d10_primera_corta',  '2026-10-10', 500000, [(150000, '2026-10-08')], "q1' −50,000 y q2' 150,000 (q2' ≥ 0) → −50,000: no se suma lo que sobró"),
    ('d10_segunda_sobra',  '2026-10-10', 500000, [],                       "q1' 100,000 y q2' 150,000 → 100,000"),
    ('d10_segunda_cero',   '2026-10-10', 650000, [],                       "q1' 250,000 y q2' 0 → 250,000"),
    ('d15_tarjeta',        '2026-10-15', 950000, [(400000, '2026-10-08')], "el 15 (borde, sigue en la primera): −150,000 «te falta»"),
    ('d15_gasto_del_15',   '2026-10-15', 950000, [(400000, '2026-10-15')], "el 15 con el gasto del 15: −150,000"),
    # del 16 en adelante, spec 6bl.1 (v7.113): «Lo que te queda» = q1' + q2' (con la v7.112, q2' + mín(0, q1'), lo que va entre paréntesis)
    ('d16_tarjeta',        '2026-10-16', 950000, [(400000, '2026-10-08')], "el 16 (borde): q1' 150,000 y q2' −300,000 → −150,000 (v7.112: −300,000)"),
    ('d16_gasto_del_16',   '2026-10-16', 950000, [(400000, '2026-10-16')], "el 16, gasto del 16 en la segunda: q1' 550,000, q2' −700,000 → −150,000 (v7.112: −700,000)"),
    ('d16_arrastra',       '2026-10-16', 500000, [(150000, '2026-10-08')], "el 16: q1' −50,000 y q2' 150,000 → 100,000 «te queda» (igual en la v7.112)"),
    ('d20_segunda_corta',  '2026-10-20', 950000, [],                       "el 20: q1' 550,000 y q2' −300,000 → 250,000 «te queda» (v7.112: −300,000)"),
    ('d20_arrastra_falta', '2026-10-20', 500000, [(400000, '2026-10-08')], "el 20: q1' −300,000 y q2' 150,000 → −150,000 «te falta» (igual en la v7.112)"),
]
# los que cambian con 6an.5: del 1 al 15 con q2' < 0 (la v7.96 daba q1')
CAMBIAN = {n for n, hoy, a, g, _ in ESC if modelo(hoy, a, g)['h'] == 1 and modelo(hoy, a, g)['q2p'] < 0}


def estado(lang, a1, gastos):
    gs = [gasto(i + 1, d, m, 'otros') for i, (m, d) in enumerate(gastos)]
    e = est_base(on=False, gastos=gs, q={'on': True, 'a': a1}); e['payday'] = 30; e['lang'] = lang
    return e


async def abrir(nueva, e, hoy, lang):
    ctx, pg, errs = await nueva(est=e, reloj=hoy + 'T10:00:00-06:00', W=440, H=956, tema='light', lang=lang)
    await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 600)
    return ctx, pg, errs


LEE_JS = r"""(re)=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const v=document.getElementById('view')||document;const R=new RegExp(re);
  const cs=[...v.querySelectorAll('.cajita')].filter(x=>{const e=x.querySelector('.eyebrow');return e&&R.test(N(e.textContent))});
  cs.forEach((x,i)=>x.setAttribute('data-an5',String(i)));
  const c=cs[0]||null;const q=s=>{const e=c&&c.querySelector(s);return e?N(e.textContent):null};
  let quin=null;try{quin=proQuin()!==null}catch(e){}
  return {quin,n:cs.length,eb:q('.eyebrow'),num:q('.num'),sub:q('.sub'),lang:(typeof S!=='undefined'&&S.lang)||null}}"""
HOJA_JS = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const s=document.getElementById('sheet');
  const caja=k=>{const x=document.getElementById('pfQB'+k);if(!x)return null;const f=[...x.querySelectorAll('.runway')].map(r=>({a:N(r.children[0]&&r.children[0].textContent),b:N(r.children[1]&&r.children[1].textContent)}));
    return {queda:f.length?f[f.length-1]:null,primera:f.length?f[0].a:null}};
  return {abierta:!!s&&s.classList.contains('open'),c1:caja(1),c2:caja(2)}}"""


def queda_de(c):
    return cifra(c['queda']['b']) if c and c.get('queda') else None


async def cerrar_hoja(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await esperar(pg, 500)


async def c_numero(b):
    R = {}; nueva = hacer_nueva(b)
    for lang in ('es', 'en'):
        for nombre, hoy, a1, gs, _ in ESC:
            pre = f'{lang}_{nombre}'; M = modelo(hoy, a1, gs)
            ctx, pg, errs = await abrir(nueva, estado(lang, a1, gs), hoy, lang)
            d = await lee_js(pg)
            ok(R, f'control_{pre}_hay_quincena_y_una_cajita', d['quin'] is True and d['n'] == 1, [d['quin'], d['n']])
            ok(R, f'control_{pre}_idioma', d['lang'] == lang, d['lang'])
            await pg.evaluate("()=>shQuin()"); await esperar(pg, 700)
            hj = await pg.evaluate(HOJA_JS); h1, h2 = queda_de(hj['c1']), queda_de(hj['c2'])
            ok(R, f'control_{pre}_hoja_q1p_igual_al_modelo', h1 == M['q1p'], [h1, M['q1p']])
            ok(R, f'control_{pre}_hoja_q2p_igual_al_modelo', h2 == M['q2p'], [h2, M['q2p']])
            if nombre == 'd10_tarjeta':
                ok(R, f'control_{pre}_es_el_ejemplo_de_la_tarjeta', (M['q1p'], M['q2p'], M['caj']) == (150000, -300000, -150000), M)
            await cerrar_hoja(pg)
            n = cifra(d['num']); esp = M['caj']
            desde_hoja = cajita_de(M['h'], h1, h2) if h1 is not None and h2 is not None else None
            ok(R, f'{pre}_rotulo', d['eb'] == QN[lang][M['h']], [d['eb'], QN[lang][M['h']]])
            ok(R, f'{pre}_numero_igual_al_modelo', n == esp, [d['num'], esp, M])
            ok(R, f'{pre}_numero_igual_a_la_regla_con_la_hoja', n is not None and n == desde_hoja, [d['num'], desde_hoja, h1, h2])
            ok(R, f'{pre}_numero_escrito', d['num'] == plata(esp), [d['num'], plata(esp)])
            ok(R, f'{pre}_te_falta_o_te_queda', d['sub'] == (FALTA if esp < 0 else QUEDA)[lang], [d['sub'], esp])
            if M['h'] == 1 and M['q2p'] >= 0:
                ok(R, f'{pre}_con_q2_sin_faltar_da_q1', n == M['q1p'], [n, M['q1p']])
            # (Quitada: «{pre}_desde_el_16_lo_que_sobro_no_se_suma», del 16 con q1' ≥ 0 la cajita era q2'. Spec 6bl.1, v7.113: del 16 al fin de mes
            #  la cajita es «Lo que te queda» y lo que sobró en la primera sí cuenta.)
            if M['h'] == 2:
                # spec 6bl.1, v7.113: del 16 al fin de mes, «Lo que te queda» del modelo = q1' + q2'
                ok(R, f'{pre}_desde_el_16_es_lo_que_te_queda', n == M['queda'] and n == M['q1p'] + M['q2p'], [n, M['queda'], M['q1p'], M['q2p']])
            if errs:
                R.setdefault('errores_' + pre, []).extend(errs[:3])
            await ctx.close()
    ok(R, 'control_hay_casos_que_cambian_y_que_no', len(CAMBIAN) >= 4 and len(CAMBIAN) < len(ESC), sorted(CAMBIAN))
    return R


async def lee_js(pg):
    return await pg.evaluate(LEE_JS, RE_ROTULO)


async def c_hoja(b):
    R = {}; nueva = hacer_nueva(b)
    for lang in ('es', 'en'):
        for nombre, hoy, a1, gs, _ in [e for e in ESC if e[0] in ('d10_tarjeta', 'd10_primera_corta', 'd16_tarjeta', 'd20_arrastra_falta')]:
            pre = f'hoja_{lang}_{nombre}'; M = modelo(hoy, a1, gs)
            ctx, pg, errs = await abrir(nueva, estado(lang, a1, gs), hoy, lang)
            d = await lee_js(pg)
            ok(R, f'control_{pre}_hay_una_cajita', d['n'] == 1, d['n'])
            await pg.locator('[data-an5="0"]').scroll_into_view_if_needed()
            await pg.click('[data-an5="0"]'); await esperar(pg, 800)
            hj = await pg.evaluate(HOJA_JS); h1, h2 = queda_de(hj['c1']), queda_de(hj['c2'])
            ok(R, f'{pre}_tocarla_abre_la_hoja_con_las_dos_cajas', hj['abierta'] and bool(hj['c1']) and bool(hj['c2']), hj['abierta'])
            ok(R, f'{pre}_caja1_su_propio_Te_queda', h1 == M['q1p'], [h1, M['q1p']])
            ok(R, f'{pre}_caja2_su_propio_Te_queda', h2 == M['q2p'], [h2, M['q2p']])
            n = cifra(d['num'])
            if M['h'] == 1 and M['q2p'] < 0:
                ok(R, f'{pre}_cajita_distinta_de_la_caja1_y_la_diferencia_es_la_caja2', n is not None and n != h1 and n - h1 == h2, [n, h1, h2])
            ok(R, f'{pre}_cajita_igual_a_la_regla', n == M['caj'], [n, M['caj']])
            if errs:
                R.setdefault('errores_' + pre, []).extend(errs[:3])
            await ctx.close()
    return R


CASOS = [('numero', c_numero), ('hoja', c_hoja)]


async def correr():
    fallan, resumen = [], {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            try:
                R = await fn(b)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v797' in l][-4:]}
            malos = resultado(R)
            ctl = [k for k in malos if es_control(k)]; arr = [k for k in malos if not es_control(k)]
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:60]) + (f' (y {len(malos) - 60} más)' if len(malos) > 60 else '')
            R['_controles'] = 'pasan' if not ctl else 'FALLAN: ' + ', '.join(ctl[:20])
            R['_comprobaciones'] = sum(1 for k in R if k.startswith('ok_'))
            R['_nuevas_que_fallan'] = len(arr)
            salida = {k: v for k, v in R.items() if not (k.startswith('ok_') and v is True) and not (k.startswith('errores') and not v)}
            for k in [k for k in salida if k.startswith('ok_') and not salida[k]][60:]:
                del salida[k]
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': LETRA, **salida}, ensure_ascii=False, default=str)); sys.stdout.flush()
            resumen[nombre] = {'nuevo': 'pasa' if not arr else 'falla', 'controles': 'pasan' if not ctl else 'fallan',
                               'errores_consola': 'errores de consola' in malos, 'excepcion': 'excepcion' in R}
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'v797/an5.py (spec 6an.5)', 'casos': resumen, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v797/an5.py falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(correr())
