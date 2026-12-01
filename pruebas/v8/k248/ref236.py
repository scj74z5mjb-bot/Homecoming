"""K236 · referencia aparte de Revisión 2 (1 dic 2026), escrita desde el spec 6v8.113 (9f9869a4) sin ver el código de K236 (76ee3afc).

El caso del spec: un pago de la bienvenida sin respuesta (P), y A vacía (toda deuda con saldo que no es compra a cuotas ya tiene un pago
regular este mes). Con lo escrito X <= cuotas + P el modo es «cubierto». Desde 6v8.113, con A vacía, «Terminás» sigue el camino de
«reparte». Lo que la referencia exige, con datos propios (semilla 236), préstamos al 0 % sin póliza (así la cuenta es exacta sin intereses):
  M1  (modelo propio) «Terminás» de Tu plan = los meses que salen de: este mes cada deuda paga su fila de «Cuánto va» (la fila no cambia con
      K236, spec punto 3; la leo de monthPayments); lo que queda de cada deuda, rem = saldo de hoy − fila (0 si la fila ya está pagada: ese pago ya bajó el saldo); desde el mes que viene, X al mes:
      primero min(cuota, rem) a cada una y lo demás a la de saldo más chico (bola de nieve), en cascada. 0 meses = «este mes», 1 = «en 1
      mes», n >= 2 = «en unos n meses».
  M2  (116-Q57) «Terminás todo este mes.» si y solo si toda fila deja su deuda en cero (rem <= 0,005 en todas).
  M3  escribir más nunca dice terminar después: los meses de Tu plan no suben con X (también al cruzar de «cubierto» a «reparte»).
  M4  el paso 5 dice los mismos meses que Tu plan con el monto que Armá tu plan se queda (wiz.budget), y la nota del paso 2 también.
  Control: la base fb8b3237 (sin K236) tiene que fallar M1/M2 en algún caso «cubierto» (el H1).
De la app se toma: el texto de la pantalla, monthPayments() para las filas (no cambian con K236) y wiz.step/wiz.budget para llegar y leer.
Uso: CHROME=... PRUEBAS=<w76e/pruebas> python3 -I ref236.py <app> <salida.json> [N] [semilla]   (INIT='window.__k236=false' apaga K236)
"""
import asyncio, json, math, os, random, re, sys

PR = os.environ['PRUEBAS']; sys.path.insert(0, os.path.join(PR, 'v7116'))
APP, OUT = sys.argv[1], sys.argv[2]
N = int(sys.argv[3]) if len(sys.argv) > 3 else 40
SEM = int(sys.argv[4]) if len(sys.argv) > 4 else 236
INIT = tuple(x for x in os.environ.get('INIT', '').split('||') if x)
os.environ['APPDIR'] = APP
import _c116 as C  # noqa: E402

RELOJ = '2026-11-15T10:00:00-06:00'
RX_PLAN = re.compile(r'Terminás todo (este mes|en 1 mes|en unos (\d+) meses)')
RX_P2 = re.compile(r'terminás (este mes|en 1 mes|en (\d+) meses|en unos (\d+) meses)')
RX_P5 = re.compile(r'Terminás\s+\S+\.?\s+\d{4}\s+(este mes|en 1 mes|en (\d+) meses|en unos (\d+) meses)')


def meses_de(m):
    if not m:
        return None
    if m.group(1) == 'este mes':
        return 0
    if m.group(1) == 'en 1 mes':
        return 1
    return int(next(g for g in m.groups()[1:] if g))


