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
Uso: APPDIR=<carpeta app> SOLO=caso python3 v8/k179.py. MUTANTE=1 corre con window.__k179=false (lo de antes): tiene que fallar
en rev_27000, rev_34999, tarjeta y k202.
"""
import asyncio, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7116'))
import _c116 as C  # noqa
import _campos as K  # noqa

RELOJ = '2026-11-13T10:00:00-06:00'
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
INIT = ('window.__k179=false',) if os.environ.get('MUTANTE') == '1' else ()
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


async def main():
    async with C.async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        casos = [('rev_27000', lambda: caso_rev(b, 27000, False)), ('rev_34999', lambda: caso_rev(b, 34999, False)),
                 ('rev_35000', lambda: caso_rev(b, 35000, True)), ('tarjeta', lambda: caso_tarjeta(b)), ('k202', lambda: caso_k202(b))]
        for k, f in casos:
            if SOLO and k not in SOLO:
                continue
            await f()
        await b.close()
    print(f'K179: {total - len(fallas)} de {total}' + (' · MUTANTE=1 (window.__k179=false)' if INIT else ''))
    sys.exit(1 if fallas else 0)

asyncio.run(main())
