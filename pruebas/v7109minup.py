"""v7109minup.py · spec 6bh.6: la cuota y el mínimo con céntimos se muestran hacia arriba (₡5,072.38 → ₡5,073; ₡67,089.25 → ₡67,090; ₡12,000 → ₡12,000).

Regla 12: la escribe un agente que NO construyó la v7.109, solo desde el texto de 6bh.6 (no se leyó `minUp` ni su uso en app/index.html). Usa la armazón de
v7101test.py (Sesion, hoja, V, estado en localStorage, reloj fijo 28 oct 2026 10:00 en Costa Rica, Chromium, un JSON por caso, assert al final).

El oráculo está escrito aquí: esperado(m) = ceil(m − 0.005), de la fórmula del spec, no de la app.

Estado: una cuota con 10 por pagar (c1, ₡5,072.38), una cuota que termina este mes (c2, cuota de ₡5,072.38, saldo ₡5,072.38 · una sola por pagar), un préstamo (l1, ₡67,089.25) y una
tarjeta (t1, ₡12,000, el control). Tasas en 0 y el pago al mes igual a la suma de los mínimos, para que ninguna fila pida más que el mínimo.

Casos (SOLO=id,id), a 320 × 568 y 440 × 956, ES y EN:
  hoja       (1, 2, 3) «Sus datos» de la hoja de cada deuda: la fila de la cuota (cuota al mes / cuota del mes / pago mínimo) dice el monto esperado
  deudas     (1, 2, 3) la fila de cada deuda en Deudas (lista; las cuotas, en la hoja «Tus cuotas») dice el mismo monto y nunca el de abajo
  pagos      (1, 2, 3) la fila de cada deuda en «Pagos de este mes» dice el mismo monto; y las tres vistas dicen el mismo número por deuda
  hoy        (4) «Desde {month} te quedan {amount} más al mes» dice ₡5,073 (cuota que termina este mes con d.min de ₡5,072.38)
  guardado   (5) en localStorage d.min sigue siendo 5072.38, 67089.25 y 12000 después de abrir todo lo anterior
  consola    (6) sin errores de consola ni de página

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome MOTORES=chromium
  python v7109minup.py                          (la app de ../app)
  V7109M_HTML=/ruta/index.html python v7109minup.py   (otra versión; o el primer argumento)
  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7109minup.py
Falla con 671e86f9 (hoja, deudas, hoy). No comprobado en iPhone (letra SF Pro) ni en WebKit.
"""
import asyncio, json, math, os, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import v7101test as T  # noqa: E402
from v7101test import ok, hoja, V, async_playwright  # noqa: E402

_h = os.environ.get('V7109M_HTML') or (sys.argv[1] if len(sys.argv) > 1 else os.path.join(T.REPO, 'app', 'index.html'))
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
D = T.deuda
MINS = {'c1': 5072.38, 'c2': 5072.38, 'l1': 67089.25, 't1': 12000}
KEYSHEET = {'c1': 'dv_cuota', 'c2': 'dv_cuota', 'l1': 'dv_min_loan', 't1': 'dv_min_card'}
VISTAS = ((320, 568), (440, 956))
LANGS = ('es', 'en')


def esperado(m):
    """6bh.6: minUp(d) = ceil(d.min − 0.005), en colones enteros."""
    return math.ceil(m - 0.005)


def money(n):
    return '₡' + f'{n:,}'


def otros_montos(m):
    """Los números que NO tiene que decir esa fila: la parte entera hacia abajo (₡5,072) cuando es distinta de la esperada."""
    a = math.floor(m)
    return [money(a)] if a != esperado(m) else []