def escenario(rnd, i):
    nd = rnd.choice([1, 1, 2, 2, 2])
    ds, pays = [], []
    for j in range(nd):
        B = rnd.randrange(5, 400) * 1000 + rnd.choice([0, 0, rnd.randrange(1, 999)])
        Q = max(1000, round(B * rnd.uniform(.2, 1.2)))
        p = Q if rnd.random() < .2 else rnd.randrange(500, max(501, Q))
        ds.append(C.deuda(f'd{j}', f'Préstamo {j}', 'loan', float(B), float(Q), rnd.randint(1, 28), apr=0, ins=0))
        pays.append(C.pago(f'y{j}', f'd{j}', '2026-11-0%d' % rnd.randint(3, 9), float(p), interest=0, ins=0))
    sumB = sum(d['balance'] for d in ds); sumQ = sum(d['min'] for d in ds)
    mins = sum(min(d['min'], d['balance']) for d in ds)
    W = round(mins + rnd.uniform(0, 2) * sumQ)
    # v3 (1 dic 01:15Z): el pago de la bienvenida va a una deuda que ya no está en la lista (id «onb», sin deuda), como en el H1.
    # Con «Todas mis deudas» en la lista (saldo 0 o quitada), Tu plan no entra a D1 (modo «none») y no mide el caso.
    pays.insert(0, C.pago('w1', 'onb', '2026-11-02', float(W), interest=0, ins=0, pre=1))
    S0 = sumB + sum(p['total'] for p in pays[1:])
    xs = sorted({x for x in (mins, mins + 1, (mins + W) // 2, W - 1, W, W + 1, W + 500, S0, S0 + 1, S0 + W, round(S0 * 1.5)) if x >= mins})
    est = C.estado(ds, pays, budget=float(xs[0]), salary=1500000, method='snowball', planDone=True)
    return dict(i=i, est=est, W=W, mins=mins, S0=S0, xs=xs)


def modelo(filas, deudas, X):
    """filas: {id: monto de la fila este mes}; deudas: [(id, saldo, cuota)]. Devuelve los meses después de este (0 = este mes)."""
    rem = {i: max(0.0, s - filas.get(i, 0.0)) for i, s, q in deudas}
    rem0 = dict(rem)
    if all(r <= .005 for r in rem.values()):
        return 0, rem0
    cuota = {i: q for i, s, q in deudas}
    n = 0
    while any(r > .005 for r in rem.values()):
        n += 1
        if n > 600:
            return None, rem0
        disp = X
        for i in rem:
            a = min(cuota[i], rem[i]); rem[i] -= a; disp -= a
        for i in sorted([i for i in rem if rem[i] > .005], key=lambda k: rem[k]):
            a = min(disp, rem[i]); rem[i] -= a; disp -= a
            if disp <= .005:
                break
    return n, rem0


PONER = """([est,X])=>{try{closeSheet(true)}catch(_){};wiz=null;S=JSON.parse(JSON.stringify(est));S.budget=X;S.planDone=true;save(true);
 tab='debts';render(true);window.scrollTo(0,0);
 const v=((document.querySelector('#view')||{}).innerText||'').replace(/\\s+/g,' ');
 const mp=monthPayments().filter(x=>!x.d.gone).map(x=>({id:x.d.id,saldo:x.d.balance,amount:x.amount,clears:!!x.clears,paid:!!x.paid}));
 let modo=null,nA=null;try{const D=d1State(S.debts,X);modo=D.mode;nA=D.A.length}catch(_){}
 return {v,mp,modo,nA}}"""


async def tu_plan(pg, est, X):
    r = await pg.evaluate(PONER, [est, X])
    return r


async def armar(pg, est, X):
    """Armá tu plan desde el paso 2 con lo de más = X − «Tus pagos»; lee la nota del paso 2, sigue hasta el paso 5 y lee «Terminás»."""
    e = json.loads(json.dumps(est)); e['planDone'] = False
    await pg.evaluate("(est)=>{try{closeSheet(true)}catch(_){};wiz=null;S=JSON.parse(JSON.stringify(est));save(true);wizOpen()}", e)
    await C.esperar(pg, 300)
    nota2 = None; mins = None
    for _ in range(30):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if st == 5:
            break
        if st == 2 and await pg.locator('#wBudget').count():
            if nota2 is None:
                mins = await pg.evaluate("()=>{try{return wizMins(wizAll())}catch(e){return null}}")
                mas = max(0, round(X - (mins or 0)))
                await pg.fill('#wBudget', str(mas)); await C.esperar(pg, 400)
                nota2 = ((await pg.evaluate("()=>((document.querySelector('#view')||{}).innerText||'')")) or '').replace('\n', ' ')
        if st == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
            await pg.locator('.wiz [data-action=wiz-choose]').first.click(); await C.esperar(pg, 400); continue
        if st == 5:
            break
        nx = pg.locator('.wiz [data-action=wiz-next]')
        if not await nx.count():
            break
        await nx.first.click(); await C.esperar(pg, 450)
    st = await pg.evaluate("()=>wiz&&wiz.step")
    if st != 5:
        return dict(llego=False, paso=st, nota2=(nota2 or '')[:300])
    r = await pg.evaluate("()=>({b:wiz.budget,pre:document.querySelectorAll('#view [data-action=wiz-pre]').length,v:((document.querySelector('#view')||{}).innerText||'').replace(/\\s+/g,' ')})")
    return dict(llego=True, wb=r['b'], pregunta=r['pre'], v5=r['v'], nota2=nota2, mins=mins)


async def main():
    from playwright.async_api import async_playwright
    rnd = random.Random(SEM)
    casos = [escenario(rnd, i) for i in range(N)]
    # el caso H1 del spec (punto 4), siempre primero: préstamo ₡14,776 al 0 %, cuota ₡15,582, ₡15,748 en la bienvenida y ₡7,789 este mes
    ds = [C.deuda('d0', 'Préstamo 0', 'loan', 14776.0, 15582.0, 1, apr=0, ins=0)]
    ps = [C.pago('w1', 'onb', '2026-11-02', 15748.0, interest=0, ins=0, pre=1), C.pago('y0', 'd0', '2026-11-07', 7789.0, interest=0, ins=0)]
    casos.insert(0, dict(i='H1', est=C.estado(ds, ps, budget=14776.0, salary=1500000, method='snowball', planDone=True), W=15748, mins=14776,
                         S0=14776 + 7789, xs=[14776, 15748, 15749, 22564, 22565, 22566]))
    res = []; cuenta = dict(lecturas=0, M1=0, M2=0, M3=0, M4_p5=0, M4_p2=0, cubierto=0, sin_terminas=0)
    mal = dict(M1=[], M2=[], M3=[], M4_p5=[], M4_p2=[])
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        ctx, pg, errs = await C.abrir(b, casos[0]['est'], reloj=RELOJ, carpeta=APP, init=INIT, fijo=True)
        for c in casos:
            est = c['est']; deudas = [(d['id'], d['balance'], d['min']) for d in est['debts'] if not d.get('onb')]
            fila = dict(i=c['i'], W=c['W'], mins=c['mins'], S0=c['S0'], n=len(deudas), lect=[])
            prev = None
            for X in c['xs']:
                r = await tu_plan(pg, est, X)
                cuenta['lecturas'] += 1
                m = RX_PLAN.search(r['v']); na = meses_de(m)
                filas = {x['id']: (0.0 if x['paid'] else x['amount']) for x in r['mp']}   # fila pagada: ya está en el saldo (corrección del humo, 1 dic 00:58Z)
                nm, rem = modelo(filas, deudas, X)
                cub = X <= c['W']
                cuenta['cubierto'] += cub
                caso = r.get('modo') == 'covered' and r.get('nA') == 0
                cuenta['en_caso'] = cuenta.get('en_caso', 0) + caso
                cuenta['modo_' + str(r.get('modo'))] = cuenta.get('modo_' + str(r.get('modo')), 0) + 1
                L = dict(X=X, cub=cub, modo=r.get('modo'), nA=r.get('nA'), app=na, modelo=nm, filas=filas, rem={k: round(v, 2) for k, v in rem.items()}, mp=r['mp'])
                if na is None:
                    cuenta['sin_terminas'] += 1; L['sin'] = r['v'][:200]
                else:
                    if na == nm:
                        cuenta['M1'] += 1
                    else:
                        mal['M1'].append(dict(i=c['i'], X=X, cub=cub, app=na, modelo=nm, filas=filas))
                    todo = all(v <= .005 for v in rem.values())
                    if (na == 0) == todo:
                        cuenta['M2'] += 1
                    else:
                        mal['M2'].append(dict(i=c['i'], X=X, cub=cub, app=na, rem=L['rem']))
                    if prev is None or na <= prev[1]:
                        cuenta['M3'] += 1
                    else:
                        mal['M3'].append(dict(i=c['i'], X_antes=prev[0], meses_antes=prev[1], X=X, meses=na))
                    prev = (X, na)
                fila['lect'].append(L)
            # paso 2 y paso 5 con tres montos: el más chico, P (el borde de «cubierto») y P + 1
            for X in sorted({c['xs'][0], c['W'], c['W'] + 1}):
                if X < c['mins']:
                    continue
                a = await armar(pg, est, X)
                if not a.get('llego'):
                    fila.setdefault('armar', []).append(dict(X=X, **a)); continue
                rp = await tu_plan(pg, est, a['wb'])
                n_plan = meses_de(RX_PLAN.search(rp['v']))
                n5 = meses_de(RX_P5.search(a['v5'])); n2 = meses_de(RX_P2.search(a['nota2'] or ''))
                A = dict(X=X, wb=a['wb'], plan=n_plan, p5=n5, p2=n2, pregunta=a['pregunta'])
                if n5 == n_plan and n_plan is not None:
                    cuenta['M4_p5'] += 1
                else:
                    mal['M4_p5'].append(dict(i=c['i'], **A, v5=a['v5'][:240]))
                if n2 is None:
                    cuenta['p2_sin_fecha'] = cuenta.get('p2_sin_fecha', 0) + 1   # la nota del paso 2 no dice fecha (compara intereses)
                elif a['wb'] == X:                 # la nota del paso 2 habla de lo escrito; solo cuenta si no se recortó
                    if n2 == n_plan and n_plan is not None:
                        cuenta['M4_p2'] += 1
                    else:
                        mal['M4_p2'].append(dict(i=c['i'], **A, nota2=(a['nota2'] or '')[:240]))
                fila.setdefault('armar', []).append(A)
            res.append(fila)
            print(json.dumps(dict(i=c['i'], n=len(deudas), malos={k: len(v) for k, v in mal.items()}), ensure_ascii=False), flush=True)
        await ctx.close(); await b.close()
    resumen = dict(app=APP, init=INIT, N=N, semilla=SEM, cuenta=cuenta, malos={k: len(v) for k, v in mal.items()}, errores=errs[:5])
    json.dump(dict(resumen=resumen, malos=mal, casos=res), open(OUT, 'w'), ensure_ascii=False, indent=1)
    print('RESUMEN', json.dumps(resumen, ensure_ascii=False))
    for k, v in mal.items():
        for x in v[:4]:
            print('MAL', k, json.dumps(x, ensure_ascii=False)[:400])
    sys.exit(0 if not any(mal.values()) and not errs else 1)


asyncio.run(main())
