"""v7108test.py · prueba de aceptación de la v7.108 (spec 6bf.5: notas C3, C5 y C8 de la Revisión).

Regla 12: la escribe otro agente, desde el texto de 6bf.5. Las frases nuevas o cambiadas (int_never, int_never_n, int_guess, int_guess_n, int_note) se
comparan, letra por letra (comillas tipográficas incluidas), con el texto del spec copiado aquí, nunca con el diccionario de la app. Del armazón se
reutiliza lo de v7106test (estados, cargar, leer la hoja, desborde); la fila de Progreso sale solo con window.HC_INTERESES=true y el armazón la prende.

Casos (SOLO=id,id corre esos):
  idioma     las cinco frases, letra por letra, en ES y EN (en I18N y en la hoja ya dibujada)
  supuesta   int_guess con una deuda «No la sé» (aprUnknown), con la de la bienvenida (onb, apr 20, sin aprAssumed), con las dos (int_guess_n);
             la línea va justo antes de la nota gris int_note; con aprAssumed:false, con saldo 0 o con tasa común no sale
  sin        sin tasas supuestas no sale (ni en el caso del ahorro ₡0); sin sección del ahorro (el plan no cubre los mínimos) tampoco, aunque haya supuesta
  notermina  en el caso «no termina» (int_never con una, int_never_n con dos) sale también, con su tasa o su lista de nombres
  desborde   la hoja a 320 y 440, día y noche, ES y EN, con la línea de una y de varias deudas (nombres largos): nada se sale de la hoja ni de la pantalla
  consola    sin errores de consola ni de página

Desde la v7.111 (spec 6bf.6, que reemplaza los textos de 6bf.5): int_never, int_never_n, int_guess e int_guess_n con el texto de la tabla de
6bf.6; la nota int_note se va y es int_from + espacio + int_def ({month} = «noviembre» / «November», el mes de hoy con el reloj fijo); la línea
de la tasa supuesta va en su propia línea DESPUÉS de la nota (6bf.6, 5 y 6; antes, 6bf.5: «justo antes de la nota gris»); en «no termina» no
sale ninguna nota (6bf.6, 5) y la línea sí. La sección del ahorro ya no tiene título (int_sec se va): se reconoce por int_save, int_same o
int_never(_n). La hoja se abre desde la tarjeta #intCard, «Ver tus intereses ›» (6cb, 3), y sin window.HC_INTERESES (6bj).

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7108test.py                               (la app de ../app)
  V7108_HTML=/ruta/index.html python v7108test.py   (otra versión, por ejemplo la v7.107)
  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7108test.py
Imprime un JSON por caso y un resumen; termina con assert. Reloj fijo: 6 nov 2026, 12:00 en Costa Rica. Solo Chromium; no comprobado en iPhone.
"""
import asyncio, copy, json, os, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import v7106test as V  # noqa: E402  (la armazón: estados, cargar, leer la hoja; fija el reloj; desde 6bj ya no prende window.HC_INTERESES)
import v7101test as T  # noqa: E402
from v7101test import ok, norm, async_playwright  # noqa: E402

_h = os.environ.get('V7108_HTML') or os.path.join(T.REPO, 'app', 'index.html')
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
D, P = V.D, V.P

# ---------------------------------------------------------------- textos del spec, copiados del spec, no de la app
# v7.111 · spec 6bf.6 (la tabla, «reemplaza 6bf.3 y los textos de 6bf.5»): int_never, int_never_n, int_guess e int_guess_n cambian; int_note
# se va y la nota es int_from + espacio + int_def (6bf.6, 5)
SPEC = {
    'es': {'int_never': 'Con solo el mínimo, {name} no termina. Tu plan sí.',
           'int_never_n': 'Con solo el mínimo, {names} no terminan. Tu plan sí.',
           'int_guess': 'La tasa de {name} la supusimos ({rate}% al año). Con la real, los números cambian.',
           'int_guess_n': 'Las tasas de {names} las supusimos. Con las reales, los números cambian.',
           'int_from': 'Desde el 1 de {month} hasta terminar.',
           'int_def': 'Solo el mínimo: cada deuda paga su mínimo de hoy, nada más.'},
    'en': {'int_never': 'With only the minimum, {name} never gets paid off. With your plan, it does.',
           'int_never_n': 'With only the minimum, {names} never get paid off. With your plan, they do.',
           'int_guess': 'We assumed the rate for {name} ({rate}% a year). With the real one, the numbers change.',
           'int_guess_n': 'We assumed the rates of {names}. With the real ones, the numbers change.',
           'int_from': 'From {month} 1 until you finish.',
           'int_def': "Only the minimum: each debt pays today's minimum, nothing more."},
}
CLAVES = ['int_never', 'int_never_n', 'int_guess', 'int_guess_n', 'int_from', 'int_def']
# las de 6bf.3 y, desde la v7.111, también las de 6bf.5 (6bf.6 las reemplaza)
VIEJAS = ['los intereses le ganan', 'the interest beats', 'Desde hoy hasta terminar', 'From today until you finish',
          'no alcanza para que baje', 'no alcanzan para que bajen', "isn't enough to bring", "aren't enough to bring",
          'Desde el inicio de este mes', 'From the start of this month', 'salen de una tasa que supusimos', 'come from a rate we assumed']
