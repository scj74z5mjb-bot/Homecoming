"""v7.116 · spec 6v8.115 (K248; Wil 1 dic 02:27:14Z, «Sí, antes de la beta»): la nota del paso 2 de Armá tu plan («Con eso terminás unos
{n} meses antes…» wz2_sooner, o «…casi en la misma fecha» wz2_same) sale de la misma cuenta que «Terminás» de Tu plan: n = meses de Tu plan con
los mínimos − meses con lo escrito (meses de calendario, planEndQ).

Casos (reloj 15 nov 2026):
  fijo     el caso de Revisión 2 (revision/2026-11-30-k236/guiones/sonda_h1rev.py): Tarjeta Azul ₡40,000 al 36 %, mínimo ₡10,000, ₡4,000
           anotados; Préstamo Dos ₡25,000 al 0 %, cuota ₡12,000 pagada; ₡70,000 en la bienvenida. Con ₡1,000, ₡2,000 y ₡5,000 de más la
           nota es wz2_same, letra por letra (ES y EN), y Tu plan dice los mismos meses con los mínimos y con lo escrito. Antes: «1 mes antes».
  barrido  la referencia aparte de Revisión 2 para K236 (v8/k248/ref236.py, copiada sin cambios, md5 9f52f833), semilla 236, 40 escenarios,
           tres montos y uno más por escenario (como revision/2026-11-30-k236/guiones/nota236.py): cada nota dice n = lo que baja Tu plan
           (0 si es wz2_same). Se exige 0 distintas y al menos 100 notas leídas.
Mutante: K248=0 (window.__k248 = false) hace fallar los dos casos. Con la punta af5d1e2c (app 09148cf4) fallan los dos.
Spec 6v8.117 (K253, Wil 1 dic 04:10:59Z, opción 1):
  sin_interes  el caso de la tarjeta (revision/2026-12-01-k248, anexo de H2; reloj 13 nov, sin pagar noviembre): préstamo al 0 %, saldo ₡90,000,
               cuota ₡30,000, ₡5,000 de más. La nota es wz2_ends con la cuenta de Tu plan: «Con eso terminás en 2 meses (enero de 2027).» y
               «With that you finish in 2 months (January 2027).»; Tu plan dice los mismos meses con ₡30,000 y con ₡35,000. El caso fijo de arriba
               (el interés baja) es el control: sigue con wz2_same.
Mutante: K253=0 (window.__k253 = false) hace fallar sin_interes. Con la punta f14bbb74 (app 3b4379c0) falla sin_interes.
Uso (desde pruebas/): CHROME=… python v8/k248.py   (APPDIR=carpeta de la app; SOLO=fijo|barrido|sin_interes). Usa assert; solo Chromium;
tarda unos 6 min; no comprobado en iPhone.
"""
import asyncio, json, os, random, re, sys, types

AQUI = os.path.dirname(os.path.abspath(__file__)); PR = os.path.dirname(AQUI)
os.environ['PRUEBAS'] = PR
APP = os.environ.get('APPDIR') or os.path.join(os.path.dirname(PR), 'app')
REF = os.path.join(AQUI, 'k248', 'ref236.py')
sys.argv = [REF, APP, '/dev/null']
_src = open(REF, encoding='utf-8').read(); _src = _src[:_src.index('\nasync def main')]
M = types.ModuleType('ref236'); M.__file__ = REF; exec(compile(_src, REF, 'exec'), M.__dict__)
C = M.C
INIT = ('window.__k248=false',) if os.environ.get('K248') == '0' else ()
if os.environ.get('K253') == '0':
    INIT = INIT + ('window.__k253=false',)
SOLO = os.environ.get('SOLO', '')
RELOJ = '2026-11-15T10:00:00-06:00'
RX_N = re.compile(r'(?:terminás|you finish about) (\d+) (?:mes|meses|month|months) (?:antes|sooner)')
SAME = {'es': 'Con eso pagás menos intereses, aunque terminás casi en la misma fecha.',
        'en': 'With that you pay less interest, though you finish around the same date.'}
TXT = "()=>((document.querySelector('#view')||{}).innerText||'').replace(/\\s+/g,' ')"


