"""spec 6v8.120 (K252; Wil 1 dic 07:32:25Z, «1. Mes del día 1, sin comparar»): donde actúa 6v8.115 punto 6 (un adelanto de este mes y con
balAdv el plan no termina), «Terminás» es el mes que la app dirá el día 1 del mes que viene, y «Tus intereses» no compara.
Casos (reloj 13 nov 2026; los 535 estados son de Revisión 2, revision/2026-12-01-k252-k253/guiones/portatil/casos_h2_535.json, md5 beb9667a,
copiados en v8/k252/ con solo j, b, dic1 y estado):
  dia1        en los 535 (cada uno con su pago al mes b, y noviembre pagado), el mes de «Terminás» (planEndQ, meses de calendario) es el `dic1`
              del archivo (la app el 1 dic) y minVsPlan() da null. Antes (6v8.115 punto 6) el mes salía antes en 220 de 535 y comparaba en todos.
  pantallas   el caso de infinito de v8/k248.py (préstamo ₡10,700 al 24 %, cuota ₡20,000, pagó noviembre y adelantó ₡5,000), ₡10,914 y ₡16,013 al
              mes, por la pantalla: Tu plan «Terminás todo en 1 mes.» y en Progreso la tarjeta «Tus intereses» y su hoja sin «Con tu plan» ni
              «Solo el mínimo» ni «te ahorrás»; con ₡16,014 (el punto 6 no actúa) sí comparan, como antes (control). Sin «Infinity», «NaN» ni «undefined».
  fuera       en los mismos 535 estados con otros pagos al mes (los mínimos, más un poco, el doble, más el 10 % del saldo): donde el punto 6 no
              actúa, mes y minVsPlan iguales con y sin 6v8.120 (window.__k252d1 y window.__k252sc), en la misma página. Se exige al menos 100 pares.
  h3          el caso H3 de Revisión 2 (dos adelantos: el préstamo y una compra a cuotas que adelanta diciembre), ₡20,914 y ₡24,000: el mes es el
              mismo antes y después del adelanto de la compra (regla 9 de 6bo.7; 6v8.120 punto 5).
  dia1_real   en 40 de los 535 y en H3: la app el 13 nov dice el mismo mes que la app con el reloj en el 1 dic (6v8.120 punto 2), y el 1 dic
              la app compara «Tus intereses» como antes de 6v8.120 (no actúa ese día).
Mutantes: K252D1=0 (window.__k252d1 = false) hace fallar dia1, h3 y dia1_real; K252SC=0 (window.__k252sc = false) hace fallar dia1 y pantallas.
Con la punta c6617431 (app 5526e7fe, sin el código) fallan dia1, pantallas, h3 y dia1_real.
Uso (desde pruebas/): CHROME=… python3 v8/k252.py (APPDIR=carpeta de la app; SOLO=dia1|pantallas|fuera|h3|dia1_real). Usa assert; solo Chromium;
no comprobado en iPhone.
"""
import asyncio, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__)); PR = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(PR, 'v7116'))
import _c116 as C  # noqa: E402

APP = os.environ.get('APPDIR') or os.path.join(os.path.dirname(PR), 'app')
CASOS = json.load(open(os.path.join(AQUI, 'k252', 'casos_h2_535.json'), encoding='utf-8'))
INIT = ()
if os.environ.get('K252D1') == '0': INIT += ('window.__k252d1=false',)
if os.environ.get('K252SC') == '0': INIT += ('window.__k252sc=false',)
SOLO = os.environ.get('SOLO', '')
R13 = '2026-11-13T10:00:00-06:00'; R1 = '2026-12-01T10:00:00-06:00'
MALO = re.compile(r'Infinity|NaN|undefined')

