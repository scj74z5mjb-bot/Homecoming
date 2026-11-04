"""v797/an6.py · prueba independiente de la v7.97, spec 6an.6 (del 1 al 15, con q2' < 0, la hoja de la quincena no dice la frase N10 pf_q_short).

Regla 12: escrita desde el texto de 6an.6 (y 6an.5, 6ad.2, 6q.3 N9/N10), sin mirar el cambio. Modelo propio como an5.py (inc 1,150,000; lo básico 800,000;
ahorro 100,000 en la segunda): q1 = a1 - 400,000; q2 = 650,000 - a1; «Otros» desde el día de pago (30) resta a la primera si es antes del 16.
La frase se toma del diccionario I18N (S.lang, t('pf_q_short')) y no de un texto copiado aquí; se comprueba además que no esté vacía y que sea distinta en ES y EN.
Casos: 1 (q1'<0 y q2'<0: sin frase), 2 (q1'<0, q2'>=0, sin Pasá: frase con -q1'), 3 (con Pasá: sale Pasá, sin pf_q_short; y q1'>=0 con q2'<0 sin Pasá: nada),
4 (del 16 en adelante: nunca). Cero errores de consola.
Uso: cd pruebas && CHROME=... python v797/an6.py [carpeta de la app]

"""
import asyncio, json, os, re, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
sys.path.insert(0, os.path.join(AQUI, '..', 'v780'))
from _v790 import (esperar, ok, resultado, es_control, async_playwright, CHROME, SOLO, FUENTE, LETRA)  # noqa: E402
from _v780 import hacer_nueva, est_base, gasto  # noqa: E402


INC, E1 = 1150000, 400000


def modelo(hoy, a1, gastos):
    dia = int(hoy[8:10]); h = 1 if dia <= 15 else 2
    q1 = a1 - E1; q2 = 650000 - a1
    if h == 1:
        g1, g2 = sum(m for m, d in gastos if d <= hoy), 0
    else:
        g1 = sum(m for m, d in gastos if d <= hoy and int(d[8:10]) < 16); g2 = sum(m for m, d in gastos if d <= hoy and int(d[8:10]) >= 16)
    return {'h': h, 'q1p': q1 - g1, 'q2p': q2 - g2}


def plata(n):
    return ('-' if n < 0 else '') + '\u20a1' + f'{abs(n):,}'


# (nombre, hoy, a1, [(monto «Otros», fecha)], frase esperada: 'corta' | 'pasa' | 'nada', qué prueba)
ESC = [
    ('c1_las_dos_cortas',  '2026-10-10', 700000, [(400000, '2026-10-08')], 'nada',  "q1' -100,000 y q2' -50,000: sin frase (el caso de la revisión)"),
    ('c1_las_dos_cortas_b', '2026-10-15', 700000, [(400000, '2026-10-15')], 'nada',  "el 15 (borde): q1' -100,000 y q2' -50,000: sin frase"),
    ('c2_primera_corta',   '2026-10-10', 640000, [(300000, '2026-10-08')], 'corta', "q1' -60,000 y q2' 10,000 (q2' >= 0, sin Pasá): frase con 60,000"),
    ('c2_borde_q2_cero',   '2026-10-10', 650000, [(300000, '2026-10-08')], 'corta', "q1' -50,000 y q2' 0 (borde q2' = 0): la frase sigue"),
    ('c2_el_15',           '2026-10-15', 640000, [(300000, '2026-10-15')], 'corta', "el 15, mismo caso: la frase sigue"),
    ('c3_pasa_q1_corta',   '2026-10-10', 500000, [(150000, '2026-10-08')], 'pasa',  "q1' -50,000 y q2' 150,000: Pasá 50,000, sin la otra frase"),
    ('c3_pasa_q2_corta',   '2026-10-10', 900000, [(100000, '2026-10-08')], 'pasa',  "q1' 400,000 y q2' -250,000: Pasá 250,000"),
    ('c3_q2_corta_sin_pasa', '2026-10-10', 950000, [(400000, '2026-10-08')], 'nada', "q1' 150,000 y q2' -300,000: sin Pasá y sin frase (como antes)"),
    ('c4_d16_corta',       '2026-10-16', 640000, [(300000, '2026-10-08')], 'nada',  "el 16: q2' + q1' sin frase corta"),
    ('c4_d20_corta',       '2026-10-20', 640000, [(300000, '2026-10-20')], 'nada',  "el 20: q2' -290,000, nunca la frase"),
    ('c4_d20_q1_corta',    '2026-10-20', 700000, [(400000, '2026-10-08')], 'nada',  "el 20: las dos cortas, sin frase"),
    ('c4_d28_sin_gastos',  '2026-10-28', 950000, [],                       'nada',  "el 28 con q2 negativo: sin la frase de la quincena"),
]


def esperado(M, hoy):
    """Regla de 6an.6 + N9: del 1 al 15 'pasa' si hay Pasá; 'corta' si q1'<0 y q2'>=0 sin Pasá; si no nada. Del 16 nada."""
    if M['h'] == 2:
        return 'nada'
    q1p, q2p = M['q1p'], M['q2p']
    if (q2p < 0 and q1p >= -q2p) or (q1p < 0 and q2p >= -q1p):
        return 'pasa'
    if q1p < 0 and q2p >= 0:
        return 'corta'
    return 'nada'


