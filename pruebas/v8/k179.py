"""K179 y K202 (spec 6v8.108; Wil 29 nov 18:46:15Z «Sí, ya lo tiene restado»; convención 3, Wil 30 nov 15:51:36Z, lectura 1).
La escribió quien construye (Constructor), no un revisor: la referencia aparte la escribe Revisión 2 desde el spec.
El pago de la bienvenida con respuesta es un pago regular de d de este mes, ya restado del saldo B, partido con la tasa y la póliza de d.
Casos (por el camino de la persona: Armá tu plan, la respuesta en «¿A qué deuda fue?», el paso 5, «Listo», Tu plan):
  rev_27000 · el caso del revisor (préstamo B ₡15,000, 36 %, póliza ₡6,000, cuota ₡27,000; ₡20,000 el 3 nov): con ₡27,000 no dice «este mes»
              (6v8.108 punto 3: faltan ₡15,000, no ₡1,450); la partición es interés ₡845, póliza ₡6,000, capital ₡13,155.
  rev_34999 y rev_35000 · el borde: con ₡34,999 no termina este mes; con ₡35,000 sí («Terminás todo este mes.» y «con esto queda en cero»).
  tarjeta · una tarjeta de crédito no lleva póliza (Wil 30 nov: «Solo las tarjetas no incluyen poliza»): póliza 0, y termina este mes
            con lo que falta = B (₡1 de diferencia como mucho, punto 3) y no con ₡1 menos.
  k202 · el hueco de K116 (Revisión 2, 30 nov): ₡25,000 de la bienvenida a Tarjeta Roja; el paso 5 dice «porque ya anotaste pagos distintos a tu plan».
  p2_8000, p2_20000, p2_usd10 y p2_usd40 · convención 6, una sola deuda posible (hallazgo 1 de Revisión 2, 30 nov): en la PRIMERA pasada del paso 2
              el tope de 6bu.9 prueba cada monto con la deuda que la app pondría sola. ₡8,000 de más: sin aviso, guarda ₡29,450, «en 1 mes»;
              ₡20,000 de más: aviso, guarda ₡35,000, «este mes». En dólares (B $30 al 36 %, póliza $12, cuota $54, $40 en la bienvenida):
              $10 de más sin aviso y guarda $53 («Tu cuota» $43); $40 de más con aviso, guarda $70 ($70.01 como mucho) y «este mes».
  conv7 · «¿Ya pagaste?» (6v8.54) no pregunta por d con el pago de la bienvenida asignado (convención 7).
  conv4 · horas, historial de pagos y CSV quedan como hoy (convención 4): iguales con __k179 prendido y apagado.
Uso: APPDIR=<carpeta app> SOLO=caso python3 v8/k179.py. MUTANTE=1 corre con window.__k179=false (lo de antes): tiene que fallar
en rev_27000, rev_34999, tarjeta y k202. MUTANTE=2 corre con window.__k179p2=false: tiene que fallar en p2_8000, p2_20000, p2_usd10 y p2_usd40 (42 de 50); MUTANTE=1 da 33 de 50.
"""
import asyncio, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7116'))
import _c116 as C  # noqa
import _campos as K  # noqa

RELOJ = '2026-11-13T10:00:00-06:00'
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
INIT = {'1': ('window.__k179=false',), '2': ('window.__k179p2=false',)}.get(os.environ.get('MUTANTE', ''), ())
src = open(os.path.join(AQUI, '..', 'v7116', 'k104_azar.py'), encoding='utf-8').read()
src = src[:src.index('async def main')]
import types  # noqa
A = types.ModuleType('A'); A.__file__ = os.path.join(AQUI, '..', 'v7116', 'k104_azar.py'); exec(src, A.__dict__)

fallas = []; total = 0


def ok(c, nombre, dato=None):
    global total
    total += 1
    if not c:
        fallas.append({'caso': nombre, 'dato': dato})
    print(('OK   ' if c else 'FALLA ') + nombre + ('' if c else ' · ' + json.dumps(dato, ensure_ascii=False)[:400]))


def est_rev(bud, tipo='loan', ins=6000):
    ds = [C.deuda('o', 'Todas mis deudas', 'loan', 15000, 27000, 15, apr=20, onb=True),
          C.deuda('a', 'Deuda 1', tipo, 15000, 27000, 21, apr=36, ins=ins)]
    e = C.estado(ds, [dict(C.pago('x1', 'o', '2026-11-03', 20000, interest=0), pre=1)], budget=bud, salary=1500000)
    e['planDone'] = False
    return e