async def paso2(pg, est, mas=None, X=None):
    """Armá tu plan por los botones hasta el paso 2; lo de más con fill; devuelve (mínimos, texto de la nota)."""
    e = json.loads(json.dumps(est)); e['planDone'] = False
    await pg.evaluate("(e)=>{try{closeSheet(true)}catch(_){};wiz=null;S=JSON.parse(JSON.stringify(e));save(true);wizOpen()}", e)
    await C.esperar(pg, 300)
    for _ in range(10):
        if await pg.evaluate("()=>wiz&&wiz.step") == 2 and await pg.locator('#wBudget').count():
            break
        await pg.locator('.wiz [data-action=wiz-next]').first.click(); await C.esperar(pg, 400)
    assert await pg.evaluate("()=>wiz&&wiz.step") == 2, 'no llegó al paso 2'
    mins = await pg.evaluate("()=>wizMins(wizAll())")
    if mas is None:
        mas = max(0, round(X - mins))
    await pg.fill('#wBudget', ''); await C.esperar(pg, 150)
    await pg.fill('#wBudget', str(mas)); await C.esperar(pg, 500)
    nota = await pg.evaluate("()=>((document.querySelector('#wBudgetR')||{}).innerText||'').replace(/\\s+/g,' ').trim()")
    return mins, nota


def n_de(nota, lang='es'):
    m = RX_N.search(nota or '')
    if m:
        return int(m.group(1))
    if SAME[lang] in (nota or ''):
        return 0
    if (nota or '').startswith(('Con eso terminás ', 'With that you finish ')):   # wz2_ends: con los mínimos no termina, o (6v8.117, K253) misma fecha sin bajar el interés
        return 'ends'
    return None


def fijo_est():
    ds = [C.deuda('T', 'Tarjeta Azul', 'card', 40000, 10000, 10, apr=36), C.deuda('L', 'Préstamo Dos', 'loan', 25000, 12000, 12, apr=0)]
    ps = [C.pago('a', 'T', '2026-11-10', 4000), C.pago('b', 'L', '2026-11-12', 12000), dict(C.pago('w', 'onb', '2026-11-03', 70000), pre=1)]
    e = C.estado(ds, ps, budget=0, salary=900000); e['planDone'] = False
    return e


async def fijo(b):
    est = fijo_est(); malos = []
    for lang in ('es', 'en'):
        e = dict(est, lang=lang)
        ctx, pg, errs = await C.abrir(b, e, reloj=RELOJ, lang=lang, carpeta=APP, fijo=True, init=INIT)
        r0 = await M.tu_plan(pg, e, 22000); m0 = M.meses_de(M.RX_PLAN.search(r0['v'])) if lang == 'es' else None
        for mas in (1000, 2000, 5000):
            mins, nota = await paso2(pg, e, mas=mas)
            ok = mins == 22000 and nota == SAME[lang]
            if lang == 'es':
                rx = await M.tu_plan(pg, e, 22000 + mas); mx = M.meses_de(M.RX_PLAN.search(rx['v']))
                ok = ok and m0 is not None and m0 == mx
            print(f'fijo {lang} +{mas}: mínimos {mins} · nota «{nota}»' + (f' · Tu plan {m0} y {mx} meses' if lang == 'es' else ''), 'OK' if ok else 'FALLA', flush=True)
            if not ok:
                malos.append((lang, mas, nota))
        assert not errs, errs[:3]
        await ctx.close()
    assert not malos, malos
    print('fijo: 6 de 6')