MES_HOY = {'es': 'noviembre', 'en': 'November'}     # 6bf.6: {month} = el mes de hoy (reloj fijo 6 nov 2026)


def sx(lang, k, **v):
    s = SPEC[lang][k]
    for a, b in v.items():
        s = s.replace('{' + a + '}', str(b))
    return norm(s)


def nota(lang):
    """6bf.6, 5: la nota gris es int_from + espacio + int_def."""
    return sx(lang, 'int_from', month=MES_HOY[lang]) + ' ' + sx(lang, 'int_def')


def hay_seccion(v, lang):
    """6bf.6, 3: sin título (int_sec se va); la sección del ahorro tiene int_save, int_same o int_never(_n)."""
    if v is None:
        return False
    t = norm(v['text'])
    return (V.sx(lang, 'int_save') in t or V.sx(lang, 'int_same') in t
            or sx(lang, 'int_never', name='\x00').split('\x00')[0] in t or sx(lang, 'int_never_n', names='\x00').split('\x00')[0] in t)


# ---------------------------------------------------------------- estados (todos con pagos de 2025 para que la hoja tenga algo; reloj 6 nov 2026)
def U(id, name, bal, mn, apr=36.48, **k):      # «No la sé»: el máximo legal en colones
    return D(id, name, 'card', bal, mn, apr, aprUnknown=True, **k)


OB = {'es': 'Faltan de anotar', 'en': 'Still to write down'}   # se comprueba contra I18N.ob_rest_name en el caso «idioma»


def estado(debts, budget=80000, method='snowball', lang='es', tema='light', pagos=None):
    e = V.base(lang)
    e['debts'] = copy.deepcopy(debts)
    for d in e['debts']:
        if d['name'] == 'OB':
            d['name'] = OB[lang]
    for d in e['debts']:
        d.setdefault('onb', False)
    e['budget'] = budget; e['method'] = method; e['theme'] = tema
    e['payments'] = pagos if pagos is not None else [P('o1', debts[0]['id'], '2026-10-08', debts[0]['min'], 1500)]
    return e