# lo que dice «Terminás» como AAAA-MM (meses de calendario de calN desde el mes de hoy) y lo que da minVsPlan, para el pago al mes b
JS = r"""([e,bs])=>{const fin=(q)=>{if(!q||!Number.isFinite(q.m))return null;const n=calN(q.m,q.sh||0);const [y,mm]=localISO().slice(0,7).split('-').map(Number);const t=y*12+mm-1+n;return Math.floor(t/12)+'-'+String(t%12+1).padStart(2,'0')};
S=JSON.parse(JSON.stringify(e));const mt=S.method||'snowball';
const live=S.debts.filter(d=>!d.gone&&d.balance>.005),mh=live.reduce((t,d)=>t+dueMin(d),0),sb=live.reduce((t,d)=>t+d.balance,0);
const lista=bs||[...new Set([mh,mh+1000,2*mh,mh+.1*sb].map(x=>Math.round(x*100)/100))].filter(x=>x>0);
const uno=(b)=>{S.budget=b;const P=simulate(S.debts,b,mt);if(!P.ok)return{b,sim:false};const mp=monthPayments(S.debts,b,mt);
 const k=window.__k248h;window.__k248h=false;let o;try{o=planEndQ(S.debts,b,mt,P,mp)}finally{window.__k248h=k}
 const q=planEndQ(S.debts,b,mt,P,mp);let mv;try{const v=minVsPlan();mv=v?(v.never&&v.never.length?'never':Math.round(v.A)+'/'+Math.round(v.B)):null}catch(x){mv='error: '+x.message}
 return{b,sim:true,p6:!Number.isFinite(o.m)&&Number.isFinite(q.m),m:fin(q),mv}};
const out=lista.map(b=>{const r=uno(b);const k1=window.__k252d1,k2=window.__k252sc;window.__k252d1=false;window.__k252sc=false;let a;try{a=uno(b)}finally{window.__k252d1=k1;window.__k252sc=k2}r.antes=a;return r});
S.budget=e.budget;return out}"""


def h3(despues):
    A = C.deuda('p', 'Préstamo', 'loan', 10700.0, 20000.0, 15, apr=24)
    B = C.deuda('c', 'Compra', 'cuotas', 20000.0 if despues else 30000.0, 10000.0, 20, apr=0)
    ps = [C.pago('n1', 'p', '2026-11-02', 20000.0, interest=700.0), C.pago('a1', 'p', '2026-11-09', 5000.0, interest=0, mes='2026-12'),
          C.pago('c1', 'c', '2026-11-05', 10000.0)]
    if despues: ps.append(C.pago('c2', 'c', '2026-11-13', 10000.0, mes='2026-12'))
    e = C.estado([A, B], ps, budget=20914, salary=900000, essentials=300000); e['startAt'] = '2026-10-01'
    return e


def inf_est(bud):   # el de v8/k248.py (caso infinito), con planDone
    ds = [C.deuda('p', 'Préstamo', 'loan', 10700.0, 20000.0, 15, apr=24)]
    ps = [C.pago('n1', 'p', '2026-11-02', 20000.0, interest=700.0), C.pago('a1', 'p', '2026-11-09', 5000.0, interest=0, mes='2026-12')]
    e = C.estado(ds, ps, budget=bud, salary=900000, essentials=300000, lang='es'); e['startAt'] = '2026-10-01'; e['planDone'] = True
    return e


async def pagina(b, reloj=R13):
    return await C.abrir(b, CASOS[0]['estado'], reloj=reloj, carpeta=APP, fijo=True, init=INIT)


async def dia1(b):
    ctx, pg, errs = await pagina(b); igual = nulo = 0; malos = []
    for c in CASOS:
        r = (await pg.evaluate(JS, [c['estado'] | {'budget': c['b']}, [c['b']]]))[0]
        if not r['sim'] or not r['p6']: malos.append((c['j'], 'el punto 6 no actúa', r)); continue
        igual += r['m'] == c['dic1']; nulo += r['mv'] is None
        if r['m'] != c['dic1'] or r['mv'] is not None: malos.append((c['j'], c['dic1'], r['m'], r['mv']))
    assert not errs, errs[:3]
    await ctx.close()
    print(f'dia1: mes del 1 dic {igual} de {len(CASOS)}; «Tus intereses» no compara {nulo} de {len(CASOS)}', flush=True)
    for x in malos[:5]: print('MAL', json.dumps(x, ensure_ascii=False))
    assert not malos, f'{len(malos)} distintos'


INT = r"""()=>{const V=minVsPlan();return {V:V?{A:V.A,B:V.B}:null,card:((document.getElementById('intCard')||{}).innerText||'').replace(/\s+/g,' ')}}"""


