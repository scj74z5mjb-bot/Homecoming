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
  uno_48000 y uno_52000 · sonda A1 de Revisión 2 (revision/2026-11-30-k179-manera1): con ₡48,000 (reparte, no termina este mes) la punta
             no avisaba y guardaba ₡48,000; ₡44,000 es más chico y termina: aviso y ₡44,000 (116-Q56, «el monto más chico hasta lo escrito»;
             lectura de la directora, 30 nov 20:13Z). ₡52,000: ₡44,000.
  a_40000, a_42000 y a_50000 · sonda A de Revisión 2 (Deuda 1 sola posible, Tarjeta B con un pago este mes): ₡38,090 en los tres
             (la punta: ₡38,090, sin aviso con ₡42,000, y ₡44,540).
  barrido · uno, A y dos: cada monto escrito de «Tus pagos» a T2 + ₡15,000, cada ₡10 y los bordes: lo que se debe es el más chico hasta lo
             escrito (contra todos los montos de ₡1 en ₡1) o nada en «pregunta» sin respuesta con dos o más deudas; y escribir más nunca dice
             terminar después.
Uso: APPDIR=<carpeta app> SOLO=caso python3 v8/k207.py. MUTANTE=1 corre con window.__k207=false (la manera 2 apagada): falla dos_5800.
MUTANTE=2 corre con window.__k207tramos=false (la búsqueda de antes): fallan uno_80000, uno_48000, uno_52000, a_42000, a_50000 y el barrido.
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


def est_A():
    """Sonda A de Revisión 2 (revision/2026-11-30-k179-manera1/revisor/sonda_revisor.py): Deuda 1 es la única posible; Tarjeta B ya tiene un pago normal este mes."""
    ds = [C.deuda('o', 'Todas mis deudas', 'loan', 16090, 28500, 15, apr=20, onb=True),
          C.deuda('a', 'Deuda 1', 'loan', 15000, 27000, 21, apr=36, ins=6000),
          C.deuda('b', 'Tarjeta B', 'card', 1090, 1500, 8, apr=36)]
    pays = [dict(C.pago('x1', 'o', '2026-11-03', 20000, interest=0), pre=1), C.pago('y1', 'b', '2026-11-05', 2000, interest=90)]
    e = C.estado(ds, pays, budget=28500, salary=1500000)
    e['planDone'] = False
    return e


BARRER = r"""(paso)=>{const W=wizAll(),mt=wiz.method||S.method||'snowball',m=wizMins(W);
 const sin=X=>{if(wizToP2(X))return false;const D=d1State(W,X);return D.mode==='ask'&&D.A.length>=2;};
 const f=X=>sin(X)?false:endsNow(W,X,mt,{to:wizToP2(X)});
 const D0=d1State(W,0),T1=-D0.R,T2=T1+D0.A.reduce((a,d)=>a+dueMin(d),0),hi=Math.ceil(Math.max(T2,m)+15000);
 const t0=Date.now(),ft=new Uint8Array(hi+1);let first=-1;const primero=new Int32Array(hi+1);
 for(let X=0;X<=hi;X++){ft[X]=f(X)?1:0;if(ft[X]&&first<0)first=X;primero[X]=first;}
 const Hs=new Set();for(let H=Math.ceil(m);H<=hi;H+=paso)Hs.add(H);[T1,T1+1,Math.ceil(T2)-1,Math.ceil(T2),first-1,first,first+1].forEach(x=>{if(x>=m&&x<=hi)Hs.add(Math.round(x))});
 const meses=X=>{const to=wizToP2(X),R=simulate(W,X,mt);if(!R.ok)return 9999;const mp=monthPayments(W,X,mt,{to}),e=planEndQ(W,X,mt,R,mp,{to});return calN(e.m,e.sh);};
 const malos=[],sube=[];let ant=null;
 for(const H of [...Hs].sort((a,b)=>a-b)){const v=H-m,X=wizOwed(v),esp=sin(H)?null:(primero[H]>=0&&primero[H]>0?primero[H]:null);
   if(X!==esp)malos.push({H,X,esp});
   const g=X!=null&&H>=X?Math.max(m,X):H,n=meses(g);if(ant&&n>ant.n)sube.push({antes:ant,ahora:{H,guarda:g,n}});ant={H,guarda:g,n};}
 const roto=[];for(let X=1;X<=hi;X++)if(ft[X-1]&&!ft[X]&&roto.length<4)roto.push(X);
 return {m,T1,T2,hi,first,puntos:Hs.size,malos:malos.slice(0,5),n_malos:malos.length,sube:sube.slice(0,5),n_sube:sube.length,roto,ms:Date.now()-t0};}"""