def estado(lang, a1, gastos):
    gs = [gasto(i + 1, d, m, 'otros') for i, (m, d) in enumerate(gastos)]
    e = est_base(on=False, gastos=gs, q={'on': True, 'a': a1}); e['payday'] = 30; e['lang'] = lang
    return e


HOJA_JS = r"""()=>{const N=s=>(s||'').replace(/[\u00a0\u202f]/g,' ').replace(/\s+/g,' ').trim();
  const s=document.getElementById('sheet');
  const T=N(s&&s.textContent);
  const caja=k=>{const x=document.getElementById('pfQB'+k);if(!x)return null;const f=[...x.querySelectorAll('.runway')].map(r=>N(r.children[1]&&r.children[1].textContent));return f.length?f[f.length-1]:null};
  let d={};try{d={short:t('pf_q_short',{amount:'@@'}),move:t('pp_move',{amount:'@@'}),shortEn:I18N.en.pf_q_short,shortEs:I18N.es.pf_q_short}}catch(e){d={err:String(e)}}
  return {abierta:!!s&&s.classList.contains('open'),texto:T,c1:caja(1),c2:caja(2),lang:S.lang,d}}"""


def parte(plantilla, monto):
    pre, post = plantilla.split('@@')
    return pre, post


async def c_frase(b):
    R = {}; nueva = hacer_nueva(b)
    vistos = {'corta': 0, 'pasa': 0, 'nada': 0}
    for lang in ('es', 'en'):
        for nombre, hoy, a1, gs, _etiq, _q in ESC:
            pre_n = f'{lang}_{nombre}'; M = modelo(hoy, a1, gs); esp = esperado(M, hoy)
            ctx, pg, errs = await nueva(est=estado(lang, a1, gs), reloj=hoy + 'T10:00:00-06:00', W=440, H=956, tema='light', lang=lang)
            await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 600)
            await pg.evaluate("()=>shQuin()"); await esperar(pg, 800)
            hj = await pg.evaluate(HOJA_JS); d = hj['d']
            ok(R, f'control_{pre_n}_hoja_abierta_e_idioma', hj['abierta'] and hj['lang'] == lang, [hj['abierta'], hj['lang']])
            ok(R, f'control_{pre_n}_etiqueta_igual_a_la_regla', esp == _etiq, [esp, _etiq])
            ok(R, f'control_{pre_n}_diccionario_leido', 'err' not in d, d)
            pre, post = d['short'].split('@@'); mpre, mpost = d['move'].split('@@')
            ok(R, f'control_{pre_n}_frase_del_diccionario_no_vacia_y_por_idioma', len(pre.strip()) > 5 and d['short'] == (d['shortEs'] if lang == 'es' else d['shortEn']).replace('{amount}', '@@'), d['short'])
            ok(R, f'control_{pre_n}_es_y_en_distintas', d['shortEs'] != d['shortEn'], [d['shortEs'], d['shortEn']])
            # controles del modelo contra la hoja (Te queda de cada caja)
            def num(s):
                if not s: return None
                m = re.search(r'(\d[\d,]*)', s)
                if not m: return None
                v = int(m.group(1).replace(',', ''))
                return -v if s.strip().startswith(('-', '\u2212')) else v
            ok(R, f'control_{pre_n}_hoja_q1p', num(hj['c1']) == M['q1p'], [hj['c1'], M['q1p']])
            ok(R, f'control_{pre_n}_hoja_q2p', num(hj['c2']) == M['q2p'], [hj['c2'], M['q2p']])
            T = hj['texto']
            tiene_corta = (pre in T) and (post in T if post else True)
            if esp == 'corta':
                monto = plata(-M['q1p']).replace('-', '')
                ok(R, f'{pre_n}_sale_la_frase', (pre + monto + post) in T, [esp, M, T[-200:]])
                ok(R, f'{pre_n}_sin_Pasa', mpre not in T, T[-200:])
            elif esp == 'pasa':
                ok(R, f'{pre_n}_sale_Pasa', mpre in T, T[-200:])
                ok(R, f'{pre_n}_no_sale_la_frase_corta', pre not in T, T[-200:])
            else:
                ok(R, f'{pre_n}_no_sale_la_frase_corta', pre not in T, [M, T[-200:]])
                if nombre.startswith('c1'):
                    ok(R, f'{pre_n}_tampoco_Pasa', mpre not in T, T[-200:])
            vistos[esp] += 1
            if errs:
                R.setdefault('errores_' + pre_n, []).extend(errs[:3])
            await ctx.close()
    ok(R, 'control_hay_de_los_tres_tipos', min(vistos.values()) > 0, vistos)
    return R


CASOS = [('frase', c_frase)]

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
    print(json.dumps({'resumen': 'v797/an6.py (spec 6an.6)', 'casos': resumen, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v797/an6.py falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(correr())