NORMAL = D('n1', 'Préstamo Coopeande', 'loan', 400000, 20000, 12)
UNA = [U('u1', 'Tarjeta Mía', 500000, 25000), NORMAL]
# la deuda de la bienvenida lleva el nombre que la app le da («Faltan de anotar»; si no, la app le quita la marca onb al cargar): 'OB' se cambia por él en cada idioma
BIENV = [D('b1', 'OB', 'card', 500000, 25000, 20, onb=True), NORMAL]
DOS_MIX = [U('u1', 'Tarjeta Mía', 100000, 10000), D('b1', 'OB', 'card', 500000, 25000, 20, onb=True)]
DOS_U = [U('u1', 'Tarjeta Mía', 500000, 25000), U('u2', 'Tienda Pura Vida', 300000, 15000), NORMAL]
CASOS = {
    'una': (UNA, 80000, ['Tarjeta Mía'], ['36.48']),
    'bienvenida': (BIENV, 80000, ['OB'], ['20']),
    'dos_mixtas': (DOS_MIX, 100000, ['Tarjeta Mía', 'OB'], None),
    'dos_no_la_se': (DOS_U, 100000, ['Tarjeta Mía', 'Tienda Pura Vida'], None),
}
SIN = {
    'tasas_comunes': ([D('c1', 'Tarjeta Mía', 'card', 500000, 25000, 30), NORMAL], 80000),
    'bienvenida_cambiada': ([D('b1', 'OB', 'card', 500000, 25000, 20, onb=True, aprAssumed=False), NORMAL], 80000),
    'supuesta_sin_saldo': ([U('u1', 'Tarjeta Mía', 0, 25000), NORMAL], 80000),
}
# el plan no cubre los mínimos (45,000 de mínimos con 30,000 de pago): no hay sección del ahorro, aunque haya tasa supuesta
CORTO = ([U('u1', 'Tarjeta Mía', 500000, 25000), NORMAL], 30000)
# no termina con solo el mínimo: 1,000,000 al 36.48 % da ₡30,400 al mes de intereses, más que el mínimo de ₡25,000
NT1 = [U('u1', 'Tarjeta Davivienda', 1000000, 25000), NORMAL]
NT2 = [U('u1', 'Tarjeta Davivienda', 1000000, 25000), U('u2', 'Tienda El Gallo', 500000, 15000, 40), NORMAL]
LARGOS = [U('u1', 'Tarjeta Platino Internacional Davivienda', 500000, 25000), U('u2', 'Tienda de electrodomésticos del barrio', 300000, 15000),
          D('n1', 'Préstamo de la Cooperativa de Ahorro y Crédito', 'loan', 400000, 20000, 12)]
UNA_LARGA = [U('u1', 'Tarjeta Platino Internacional Davivienda', 500000, 25000), D('n1', 'Préstamo de la Cooperativa', 'loan', 400000, 20000, 12)]

LEER_P = r"""()=>{const N=__V.N,B=document.getElementById('sheetBody');if(!B)return null;
 const vis=e=>{const r=e.getBoundingClientRect();return r.width>0.5&&r.height>0.5&&getComputedStyle(e).visibility!=='hidden';};
 const ps=[...B.querySelectorAll('p')].filter(vis).map(p=>N(p.innerText));
 const g=document.getElementById('intGuess');
 const sw=document.querySelector('.sheet')||B;
 return {ps,text:N(B.innerText),guessId:!!g,
   guessRect:g?(r=>({l:r.left,r:r.right,w:r.width}))(g.getBoundingClientRect()):null,sheetR:(r=>({l:r.left,r:r.right}))(sw.getBoundingClientRect()),W:innerWidth};}"""


async def ver(pg, e, lang):
    """Carga el estado, abre la hoja de intereses y lee sus párrafos."""
    await V.cargar(pg, e)
    await V.ir(pg, 'progress')
    if not await pg.evaluate(V.ABRIR, V.q(V.CARD[lang]['see'])):     # 6cb, 3: «Ver tus intereses ›» de #intCard
        return None
    await pg.wait_for_timeout(450)
    if not await pg.evaluate("()=>__V.abierta()"):
        return None
    return await pg.evaluate(LEER_P)


def lista(Dc, names):
    return V.y_lista(Dc, names)


def tiene(v, frase):
    return v is not None and frase in norm(v['text'])


async def c_idioma(S, R):
    pg = await S.pagina('vacio', caso='idioma')
    a = await pg.evaluate("()=>JSON.parse(JSON.stringify({es:I18N.es,en:I18N.en}))")
    for l in ('es', 'en'):
        dif = [(k, a[l].get(k), SPEC[l][k]) for k in CLAVES if a[l].get(k) != SPEC[l][k]]
        ok(R, f'diccionario_letra_por_letra_{l}', not dif, dif)
        viejas = [k for k, v in a[l].items() if k.startswith('int_') and any(x in v for x in VIEJAS)]
        ok(R, f'frases_viejas_fuera_{l}', not viejas, viejas)
    ok(R, 'int_guess_con_rate_y_name', all('{rate}' in a[l].get('int_guess', '') and '{name}' in a[l].get('int_guess', '') and '{names}' in a[l].get('int_guess_n', '')
                                          for l in ('es', 'en')), [a['es'].get('int_guess'), a['en'].get('int_guess_n')])
    ok(R, 'nombre_de_la_bienvenida', all(a[l].get('ob_rest_name') == OB[l] for l in ('es', 'en')), [a['es'].get('ob_rest_name'), a['en'].get('ob_rest_name')])
    # en la hoja ya dibujada: la nota y la de «una»
    for l in ('es', 'en'):
        pg2 = await S.pagina('vacio', lang=l, caso='idioma-hoja')
        v = await ver(pg2, estado(UNA, lang=l), l)
        ok(R, f'hoja_nota_{l}', v is not None and nota(l) in [norm(p) for p in v['ps']], v and v['ps'])       # 6bf.6, 5
        ok(R, f'hoja_guess_una_{l}', v is not None and sx(l, 'int_guess', name='Tarjeta Mía', rate='36.48') in [norm(p) for p in v['ps']], v and v['ps'])
        await S.cerrar()