def est_k202():
    ds = [C.deuda('o', 'Todas mis deudas', 'loan', 1090000, 56000, 15, apr=20, onb=True),
          C.deuda('a', 'Tarjeta Roja', 'card', 400000, 20000, 5, apr=36),
          C.deuda('b', 'Préstamo del banco', 'loan', 720000, 36000, 20, apr=24, ins=5000)]
    e = C.estado(ds, [dict(C.pago('x1', 'o', '2026-11-03', 25000, interest=0), pre=1)], budget=56000, salary=1500000)
    e['planDone'] = False
    return e


async def armar(b, e, contestar='a'):
    ctx, pg, errs = await C.abrir(b, e, reloj=RELOJ, init=INIT)
    await K.ev(pg, "()=>{closeSheet(true);wiz=null;wizOpen()}", 500)
    vio = await A.avanzar(pg, contestar=contestar) if 'contestar' in A.avanzar.__code__.co_varnames else await A.avanzar(pg)
    return ctx, pg, errs, vio


async def paso5(pg):
    return C.norm(await pg.evaluate("()=>{const w=document.querySelector('#view');return w?w.innerText:''}"))


async def tuplan(pg):
    await pg.locator('#view [data-action=wiz-finish]').first.click(); await C.esperar(pg, 900)
    await K.ev(pg, "()=>closeSheet(true)", 300); await pg.click('.tabs [data-tab=debts]'); await C.esperar(pg, 900)
    return re.sub(r'\s+', ' ', await pg.evaluate("()=>((document.querySelector('#planCard')||{}).innerText||'')"))


async def caso_rev(b, bud, termina):
    n = f'rev_{bud}'
    ctx, pg, errs, vio = await armar(b, est_rev(bud))
    w = await pg.evaluate("()=>({b:wiz.budget,preTo:wiz.preTo||null,wizTo:wizTo()})")
    ok(w['b'] == bud and w['preTo'] == 'a', n + ': llegó al paso 5 con el pago y la respuesta a Deuda 1', {'wiz': w, 'vio': vio})
    v5 = await paso5(pg)
    ok(('con esto queda en cero' in v5) == termina, n + (': el paso 5 dice «con esto queda en cero»' if termina else ': el paso 5 no dice «con esto queda en cero»'), v5[:300])
    plan = await tuplan(pg)
    ok(('Terminás todo este mes.' in plan) == termina, n + (': Tu plan dice «Terminás todo este mes.»' if termina else ': Tu plan no dice «Terminás todo este mes.» (faltan ₡15,000, 6v8.108 punto 3)'), plan[:300])
    if bud == 27000:
        k = await pg.evaluate("()=>{const d=S.debts.find(x=>x.id==='a'),L=typeof k179Of==='function'?k179Of(d):[];return L.map(p=>({total:p.total,interest:p.interest,ins:p.ins,cap:principalOf(p)}))}")
        ok(k == [{'total': 20000, 'interest': 845, 'ins': 6000, 'cap': 13155}], n + ': la partición del punto 3 es interés ₡845, póliza ₡6,000, capital ₡13,155', k)
        g = await pg.evaluate("()=>{const S0=S.payments.find(p=>p.id==='x1');return {to:S0.to||null,interest:S0.interest,ins:S0.ins||0,debt:S0.debt}}")
        ok(g == {'to': 'a', 'interest': 0, 'ins': 0, 'debt': 'o'}, n + ': el pago guardado no se reescribe (punto 4)', g)
    ok(not errs, n + ': sin errores de consola', errs[:3])
    await ctx.close()


async def caso_tarjeta(b):
    n = 'tarjeta'
    ctx, pg, errs, vio = await armar(b, est_rev(27000, tipo='card', ins=0))
    r = await pg.evaluate("""()=>{const W=wizAll(),mt=wiz.method||S.method||'snowball',m=wizMins(W);
      const f=X=>endsNow(W,X,mt,{to:wizToAt(X)});const g=owedAll(f,m+5e6,W);
      const d=W.find(x=>x.id==='a');const L=k179With({to:wizToAt(g)},()=>k179Of(d));return {g,fg:f(g),fg1:f(g-1),L:L.map(p=>({interest:p.interest,ins:p.ins,cap:principalOf(p)}))}}""")
    # S0 = 35,000 ÷ 1.03 = 33,980.58; interés al colón ₡1,019; capital ₡18,981; base ₡33,981; falta B = ₡15,000 (+ ₡1 como mucho)
    ok(r['L'] == [{'interest': 1019, 'ins': 0, 'cap': 18981}], n + ': póliza 0 en la tarjeta; interés ₡1,019 y capital ₡18,981', r)
    ok(r['fg'] and not r['fg1'] and 35000 <= r['g'] <= 35001, n + ': lo que se debe es ₡20,000 + B (₡35,000, ₡1 de más como mucho), y con ₡1 menos no termina', r)
    ok(not errs, n + ': sin errores de consola', errs[:3])
    await ctx.close()