async def barrido(b):
    """Para cada monto escrito de «Tus pagos» a T2 + ₡15,000 (cada ₡10 y los bordes), en la primera pasada del paso 2:
    wizOwed da el monto más chico hasta lo escrito que paga todo (contra todos los montos, de ₡1 en ₡1, con la misma regla), o nada si lo escrito
    cae en «pregunta» con dos o más deudas posibles y sin respuesta (K207); y con lo que se guarda, «Terminás» nunca dice más meses al escribir más."""
    for nom, e in (('uno', est_uno()), ('A', est_A()), ('dos', est_dos())):
        n = 'barrido_' + nom
        ctx, pg, errs = await C.abrir(b, e, reloj=RELOJ, init=INIT)
        await K.ev(pg, "()=>{closeSheet(true);wiz=null;wizOpen()}", 500)
        for _ in range(10):
            if await pg.locator('#wBudget').count():
                break
            await pg.locator('.wiz [data-action=wiz-next]').first.click(); await C.esperar(pg, 400)
        r = await pg.evaluate(BARRER, 10)
        print('INFO', n, json.dumps({k: r[k] for k in ('m', 'T1', 'T2', 'hi', 'first', 'puntos', 'roto', 'ms')}, ensure_ascii=False))
        ok(r['n_malos'] == 0, n + ': en %d montos escritos, lo que se debe es el monto más chico hasta lo escrito (116-Q56), o nada en «pregunta» sin respuesta (K207)' % r['puntos'], r['malos'])
        ok(r['n_sube'] == 0, n + ': escribir más nunca dice terminar después (meses de «Terminás» con lo que se guarda)', r['sube'])
        ok(not errs, n + ': sin errores de consola', errs[:3])
        await ctx.close()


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
            await pg.fill('#wBudget', '%d' % (extra if extra >= 0 else round(-extra - r['mins']))); await C.esperar(pg, 500)   # extra < 0: −total escrito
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
                 ('uno_48000', lambda: caso(b, 'uno_48000', est_uno(), 21000, True, (44000, 44000), este_mes=True, minimo=True)),
                 ('uno_52000', lambda: caso(b, 'uno_52000', est_uno(), 25000, True, (44000, 44000), este_mes=True, minimo=True)),
                 ('a_40000', lambda: caso(b, 'a_40000', est_A(), -40000, True, (38090, 38090), este_mes=True, minimo=True)),
                 ('a_42000', lambda: caso(b, 'a_42000', est_A(), -42000, True, (38090, 38090), este_mes=True, minimo=True)),
                 ('a_50000', lambda: caso(b, 'a_50000', est_A(), -50000, True, (38090, 38090), este_mes=True, minimo=True)),
                 ('barrido', lambda: barrido(b))]
        for k, f in casos:
            if SOLO and k not in SOLO:
                continue
            await f()
        await b.close()
    print(f'K207: {total - len(fallas)} de {total}' + ((' · MUTANTE=' + os.environ.get('MUTANTE') + ' ' + INIT[0]) if INIT else ''))
    sys.exit(1 if fallas else 0)

asyncio.run(main())