def estado(v='x', lang='es'):
    e = T._estado_base('base', lang)
    e['pro'] = {'on': False, 'g': [], 'q': {'on': False, 'a': 0}}
    e.update(yearly=[], payments=[], planDone=True)
    e['debts'] = [D('c1', 'Celular', 'cuotas', 50000, MINS['c1'], 10, n=10), D('c2', 'Tele', 'cuotas', 5072.38, MINS['c2'], 12, n=10),
                  D('l1', 'Prestamo', 'loan', 900000, MINS['l1'], 5, 0), D('t1', 'Tarjeta', 'card', 300000, MINS['t1'], 20, 0)]
    e['budget'] = round(sum(d['min'] for d in e['debts']), 2)
    return e


if not hasattr(T, '_estado_base'):
    T._estado_base = T.estado
T.estado = estado


async def abrir(S, W, H, lang, caso):
    return await S.pagina('x', W=W, H=H, lang=lang, caso=caso)


def ver(m, txt):
    """La fila tiene que decir el monto esperado y no el de abajo."""
    e = money(esperado(m))
    return e in txt and not any(o in txt for o in otros_montos(m))


async def c_hoja(S, R):
    for W, H in VISTAS:
        for lang in LANGS:
            pg = await abrir(S, W, H, lang, 'hoja')
            for did, m in MINS.items():
                tg = f'{did}_{W}_{lang}'
                await hoja(pg, f'shHist({json.dumps(did)})')
                lab = await T.i18n(pg, KEYSHEET[did], lang)
                filas = await V(pg, 'filas()')
                f = [x for x in filas if x['lab'] == lab]
                ok(R, f'fila_{tg}', len(f) == 1 and f[0]['val'] == money(esperado(m)), {'rotulo': lab, 'filas': [(x['lab'], x['val']) for x in filas]})


