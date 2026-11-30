"""K207 «No avisar hasta saber» (spec 6v8.108 convención 6; voto de Wil, 30 nov 19:27:29Z, manera 2 de revision/2026-11-30-k179-revision/INFORME.md)
y la búsqueda de «lo que se debe» por tramos de D1 (arreglo de error con 116-Q56; riesgo de owedAll que Revisión 2 dejó sin medir).
La escribió quien construye (Constructor), no un revisor: la referencia aparte la escribe Revisión 2 desde el spec.
Lo que Wil leyó en la tarjeta: «Sin aviso y sin bajar el monto mientras falte la respuesta. Guarda lo escrito. Puede no preguntar en un caso donde hoy pregunta.»
Casos, por el camino de la persona (primera pasada del paso 2, sin respuesta; después el paso 5 y Tu plan):
  dos_5800 · el caso de Revisión 2: tarjeta A ₡10,000 al 36 % (mínimo ₡15,000), préstamo B ₡8,000 al 24 % (cuota ₡9,000), ₡6,000 en la
             bienvenida el 3 nov. «Tus pagos» ₡18,460; ₡5,800 de más (₡24,260, la app va a preguntar): sin aviso, guarda ₡24,260 y el paso 5
             pregunta «¿A qué deuda fue?». Con la punta 83d7b144 sale el aviso y guarda ₡18,460.
  dos_reparte · ₡40,000 de más (₡58,460, ya reparte): aviso, y se guarda el monto más chico que paga todo sin preguntar (desde ₡24,460, donde
             empieza «reparte»); con ₡1 menos no paga todo; el paso 5 no pregunta y Tu plan dice «Terminás todo este mes.».
  uno_80000 · tramos, una deuda (manera 1; el caso de Revisión 2 para owedAll): préstamo ₡24,000 al 36 %, póliza ₡6,000, cuota ₡27,000,
             ₡20,000 en la bienvenida. «Termina este mes» vale de ₡44,000 a ₡46,999 (pregunta, con la deuda que la app pone sola), no de
             ₡47,000 a ₡50,719 (reparte) y otra vez desde ₡50,720. Con ₡80,000 escritos: aviso y guarda ₡44,000, el más chico
             (116-Q56). Con la punta 83d7b144 guarda ₡50,720.
  uno_45000 · control: ₡45,000 escritos (pregunta): aviso y ₡44,000, como hoy.
  uno_48000 · como hoy: ₡48,000 escritos (reparte, no termina este mes): sin aviso y guarda ₡48,000. El monto ₡44,000 es más chico y termina;
             la búsqueda de hoy no recorta si lo escrito no paga todo. Queda así hasta que la directora diga otra cosa (ver el spec).
Uso: APPDIR=<carpeta app> SOLO=caso python3 v8/k207.py. MUTANTE=1 corre con window.__k207=false (la manera 2 apagada): falla dos_5800.
MUTANTE=2 corre con window.__k207tramos=false (la búsqueda de antes): falla uno_80000.
"""
import asyncio, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7116'))
import _c116 as C  # noqa
import _campos as K  # noqa

RELOJ = '2026-11-13T10:00:00-06:00'
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
INIT = {'1': ('window.__k207=false',), '2': ('window.__k207tramos=false',)}.get(os.environ.get('MUTANTE', ''), ())
NOTA = "()=>[...document.querySelectorAll('.wiz .brk-note')].map(e=>e.innerText.replace(/\\s+/g,' ').trim()).join(' | ')"
AVISO = 'Con ese monto pagás todas tus deudas de una vez.'

fallas = []; total = 0


def ok(c, nombre, dato=None):
    global total
    total += 1
    if not c:
        fallas.append({'caso': nombre, 'dato': dato})
    print(('OK   ' if c else 'FALLA ') + nombre + ('' if c else ' · ' + json.dumps(dato, ensure_ascii=False)[:500]))


def est_dos():
    ds = [C.deuda('o', 'Todas mis deudas', 'loan', 18000, 18460, 15, apr=20, onb=True),
          C.deuda('a', 'Tarjeta A', 'card', 10000, 15000, 10, apr=36),
          C.deuda('b', 'Préstamo B', 'loan', 8000, 9000, 20, apr=24)]
    e = C.estado(ds, [dict(C.pago('x1', 'o', '2026-11-03', 6000, interest=0), pre=1)], budget=18460, salary=1500000)
    e['planDone'] = False
    return e


def est_uno():
    ds = [C.deuda('o', 'Todas mis deudas', 'loan', 24000, 27000, 15, apr=20, onb=True),
          C.deuda('a', 'Deuda 1', 'loan', 24000, 27000, 21, apr=36, ins=6000)]
    e = C.estado(ds, [dict(C.pago('x1', 'o', '2026-11-03', 20000, interest=0), pre=1)], budget=27000, salary=1500000)
    e['planDone'] = False
    return e