async def caso_k202(b):
    n = 'k202'
    ctx, pg, errs, vio = await armar(b, est_k202())
    w = await pg.evaluate("()=>({b:wiz.budget,preTo:wiz.preTo||null,wizTo:wizTo(),rows:wizMP(wizAll(),wiz.budget,wiz.method).map(x=>[x.d.id,x.amount,x.part||0,x.plan])})")
    v5 = await paso5(pg)
    m = re.search(r'Este mes pagás ₡[\d,]+[^:]*:', v5)
    linea = m.group(0) if m else None
    ok(w['preTo'] == 'a' and linea is not None, n + ': el paso 5 tiene la línea «Este mes pagás …:» con la respuesta a Tarjeta Roja', {'wiz': w, 'vio': vio, 'paso5': v5[:300]})
    ok(bool(linea) and 'porque ya anotaste pagos distintos a tu plan' in linea, n + ': la línea dice «porque ya anotaste pagos distintos a tu plan» (6v8.108 punto 9b, línea 542)', {'linea': linea, 'wiz': w})
    ok(not errs, n + ': sin errores de consola', errs[:3])
    await ctx.close()


NOTA = "()=>[...document.querySelectorAll('.wiz .brk-note')].map(e=>e.innerText.replace(/\\s+/g,' ').trim()).join(' | ')"
AVISO = 'Con ese monto pagás todas tus deudas de una vez.'


def est_usd():
    ds = [C.deuda('o', 'Todas mis deudas', 'loan', 30, 54, 15, apr=20, onb=True),
          C.deuda('a', 'Deuda 1', 'loan', 30, 54, 21, apr=36, ins=12)]
    e = C.estado(ds, [dict(C.pago('x1', 'o', '2026-11-03', 40, interest=0), pre=1)], budget=54, salary=3000, cur='$')
    e['planDone'] = False
    return e


async def paso2(b, e, extra, cur='₡'):
    """Primera pasada: escribe lo de más en el paso 2 (sin respuesta todavía) y sigue hasta el 5 como la persona."""
    ctx, pg, errs = await C.abrir(b, e, reloj=RELOJ, init=INIT)
    await K.ev(pg, "()=>{closeSheet(true);wiz=null;wizOpen()}", 500)
    notas = None; pre2 = 'x'; bud = None
    for _ in range(20):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if st == 5 and await pg.locator('#view [data-action=wiz-finish]').count():
            break
        if st == 2 and notas is None and await pg.locator('#wBudget').count():
            pre2 = await pg.evaluate("()=>wiz.preTo||null")
            await pg.fill('#wBudget', ('%d' % extra) if cur == '₡' else ('%.2f' % extra)); await C.esperar(pg, 500)
            notas = await pg.evaluate(NOTA)
            await pg.locator('.wiz [data-action=wiz-next]').first.click(); await C.esperar(pg, 500)
            bud = await pg.evaluate("()=>wiz.budget"); continue
        if await pg.locator('#view [data-action=wiz-pre]').count():
            await pg.locator('#view [data-action=wiz-pre]').first.click(); await C.esperar(pg, 500); continue
        if st == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
            await pg.locator('.wiz [data-action=wiz-choose]').first.click(); await C.esperar(pg, 400); continue
        nx = pg.locator('.wiz [data-action=wiz-next]')
        if not await nx.count():
            break
        await nx.first.click(); await C.esperar(pg, 400)
    v5 = await paso5(pg)
    plan = await tuplan(pg)
    return ctx, pg, errs, dict(pre2=pre2, notas=notas, bud=bud, v5=v5[:260], plan=plan[:260])


async def caso_p2(b, n, e, extra, aviso, guarda, este_mes, cur='₡'):
    ctx, pg, errs, r = await paso2(b, e, extra, cur)
    ok(r['pre2'] is None and r['notas'] is not None, n + ': el paso 2 se contestó en la primera pasada, sin respuesta guardada', r)
    ok((AVISO in (r['notas'] or '')) == aviso, n + (': el paso 2 dice «%s»' % AVISO if aviso else ': el paso 2 no dice «%s»' % AVISO), r)
    lo, hi = guarda
    ok(r['bud'] is not None and lo - 1e-6 <= r['bud'] <= hi + 1e-6, n + ': se guarda %s al mes (%s como mucho)' % (lo, hi), r)
    ok(('Terminás todo este mes.' in r['plan']) == este_mes, n + (': Tu plan dice «Terminás todo este mes.»' if este_mes else ': Tu plan no dice «Terminás todo este mes.»'), r)
    ok(not errs, n + ': sin errores de consola', errs[:3])
    await ctx.close()