async def abrir_deudas(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(200)
    await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(700)
    if not await pg.query_selector('#view [data-action=dhist][data-id=l1] .name small'):
        pass
    t = await pg.evaluate("()=>(document.querySelector('#view [data-action=dhist][data-id=l1]')||{innerText:''}).innerText")
    if str(esperado(MINS['l1'])) not in t.replace(',', ''):       # vista de a una: pasar a la lista, que dice cuota y mínimo
        await pg.click('[data-action=dmode]'); await pg.wait_for_timeout(700)


async def filas_deudas(pg):
    """{id: texto de su fila en Deudas}: préstamo y tarjeta en la lista; las cuotas, en la hoja «Tus cuotas»."""
    await abrir_deudas(pg)
    out = await pg.evaluate("()=>Object.fromEntries([...document.querySelectorAll('#view [data-action=dhist]')].map(r=>[r.dataset.id,__V.N(r.innerText)]))")
    await pg.click('[data-action=cuotas]'); await pg.wait_for_timeout(700)
    out.update(await pg.evaluate("()=>Object.fromEntries([...document.querySelectorAll('#sheetBody [data-action=dhist]')].map(r=>[r.dataset.id,__V.N(r.innerText)]))"))
    return out


async def c_deudas(S, R):
    for W, H in VISTAS:
        for lang in LANGS:
            pg = await abrir(S, W, H, lang, 'deudas')
            f = await filas_deudas(pg)
            for did, m in MINS.items():
                tg = f'{did}_{W}_{lang}'
                # la fila de una cuota termina con el saldo (c2: ₡5,072 es su saldo, no su cuota): se compara lo que está antes de él
                txt = f.get(did, '')
                if did in ('c1', 'c2') and '₡' in txt:
                    txt = txt[:txt.rfind('₡')]
                ok(R, f'fila_{tg}', did in f and ver(m, txt), {'visto': f.get(did), 'esperado': money(esperado(m))})


async def filas_pagos(pg):
    await hoja(pg, 'shMonth()')
    return await pg.evaluate("()=>Object.fromEntries([...document.querySelectorAll('#payList .mp-row')].map(r=>[r.dataset.id,__V.N(r.querySelector('.amt').innerText)]))")


async def c_pagos(S, R):
    for W, H in VISTAS:
        for lang in LANGS:
            pg = await abrir(S, W, H, lang, 'pagos')
            p = await filas_pagos(pg)
            for did, m in MINS.items():
                tg = f'{did}_{W}_{lang}'
                ok(R, f'fila_{tg}', p.get(did) == money(esperado(m)), {'visto': p.get(did), 'esperado': money(esperado(m))})
            # la hoja, Deudas y Pagos dicen el mismo número por deuda
            await hoja(pg, 'shHist("c1")')
            h = {}
            for did in MINS:
                await hoja(pg, f'shHist({json.dumps(did)})')
                lab = await T.i18n(pg, KEYSHEET[did], lang)
                h[did] = [x['val'] for x in await V(pg, 'filas()') if x['lab'] == lab]
            f = await filas_deudas(pg)
            iguales = all(h[d] == [p.get(d)] and (p.get(d) or '') in f.get(d, '') for d in MINS)
            ok(R, f'mismo_numero_{W}_{lang}', iguales, {'hoja': h, 'pagos': p, 'deudas': f})


async def c_hoy(S, R):
    for W, H in VISTAS:
        for lang in LANGS:
            tg = f'{W}_{lang}'
            pg = await abrir(S, W, H, lang, 'hoy')
            await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.click('.tabs [data-tab=today]'); await pg.wait_for_timeout(600)
            txt = T.norm(await pg.evaluate("()=>document.getElementById('view').innerText"))
            tpl = await T.i18n(pg, 'cuo_end_one', lang)
            cola = T.norm(tpl.split('{month}')[1].replace('{amount}', money(esperado(MINS['c2']))))
            ok(R, f'desde_dice_5073_{tg}', cola in txt and 'Tele' in txt and money(5072) not in txt.split(cola)[0][-40:], {'cola': cola, 'texto': txt[:700]})
            ok(R, f'sin_5072_{tg}', '₡5,072' not in txt, {'texto': txt[:700]})


async def c_guardado(S, R):
    for W, H in VISTAS:
        for lang in LANGS:
            pg = await abrir(S, W, H, lang, 'guardado')
            await filas_pagos(pg); await filas_deudas(pg)
            g = await pg.evaluate("(k)=>Object.fromEntries(JSON.parse(localStorage.getItem(k)).debts.map(d=>[d.id,d.min]))", T.KEY)
            ok(R, f'min_guardado_{W}_{lang}', g == MINS, {'guardado': g, 'esperado': MINS})


CASOS = [('hoja', c_hoja), ('deudas', c_deudas), ('pagos', c_pagos), ('hoy', c_hoy), ('guardado', c_guardado), ('consola', None)]


async def main():
    assert os.path.isfile(HTML), HTML
    base = T.servir_html(HTML)
    resumen, fallan = {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=T.CHROME) if T.CHROME else await p.chromium.launch()
        S = T.Sesion(b, base, base)
        try:
            for nom, fn in CASOS:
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
                        R['ok_sin_excepcion'] = False; R['excepcion'] = (type(ex).__name__ + ': ' + str(ex))[:400]; R['traza'] = traceback.format_exc()[-600:]
                    await S.cerrar()
                    if len(T.ERRS) > n0:
                        R['errores_consola'] = [e[1:] for e in T.ERRS[n0:n0 + 5]]
                pasa = all(v for k, v in R.items() if k.startswith('ok_')) and any(k.startswith('ok_') for k in R)
                R['pasa'] = pasa
                print(json.dumps(R, ensure_ascii=False, default=str)[:3000]); sys.stdout.flush()
                resumen[nom] = 'pasa' if pasa else 'falla'
                if not pasa:
                    fallan.append(nom)
        finally:
            await S.cerrar(); await b.close()
    print(json.dumps({'resumen': 'v7109minup', 'html': HTML, 'letra': T.LETRA, 'casos': resumen, 'fallan': fallan}, ensure_ascii=False))
    assert resumen and not fallan, f'fallan: {fallan}'


if __name__ == '__main__':
    asyncio.run(main())