async def recorrer(b, e, extra):
    """Primera pasada: escribe lo de más en el paso 2 (sin respuesta todavía) y sigue hasta el 5 como la persona; anota si el paso 5 preguntó."""
    ctx, pg, errs = await C.abrir(b, e, reloj=RELOJ, init=INIT)
    await K.ev(pg, "()=>{closeSheet(true);wiz=null;wizOpen()}", 500)
    r = dict(pre2='x', notas=None, bud=None, mins=None, pregunto=False)
    for _ in range(24):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if st == 5 and await pg.locator('#view [data-action=wiz-finish]').count() and not await pg.locator('#view [data-action=wiz-pre]').count():
            break
        if st == 2 and r['notas'] is None and await pg.locator('#wBudget').count():
            r['pre2'] = await pg.evaluate("()=>wiz.preTo||null"); r['mins'] = await pg.evaluate("()=>wizMins()")
            await pg.fill('#wBudget', '%d' % extra); await C.esperar(pg, 500)
            r['notas'] = await pg.evaluate(NOTA)
            await pg.locator('.wiz [data-action=wiz-next]').first.click(); await C.esperar(pg, 500)
            r['bud'] = await pg.evaluate("()=>wiz.budget"); continue
        if await pg.locator('#view [data-action=wiz-pre]').count():
            r['pregunto'] = True
            await pg.locator('#view [data-action=wiz-pre]').first.click(); await C.esperar(pg, 500); continue
        if st == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
            await pg.locator('.wiz [data-action=wiz-choose]').first.click(); await C.esperar(pg, 400); continue
        nx = pg.locator('.wiz [data-action=wiz-next]')
        if not await nx.count():
            break
        await nx.first.click(); await C.esperar(pg, 400)
    # el monto guardado y uno menos, con el mismo cálculo de «Terminás» (endsNow) y el estado que quedaría guardado con cada uno
    r['borde'] = await pg.evaluate("""()=>{const W=wizAll(),mt=wiz.method||S.method||'snowball',f=X=>endsNow(W,X,mt,{to:wizToP2(X)}),B=wiz.budget;
      const g=X=>{const D=d1State(W,X);return D.mode==='ask'&&D.A.length>=2&&!wizToAt(X)?false:f(X)}; /* la regla de K207, escrita desde el spec: con dos o más deudas posibles y sin respuesta, un monto con el que la app va a preguntar no cuenta */
      return {modo:d1State(W,B).mode,modo1:d1State(W,B-1).mode,f:g(B),f1:g(B-1),f1_sin207:f(B-1)}}""")
    await pg.locator('#view [data-action=wiz-finish]').first.click(); await C.esperar(pg, 900)
    await K.ev(pg, "()=>closeSheet(true)", 300); await pg.click('.tabs [data-tab=debts]'); await C.esperar(pg, 900)
    r['plan'] = re.sub(r'\s+', ' ', await pg.evaluate("()=>((document.querySelector('#planCard')||{}).innerText||'')"))[:600]
    return ctx, pg, errs, r


async def caso(b, n, e, extra, aviso, guarda, pregunta=None, este_mes=None, minimo=False):
    ctx, pg, errs, r = await recorrer(b, e, extra)
    ok(r['pre2'] is None and r['notas'] is not None, n + ': el paso 2 se contestó en la primera pasada, sin respuesta guardada', r)
    ok((AVISO in (r['notas'] or '')) == aviso, n + (': el paso 2 dice «%s»' % AVISO if aviso else ': el paso 2 no dice «%s»' % AVISO), r)
    lo, hi = guarda
    ok(r['bud'] is not None and lo - 1e-6 <= r['bud'] <= hi + 1e-6, n + ': se guarda %s al mes (%s como mucho)' % (lo, hi), r)
    if minimo:
        ok(r['borde']['f'] and not r['borde']['f1'], n + ': con lo guardado paga todo este mes y con ₡1 menos no (116-Q56)', r)
    if pregunta is not None:
        ok(r['pregunto'] == pregunta, n + (': el paso 5 pregunta «¿A qué deuda fue?»' if pregunta else ': el paso 5 no pregunta (ya reparte)'), r)
    if este_mes is not None:
        ok(('Terminás todo este mes.' in r['plan']) == este_mes, n + (': Tu plan dice «Terminás todo este mes.»' if este_mes else ': Tu plan no dice «Terminás todo este mes.»'), r)
    ok(not errs, n + ': sin errores de consola', errs[:3])
    await ctx.close()


async def main():
    async with C.async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        casos = [('dos_5800', lambda: caso(b, 'dos_5800', est_dos(), 5800, False, (24260, 24260), pregunta=True)),
                 ('dos_reparte', lambda: caso(b, 'dos_reparte', est_dos(), 40000, True, (24460, 58460), pregunta=False, este_mes=True, minimo=True)),
                 ('uno_80000', lambda: caso(b, 'uno_80000', est_uno(), 53000, True, (44000, 44000), este_mes=True, minimo=True)),
                 ('uno_45000', lambda: caso(b, 'uno_45000', est_uno(), 18000, True, (44000, 44000), este_mes=True, minimo=True)),
                 ('uno_48000', lambda: caso(b, 'uno_48000', est_uno(), 21000, False, (48000, 48000), este_mes=False))]
        for k, f in casos:
            if SOLO and k not in SOLO:
                continue
            await f()
        await b.close()
    print(f'K207: {total - len(fallas)} de {total}' + ((' · MUTANTE=' + os.environ.get('MUTANTE') + ' ' + INIT[0]) if INIT else ''))
    sys.exit(1 if fallas else 0)

asyncio.run(main())