async def pantallas(b):
    malos = []
    for bud, compara in ((10914, False), (16013, False), (16014, True)):
        ctx, pg, errs = await C.abrir(b, inf_est(bud), reloj=R13, lang='es', carpeta=APP, fijo=True, init=INIT, W=440, H=956)
        await C.ir(pg, 'debts'); await C.esperar(pg, 500)
        v = (await pg.evaluate("()=>((document.querySelector('#view')||{}).innerText||'').replace(/\\s+/g,' ')"))
        tp = re.search(r'Terminás todo en[^.]*\.', v); tp = tp.group(0) if tp else v[:100]
        await C.ir(pg, 'progress'); await C.esperar(pg, 500)
        r = await pg.evaluate(INT); hoja = ''
        loc = pg.locator('#intCard [data-action], #intCard button, #intCard .door')
        if await loc.count():
            await loc.last.scroll_into_view_if_needed(); await loc.last.click(); await C.esperar(pg, 600)
            hoja = (await pg.evaluate("()=>(document.getElementById('sheet')||{}).innerText||''")).replace('\n', ' | ')
        print(f'pantallas ₡{bud}: Tu plan «{tp}» · minVsPlan {r["V"]} · tarjeta «{r["card"][:120]}» · hoja «{hoja[:300]}»', flush=True)
        hay = bool(r['V']) or 'Con tu plan' in r['card'] or 'Con tu plan' in hoja or 'Solo el mínimo' in hoja or 'te ahorrás' in r['card']
        if hay != compara: malos.append((bud, 'compara' if hay else 'no compara', r['V'], r['card'][:100], hoja[:160]))
        if not compara and tp != 'Terminás todo en 1 mes.': malos.append((bud, 'Tu plan', tp))
        for x in (v, r['card'], hoja):
            if MALO.search(x): malos.append((bud, 'Infinity/NaN', MALO.search(x).group(0)))
        assert not errs, errs[:3]
        await ctx.close()
    assert not malos, malos
    print('pantallas: 3 de 3 (₡10,914 y ₡16,013 sin comparar; ₡16,014 compara como antes)')


async def fuera(b):
    ctx, pg, errs = await pagina(b); pares = 0; malos = []
    for c in CASOS:
        for r in await pg.evaluate(JS, [c['estado'], None]):
            if not r['sim'] or r['p6'] or r['antes']['p6']: continue
            pares += 1
            if (r['m'], r['mv']) != (r['antes']['m'], r['antes']['mv']): malos.append((c['j'], r))
    assert not errs, errs[:3]
    await ctx.close()
    print(f'fuera: {pares - len(malos)} de {pares} pares sin el punto 6 iguales con y sin 6v8.120', flush=True)
    for x in malos[:5]: print('MAL', json.dumps(x, ensure_ascii=False))
    assert pares >= 100, f'solo {pares} pares'
    assert not malos, f'{len(malos)} distintos'


async def h3_caso(b):
    ctx, pg, errs = await pagina(b); malos = []
    for bud in (20914, 24000):
        a = (await pg.evaluate(JS, [h3(False), [bud]]))[0]; d = (await pg.evaluate(JS, [h3(True), [bud]]))[0]
        print(f'h3 ₡{bud}: antes del adelanto {a["m"]} · después {d["m"]} · (sin 6v8.120: {a["antes"]["m"]} y {d["antes"]["m"]})', flush=True)
        if not a['m'] or a['m'] != d['m']: malos.append((bud, a['m'], d['m']))
    assert not errs, errs[:3]
    await ctx.close()
    assert not malos, malos
    print('h3: 2 de 2 (el adelanto de la compra no mueve «Terminás»)')


async def dia1_real(b):
    est = [(c['estado'] | {'budget': c['b']}, c['b']) for c in CASOS[::13][:40]] + [(h3(False), 20914), (h3(True), 20914)]
    ctx, pg, errs = await pagina(b); hoy = []
    for e, bb in est: hoy.append((await pg.evaluate(JS, [e, [bb]]))[0])
    await pg.clock.set_fixed_time(R1); malos = []; n = 0
    for (e, bb), h in zip(est, hoy):
        d = (await pg.evaluate(JS, [e, [bb]]))[0]; n += 1
        if h['m'] != d['m']: malos.append((bb, 'mes', h['m'], d['m']))
        if (d['m'], d['mv']) != (d['antes']['m'], d['antes']['mv']): malos.append((bb, 'el 1 dic cambió', d))
    assert not errs, errs[:3]
    await ctx.close()
    print(f'dia1_real: {n - len(malos)} de {n} (el 13 nov el mismo mes que el 1 dic; el 1 dic como antes)', flush=True)
    for x in malos[:5]: print('MAL', json.dumps(x, ensure_ascii=False))
    assert not malos, f'{len(malos)} distintos'


async def main():
    from playwright.async_api import async_playwright
    casos = [('dia1', dia1), ('pantallas', pantallas), ('fuera', fuera), ('h3', h3_caso), ('dia1_real', dia1_real)]
    if SOLO: casos = [c for c in casos if c[0] in SOLO.split(',')]
    fallas = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for nom, fn in casos:
            try: await fn(b); print(f'{nom}: PASA', flush=True)
            except AssertionError as x: fallas.append(nom); print(f'{nom}: FALLA {str(x)[:300]}', flush=True)
        await b.close()
    print(f'k252: {len(casos) - len(fallas)} de {len(casos)} casos' + (f' · fallan {", ".join(fallas)}' if fallas else ''))
    assert not fallas, fallas

asyncio.run(main())