async def barrido(b):
    rnd = random.Random(236); casos = [M.escenario(rnd, i) for i in range(40)]
    cuenta = dict(notas=0, igual=0, distinta=0, sin_nota=0); malos = []
    ctx, pg, errs = await C.abrir(b, casos[0]['est'], reloj=M.RELOJ, carpeta=APP, fijo=True, init=INIT)
    for c in casos:
        est = c['est']
        r0 = await M.tu_plan(pg, est, c['mins']); m0 = M.meses_de(M.RX_PLAN.search(r0['v']))
        for X in sorted({round(c['mins'] + (c['W'] - c['mins']) * f) for f in (.25, .5, 1)} | {c['W'] + 1}):
            if X <= c['mins']:
                continue
            _, nota = await paso2(pg, est, X=X)
            n = n_de(nota)
            if n in (0, 'ends') and m0 is not None:   # 6v8.117 (K253): «pagás menos intereses» solo si el interés baja ₡1 o más
                baja = await pg.evaluate("(X)=>{const W=wizAll(),m=wizMins(W),mt=wiz.method||'snowball';return Math.round(simulate(W,m,mt).interest-simulate(W,X,mt).interest)}", X)
                if (n == 0) != (baja >= 1):
                    cuenta['interes_mal'] = cuenta.get('interes_mal', 0) + 1
                    malos.append(dict(i=c['i'], X=X, k253='same sin bajar' if n == 0 else 'ends bajando', baja=baja, txt=nota[:120]))
                else:
                    cuenta['interes_bien'] = cuenta.get('interes_bien', 0) + 1
            if n is None or (n == 'ends' and m0 is None):
                cuenta['sin_nota'] += 1; continue
            if n == 'ends':
                n = 0; cuenta['ends'] = cuenta.get('ends', 0) + 1
            r = await M.tu_plan(pg, est, X); mx = M.meses_de(M.RX_PLAN.search(r['v']))
            cuenta['notas'] += 1
            if m0 is not None and mx is not None and n == max(0, m0 - mx) and m0 - mx >= 0:
                cuenta['igual'] += 1
            else:
                cuenta['distinta'] += 1
                malos.append(dict(i=c['i'], X=X, modo=r.get('modo'), nota=n, baja_tu_plan=None if None in (m0, mx) else m0 - mx, txt=nota[:120]))
    assert not errs, errs[:3]
    await ctx.close()
    print('barrido', json.dumps(cuenta, ensure_ascii=False))
    for x in malos[:6]:
        print('MAL', json.dumps(x, ensure_ascii=False))
    assert cuenta['notas'] >= 100, cuenta
    assert cuenta['distinta'] == 0, f"{cuenta['distinta']} de {cuenta['notas']} notas distintas de Tu plan"
    assert cuenta.get('interes_mal', 0) == 0, f"{cuenta.get('interes_mal')} notas con la regla del interés al revés (6v8.117)"
    print(f"barrido: {cuenta['igual']} de {cuenta['notas']} notas iguales a Tu plan")


ENDS = {'es': 'Con eso terminás en 2 meses (enero de 2027).', 'en': 'With that you finish in 2 months (January 2027).'}


async def sin_interes(b):
    malos = []
    for lang in ('es', 'en'):
        e = C.estado([C.deuda('p', 'Préstamo', 'loan', 90000, 30000, 20, apr=0)], [], budget=30000, salary=900000, lang=lang)
        ctx, pg, errs = await C.abrir(b, e, reloj='2026-11-13T10:00:00-06:00', lang=lang, carpeta=APP, fijo=True, init=INIT)
        mins, nota = await paso2(pg, e, mas=5000)
        I = await pg.evaluate("()=>{const W=wizAll(),m=wizMins(W),mt=wiz.method||'snowball';return [simulate(W,m,mt).interest,simulate(W,m+5000,mt).interest]}")
        ok = mins == 30000 and nota == ENDS[lang] and I == [0, 0]
        if lang == 'es':
            r0 = await M.tu_plan(pg, e, 30000); r1 = await M.tu_plan(pg, e, 35000)
            m0, m1 = M.meses_de(M.RX_PLAN.search(r0['v'])), M.meses_de(M.RX_PLAN.search(r1['v']))
            ok = ok and m0 == m1 == 2
        print(f'sin_interes {lang}: mínimos {mins} · intereses {I} · nota «{nota}»' + (f' · Tu plan {m0} y {m1} meses' if lang == 'es' else ''), 'OK' if ok else 'FALLA', flush=True)
        if not ok:
            malos.append((lang, nota))
        assert not errs, errs[:3]
        await ctx.close()
    assert not malos, malos
    print('sin_interes: 2 de 2')


async def main():
    from playwright.async_api import async_playwright
    casos = [('fijo', fijo), ('barrido', barrido), ('sin_interes', sin_interes)]
    res = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for nom, f in casos:
            if SOLO and nom not in SOLO.split(','):
                continue
            try:
                await f(b); res.append((nom, True))
            except AssertionError as e:
                print(nom, 'FALLA', str(e)[:600], flush=True); res.append((nom, False))
        await b.close()
    ok = sum(1 for _, x in res if x)
    print(f'k248: {ok} de {len(res)} casos pasan' + (' (' + ', '.join(INIT) + ')' if INIT else ''))
    sys.exit(0 if ok == len(res) else 1)

asyncio.run(main())
