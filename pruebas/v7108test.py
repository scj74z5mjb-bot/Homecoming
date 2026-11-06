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

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7108test.py                               (la app de ../app)
  V7108_HTML=/ruta/index.html python v7108test.py   (otra versión, por ejemplo la v7.107)
  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7108test.py
Imprime un JSON por caso y un resumen; termina con assert. Reloj fijo: 6 nov 2026, 12:00 en Costa Rica. Solo Chromium; no comprobado en iPhone.
"""
import asyncio, copy, json, os, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import v7106test as V  # noqa: E402  (la armazón: estados, cargar, leer la hoja; prende window.HC_INTERESES y fija el reloj)
import v7101test as T  # noqa: E402
from v7101test import ok, norm, async_playwright  # noqa: E402

_h = os.environ.get('V7108_HTML') or os.path.join(T.REPO, 'app', 'index.html')
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
D, P = V.D, V.P

# ---------------------------------------------------------------- textos del spec 6bf.5, copiados del spec, no de la app
SPEC = {
    'es': {'int_never': 'Con solo el mínimo, {name} no termina: el pago no alcanza para que baje.',
           'int_never_n': 'Con solo el mínimo, {names} no terminan: los pagos no alcanzan para que bajen.',
           'int_guess': 'Los números de {name} salen de una tasa que supusimos ({rate}% al año). Con tu tasa real pueden cambiar.',
           'int_guess_n': 'Los números de {names} salen de tasas que supusimos. Con tus tasas reales pueden cambiar.',
           'int_note': 'Desde el inicio de este mes hasta terminar. «Solo el mínimo» es pagar cada mes los mínimos de hoy, sin pasar a otra deuda lo que queda libre.'},
    'en': {'int_never': "With only the minimum, {name} never ends: the payment isn't enough to bring it down.",
           'int_never_n': "With only the minimum, {names} never end: the payments aren't enough to bring them down.",
           'int_guess': 'The numbers for {name} come from a rate we assumed ({rate}% a year). With your real rate they may change.',
           'int_guess_n': 'The numbers for {names} come from rates we assumed. With your real rates they may change.',
           'int_note': 'From the start of this month until you finish. “Only the minimum” means paying today’s minimums every month, without moving what frees up to another debt.'},
}
CLAVES = ['int_never', 'int_never_n', 'int_guess', 'int_guess_n', 'int_note']
VIEJAS = ['los intereses le ganan', 'the interest beats', 'Desde hoy hasta terminar', 'From today until you finish']


def sx(lang, k, **v):
    s = SPEC[lang][k]
    for a, b in v.items():
        s = s.replace('{' + a + '}', str(b))
    return norm(s)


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
    lab = V.sx(lang, 'int_row', year=V.HOY[:4])
    if not await pg.evaluate(V.ABRIR, lab):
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
        ok(R, f'hoja_nota_{l}', v is not None and sx(l, 'int_note') in [norm(p) for p in v['ps']], v and v['ps'])
        ok(R, f'hoja_guess_una_{l}', v is not None and sx(l, 'int_guess', name='Tarjeta Mía', rate='36.48') in [norm(p) for p in v['ps']], v and v['ps'])
        await S.cerrar()


async def c_supuesta(S, R):
    for lang in ('es', 'en'):
        pg = await S.pagina('vacio', lang=lang, caso='supuesta')
        Dc = await V.dic(pg, lang)
        for cid, (ds, bud, names, rates) in CASOS.items():
            v = await ver(pg, estado(ds, bud, lang=lang), lang)
            hay_sec = v is not None and V.sx(lang, 'int_sec') in norm(v['text'])
            ps = [norm(p) for p in (v or {'ps': []})['ps']]
            names = [OB[lang] if n == 'OB' else n for n in names]
            esperada = (sx(lang, 'int_guess', name=names[0], rate=rates[0]) if len(names) == 1 else sx(lang, 'int_guess_n', names=lista(Dc, names)))
            antes = False
            if v and sx(lang, 'int_note') in ps:
                i = ps.index(sx(lang, 'int_note'))
                antes = i > 0 and ps[i - 1] == esperada
            ok(R, f'{cid}_{lang}', hay_sec and esperada in ps and antes, {'esperada': esperada, 'ps': ps})
            if len(names) > 1:
                ok(R, f'{cid}_sin_int_guess_de_una_{lang}', not any(p.startswith(sx(lang, 'int_guess', name='', rate='')[:12]) and '(' in p for p in ps), ps)
        for cid, (ds, bud) in SIN.items():
            v = await ver(pg, estado(ds, bud, lang=lang), lang)
            ps = [norm(p) for p in (v or {'ps': []})['ps']]
            ok(R, f'sin_{cid}_{lang}', v is not None and V.sx(lang, 'int_sec') in norm(v['text']) and not v['guessId'] and not any('supus' in p or 'assumed' in p for p in ps), ps)


async def c_sin(S, R):
    for lang in ('es', 'en'):
        pg = await S.pagina('vacio', lang=lang, caso='sin')
        # el ahorro ₡0 con la frase int_same y sin tasas supuestas
        v = await ver(pg, estado([D('t1', 'Tarjeta', 'card', 500000, 25000, 30)], 25000, lang=lang), lang)
        ok(R, f'ahorro_0_sin_supuesta_{lang}', v is not None and not v['guessId'], v and v['ps'])
        # sin sección del ahorro: no sale aunque haya tasa supuesta
        v = await ver(pg, estado(CORTO[0], CORTO[1], lang=lang), lang)
        ok(R, f'sin_seccion_no_sale_{lang}', v is not None and V.sx(lang, 'int_sec') not in norm(v['text']) and not v['guessId']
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
        if g1 in ps and sx(lang, 'int_note') in ps:
            ok(R, f'una_guess_antes_de_nota_{lang}', ps.index(g1) == ps.index(sx(lang, 'int_note')) - 1, ps)
        v = await ver(pg, estado(NT2, 150000, 'avalanche', lang=lang), lang)
        ps = [norm(p) for p in (v or {'ps': []})['ps']]
        nombres = ['Tarjeta Davivienda', 'Tienda El Gallo']
        gn = sx(lang, 'int_guess_n', names=lista(Dc, nombres))
        ok(R, f'dos_{lang}', v is not None and sx(lang, 'int_never_n', names=lista(Dc, nombres)) in ps and gn in ps, ps)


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