async def c_supuesta(S, R):
    for lang in ('es', 'en'):
        pg = await S.pagina('vacio', lang=lang, caso='supuesta')
        Dc = await V.dic(pg, lang)
        for cid, (ds, bud, names, rates) in CASOS.items():
            v = await ver(pg, estado(ds, bud, lang=lang), lang)
            hay_sec = hay_seccion(v, lang)
            ps = [norm(p) for p in (v or {'ps': []})['ps']]
            names = [OB[lang] if n == 'OB' else n for n in names]
            esperada = (sx(lang, 'int_guess', name=names[0], rate=rates[0]) if len(names) == 1 else sx(lang, 'int_guess_n', names=lista(Dc, names)))
            # 6bf.6, 5 y 6: la nota y después, en su propia línea, la tasa supuesta (6bf.5 la ponía justo antes)
            despues = False
            if v and nota(lang) in ps:
                i = ps.index(nota(lang))
                despues = i + 1 < len(ps) and ps[i + 1] == esperada
            ok(R, f'{cid}_{lang}', hay_sec and esperada in ps and despues, {'esperada': esperada, 'ps': ps})
            if len(names) > 1:
                ok(R, f'{cid}_sin_int_guess_de_una_{lang}', not any(p.startswith(sx(lang, 'int_guess', name='', rate='')[:12]) and '(' in p for p in ps), ps)
        for cid, (ds, bud) in SIN.items():
            v = await ver(pg, estado(ds, bud, lang=lang), lang)
            ps = [norm(p) for p in (v or {'ps': []})['ps']]
            ok(R, f'sin_{cid}_{lang}', hay_seccion(v, lang) and not v['guessId'] and not any('supus' in p or 'assumed' in p for p in ps), ps)


async def c_sin(S, R):
    for lang in ('es', 'en'):
        pg = await S.pagina('vacio', lang=lang, caso='sin')
        # el ahorro ₡0 con la frase int_same y sin tasas supuestas
        v = await ver(pg, estado([D('t1', 'Tarjeta', 'card', 500000, 25000, 30)], 25000, lang=lang), lang)
        ok(R, f'ahorro_0_sin_supuesta_{lang}', v is not None and not v['guessId'], v and v['ps'])
        # sin sección del ahorro: no sale aunque haya tasa supuesta
        v = await ver(pg, estado(CORTO[0], CORTO[1], lang=lang), lang)
        ok(R, f'sin_seccion_no_sale_{lang}', v is not None and not hay_seccion(v, lang) and not v['guessId']
           and not any('supus' in p or 'assumed' in p for p in v['ps']), v and v['ps'])
        # sin deudas, solo pagos quitados: tampoco
        v = await ver(pg, estado([], 0, lang=lang, pagos=[P('q1', 'dx', '2026-03-02', 15000, 2500, name='Tarjeta vieja')]), lang)
        ok(R, f'sin_deudas_{lang}', v is not None and not v['guessId'], v and v['ps'])