def est_guardado(due=21):
    """Después de «Listo»: el pago de la bienvenida ya guardado con la respuesta Deuda 1 (p.to)."""
    ds = [C.deuda('o', 'Todas mis deudas', 'loan', 15000, 27000, 15, apr=20, onb=True),
          C.deuda('a', 'Deuda 1', 'loan', 15000, 27000, due, apr=36, ins=6000)]
    e = C.estado(ds, [dict(C.pago('x1', 'o', '2026-11-03', 20000, interest=0), pre=1, to='a')], budget=35000, salary=1500000)
    return e


async def caso_conv7(b):
    n = 'conv7'
    r = {}
    for k179 in (True, False):
        ctx, pg, errs = await C.abrir(b, est_guardado(due=5), reloj=RELOJ, init=INIT if k179 else ('window.__k179=false',))
        r[k179] = await pg.evaluate("()=>window.__q54Candidatas?window.__q54Candidatas(S.debts,['a']).map(d=>d.id):null")
        ok(not errs, n + ': sin errores de consola (%s)' % ('prendido' if k179 else 'apagado'), errs[:3])
        await ctx.close()
    ok(r[True] == [], n + ': «¿Ya pagaste?» no pregunta por Deuda 1, que ya tiene el pago de la bienvenida asignado (convención 7)', r)
    ok(r[False] == ['a'], n + ': control: con __k179=false sí la pregunta (vence el 5, hoy es 13)', r)


async def caso_conv4(b):
    n = 'conv4'
    out = {}
    for k179 in (True, False):
        ctx, pg, errs = await C.abrir(b, est_guardado(), reloj=RELOJ, init=INIT if k179 else ('window.__k179=false',))
        out[k179] = await pg.evaluate("""()=>({csv:csv(),ph:JSON.stringify(payHours()),hist:JSON.stringify(S.payments),
          hoy:((document.querySelector('#view')||{}).innerText||'').match(/[\\d,.]+ (horas|meses)[^\\n]{0,40}/g)})""")
        await pg.click('.tabs [data-tab=progress]'); await C.esperar(pg, 900)
        pr = re.sub(r'\s+', ' ', await pg.evaluate("()=>(document.querySelector('#view')||{}).innerText||''"))
        out[k179]['prog'] = [pr.split('Cuánto del camino')[0], (re.search(r'Historial de pagos \d+', pr) or [None])[0]]   # las horas de vuelta y el historial; «Con tu plan te ahorrás» es del plan y puede cambiar
        ok(not errs, n + ': sin errores de consola (%s)' % ('prendido' if k179 else 'apagado'), errs[:3])
        await ctx.close()
    a, z = out[True], out[False]
    ok(a['hist'] == z['hist'], n + ': lo guardado (historial de pagos) es igual con K179 prendido y apagado', [a['hist'][:200], z['hist'][:200]])
    ok(a['csv'] == z['csv'], n + ': el CSV es igual con K179 prendido y apagado', [a['csv'][:300], z['csv'][:300]])
    ok(a['ph'] == z['ph'] and a['hoy'] == z['hoy'], n + ': las horas (payHours y Hoy) son iguales con K179 prendido y apagado', [a['ph'], z['ph'], a['hoy'], z['hoy']])
    ok(a['prog'] == z['prog'] and a['prog'][1], n + ': Progreso dice las mismas horas de vuelta y el mismo «Historial de pagos» con K179 prendido y apagado', [a['prog'], z['prog']])


async def main():
    async with C.async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        casos = [('rev_27000', lambda: caso_rev(b, 27000, False)), ('rev_34999', lambda: caso_rev(b, 34999, False)),
                 ('rev_35000', lambda: caso_rev(b, 35000, True)), ('tarjeta', lambda: caso_tarjeta(b)), ('k202', lambda: caso_k202(b)),
                 ('p2_8000', lambda: caso_p2(b, 'p2_8000', est_rev(27000), 8000, False, (29450, 29450), False)),
                 ('p2_20000', lambda: caso_p2(b, 'p2_20000', est_rev(27000), 20000, True, (35000, 35001), True)),
                 ('p2_usd10', lambda: caso_p2(b, 'p2_usd10', est_usd(), 10, False, (53, 53), False, '$')),
                 ('p2_usd40', lambda: caso_p2(b, 'p2_usd40', est_usd(), 40, True, (70, 70.01), True, '$')),
                 ('conv7', lambda: caso_conv7(b)), ('conv4', lambda: caso_conv4(b))]
        for k, f in casos:
            if SOLO and k not in SOLO:
                continue
            await f()
        await b.close()
    print(f'K179: {total - len(fallas)} de {total}' + ((' · MUTANTE=' + os.environ.get('MUTANTE') + ' ' + INIT[0]) if INIT else ''))
    sys.exit(1 if fallas else 0)

asyncio.run(main())