async def c_notermina(S, R):
    for lang in ('es', 'en'):
        pg = await S.pagina('vacio', lang=lang, caso='notermina')
        Dc = await V.dic(pg, lang)
        v = await ver(pg, estado(NT1, 120000, 'avalanche', lang=lang), lang)
        ps = [norm(p) for p in (v or {'ps': []})['ps']]
        g1 = sx(lang, 'int_guess', name='Tarjeta Davivienda', rate='36.48')
        ok(R, f'una_{lang}', v is not None and sx(lang, 'int_never', name='Tarjeta Davivienda') in ps and g1 in ps, ps)
        # 6bf.6, 5: «En el caso "no termina" no sale ninguna nota» (6bf.5 ponía la línea justo antes de la nota)
        ok(R, f'una_sin_nota_{lang}', v is not None and not any(sx(lang, 'int_def') in p or p.startswith(sx(lang, 'int_from', month=MES_HOY[lang])) for p in ps), ps)
        v = await ver(pg, estado(NT2, 150000, 'avalanche', lang=lang), lang)
        ps = [norm(p) for p in (v or {'ps': []})['ps']]
        nombres = ['Tarjeta Davivienda', 'Tienda El Gallo']
        gn = sx(lang, 'int_guess_n', names=lista(Dc, nombres))
        ok(R, f'dos_{lang}', v is not None and sx(lang, 'int_never_n', names=lista(Dc, nombres)) in ps and gn in ps and nota(lang) not in ps, ps)


async def c_desborde(S, R):
    for W, H in ((320, 568), (440, 956)):
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                tg = f'{W}_{tema}_{lang}'
                pg = await S.pagina('vacio', W=W, H=H, tema=tema, lang=lang, caso='desborde')
                malos = []
                for sid, ds, bud, met in (('una_larga', UNA_LARGA, 80000, 'snowball'), ('varias_largas', LARGOS, 100000, 'snowball'),
                                          ('bienvenida', BIENV, 80000, 'snowball'), ('no_termina', NT2, 150000, 'avalanche')):
                    v = await ver(pg, estado(ds, bud, met, lang=lang, tema=tema), lang)
                    if v is None or not v['guessId']:
                        malos.append({'estado': sid, 'sin_linea': True}); continue
                    d = await pg.evaluate("()=>__V.desborde()")
                    gr = v['guessRect']
                    if d['sw'] > d['cw'] + .5 or d['bsw'] > d['bcw'] + .5 or d['out']:
                        malos.append({'estado': sid, 'hoja': d})
                    if gr['l'] < v['sheetR']['l'] - .5 or gr['r'] > v['sheetR']['r'] + .5 or gr['r'] > v['W'] + .5 or gr['l'] < -.5:
                        malos.append({'estado': sid, 'linea_fuera': gr, 'hoja_rect': v['sheetR']})
                    dd = await pg.evaluate("()=>[document.documentElement.scrollWidth,document.documentElement.clientWidth]")
                    if dd[0] > dd[1] + .5:
                        malos.append({'estado': sid, 'doc': dd})
                ok(R, tg, not malos, malos[:5])
                await S.cerrar()


CASOS_RUN = [('idioma', c_idioma), ('supuesta', c_supuesta), ('sin', c_sin), ('notermina', c_notermina), ('desborde', c_desborde), ('consola', None)]


async def main():
    assert os.path.isfile(HTML), HTML
    base_url = T.servir_html(HTML)
    resumen, fallan = {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=T.CHROME) if T.CHROME else await p.chromium.launch()
        S = T.Sesion(b, base_url, base_url)
        try:
            for nom, fn in CASOS_RUN:
                if SOLO and nom not in SOLO:
                    continue
                R = {'caso': nom}
                if fn is None:
                    ok(R, 'sin_errores', not T.ERRS, T.ERRS[:8])
                else:
                    n0 = len(T.ERRS)
                    try:
                        await fn(S, R)
                    except Exception as ex:
                        R['ok_sin_excepcion'] = False; R['excepcion'] = (type(ex).__name__ + ': ' + str(ex))[:400]; R['traza'] = traceback.format_exc()[-800:]
                    await S.cerrar()
                    if len(T.ERRS) > n0:
                        R['errores_consola'] = [e[1:] for e in T.ERRS[n0:n0 + 5]]
                pasa = all(v for k, v in R.items() if k.startswith('ok_')) and any(k.startswith('ok_') for k in R)
                R['pasa'] = pasa
                print(json.dumps(R, ensure_ascii=False, default=str)); sys.stdout.flush()
                resumen[nom] = 'pasa' if pasa else 'falla'
                if not pasa:
                    fallan.append(nom)
        finally:
            await S.cerrar(); await b.close()
    print(json.dumps({'resumen': 'v7108test', 'html': HTML, 'letra': T.LETRA, 'reloj': T.RELOJ, 'casos': resumen, 'fallan': fallan}, ensure_ascii=False))
    assert resumen and not fallan, f'fallan: {fallan}'


if __name__ == '__main__':
    asyncio.run(main())
