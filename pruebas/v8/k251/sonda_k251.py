"""K251 (m3 del informe de K242, Revisión de siempre): f5Base reparte la parte de cada deuda con bud1 (con lo de las deudas quitadas, al menos los
mínimos) y monthPayments0 con el pago al mes menos lo de las quitadas. ¿K242 (6v8.114) actúa en uno y no en el otro, y eso cambia una cifra que se ve?

Estados al azar (semilla), como el generador de arnes242.py de Revisión, más: un pago de este mes a una deuda quitada (M2: el azar de K242 no lo
tenía), pago al mes cerca de los mínimos (lo que separa bud1 de «pago − quitadas»), y a veces dos deudas con respuesta posible. En cada estado:
  fix_f5  las deudas a las que K242 les fija la parte en f5Base (sp.k242 no nulo)
  fix_mp  las mismas en monthPayments0
  distinto  fix_f5 ≠ fix_mp (solo deudas que están en las dos)
En los estados «distinto» se mira la pantalla (Hoy, Deudas, Tu plata, Progreso y la hoja de «Cuánto va a cada deuda») con la app tal cual y con
f5Base usando para K242 el mismo pago que las filas (max(0, pago − quitadas)); si algo cambia, se anota el texto distinto.
Control: con window.__k242=false, «distinto» no puede salir (sin K242 no hay fijas).
Uso (desde pruebas/): CHROME=… APPDIR=<carpeta app> N=300 SEMILLA=251 python3 v8/k251/sonda_k251.py   (SALIDA=archivo.json)
No usa assert: imprime la cuenta; sale 1 si hay alguna cifra distinta en pantalla.
"""
import asyncio, json, os, random, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'v7116'))
import _c116 as C  # noqa: E402

N = int(os.environ.get('N', '300')); SEM = int(os.environ.get('SEMILLA', '251')); APP = os.environ.get('APPDIR')
RELOJ = '2026-11-13T10:00:00-06:00'; YM = '2026-11'

PATCH = r"""()=>{if(window.__k251p)return;window.__k251p=1;
 const f=f5Base.toString().replace('return B.map(','window.__f5sp=sp;return B.map(');
 const g=f.replace('k242Split(B,bud1(B,budget,g),','k242Split(B,window.__k251mismo?Math.max(0,Math.round(budget)-g):bud1(B,budget,g),');
 const m=monthPayments0.toString().replace('const rows=idx.map(','window.__mpsp={sp,idx};const rows=idx.map(');
 if(g===f5Base.toString()||m===monthPayments0.toString())throw new Error('parche no aplicó');
 window.f5Base=eval('('+g+')');window.monthPayments0=eval('('+m+')');}"""
FIX = r"""()=>{const g=goneSum(S.debts,S.budget);window.__f5sp=null;window.__mpsp=null;f5Base(S.debts,S.budget,S.method,g);const a=window.__f5sp;monthPayments0();const b=window.__mpsp;
 const ff=a&&a.k242?S.debts.map((d,i)=>a.k242[i]!=null?d.id:null).filter(x=>x):[];
 const fm=b&&b.sp&&b.sp.k242?b.idx.map((i,k)=>b.sp.k242[k]!=null?S.debts[i].id:null).filter(x=>x):[];
 const ambas=new Set(b&&b.idx?b.idx.map(i=>S.debts[i].id):[]);
 return {g,mode:d1State(S.debts,S.budget).mode,ff:ff.filter(x=>ambas.has(x)),fm,bud1:bud1(monthBase(S.debts),S.budget,g),filas:Math.max(0,Math.round(S.budget)-g)}}"""
TABS = ('today', 'debts', 'savings', 'progress')


def gen(rng):
    n = rng.randint(2, 3); ds = []
    for j in range(n):
        ty = rng.choice(['card', 'loan', 'cuotas']) if j else rng.choice(['card', 'loan'])
        bal = rng.randint(80, 1500) * 1000
        if ty == 'cuotas':
            cu = rng.randint(5, 60) * 1000; ds.append(dict(id=f'd{j}', name=f'D{j}', type=ty, balance=cu * rng.randint(1, 12), apr=0, min=cu, due=rng.randint(1, 28), ins=0))
        else:
            apr = rng.choice([0, 12, 24, 36, 36.48]); ins = rng.choice([0, 0, rng.randint(5, 15) * 1000]) if ty == 'loan' else 0
            mn = round(max(ins + 3000, bal * rng.uniform(.03, .07)))
            ds.append(dict(id=f'd{j}', name=f'D{j}', type=ty, balance=bal, apr=apr, min=mn, due=rng.randint(1, 28), ins=ins))
    A = [d for d in ds if d['type'] != 'cuotas']; to = rng.choice(A)['id']
    mins = sum(d['min'] for d in ds)
    q = rng.randint(5, 80) * 1000  # lo pagado este mes a una deuda que se quitó
    budget = max(1000, mins + rng.choice([-q, -q // 2, 0, 5000, q // 2, q, q + 20000]))
    P = round(budget * rng.choice([.1, .3, .5, .8, 1.0, 1.4]))
    pays = [dict(id='q1', debt='quitada', name='Vieja', date=YM + '-04', total=q, interest=0, ins=0),
            dict(id='g1', debt='gone', date=YM + '-02', total=P, interest=0, ins=0, pre=1, to=to)]
    return C.estado(ds, pays, budget=budget, method=rng.choice(['snowball', 'avalanche']), salary=900000)


async def pantalla(pg):
    out = {}
    for tb in TABS:
        await C.ir(pg, tb)
        out[tb] = await pg.evaluate("()=>((document.getElementById('view')||{}).innerText||'').replace(/\\s+/g,' ')")
    out['mes'] = await pg.evaluate("()=>{try{shMonth()}catch(e){return 'err'};const t=((document.querySelector('.sheet.open,.sheet')||{}).innerText||'').replace(/\\s+/g,' ');try{closeSheet(true)}catch(e){};return t}")
    return out


async def main():
    from playwright.async_api import async_playwright
    rng = random.Random(SEM); cuenta = dict(estados=0, con_fijas=0, distinto=0, pantalla_distinta=0, control_distinto=0); malos = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        ctx, pg, errs = await C.abrir(b, C.estado([], []), reloj=RELOJ, carpeta=APP, fijo=True)
        for i in range(N):
            est = gen(rng)
            await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [C.KEY, json.dumps(est, ensure_ascii=False)])
            await pg.reload(); await pg.wait_for_timeout(250)
            await pg.evaluate(PATCH)
            r = await pg.evaluate(FIX); cuenta['estados'] += 1
            await pg.evaluate("()=>{window.__k242=false}"); r0 = await pg.evaluate(FIX); await pg.evaluate("()=>{window.__k242=undefined}")
            if sorted(r0['ff']) != sorted(r0['fm']) or r0['ff']:
                cuenta['control_distinto'] += 1
            if r['ff'] or r['fm']:
                cuenta['con_fijas'] += 1
            if sorted(r['ff']) != sorted(r['fm']):
                cuenta['distinto'] += 1
                a = await pantalla(pg)
                await pg.evaluate("()=>{window.__k251mismo=1}"); bb = await pantalla(pg); await pg.evaluate("()=>{window.__k251mismo=0}")
                dif = {k: (a[k][:300], bb[k][:300]) for k in a if a[k] != bb[k]}
                if dif:
                    cuenta['pantalla_distinta'] += 1
                malos.append(dict(i=i, r=r, pantalla=dif, est=est))
        await ctx.close(); await b.close()
    print('K251', json.dumps(dict(app=APP, **cuenta), ensure_ascii=False))
    for x in malos[:5]:
        print('DISTINTO', json.dumps({k: x[k] for k in ('i', 'r')}, ensure_ascii=False)[:500])
        for k, v in x['pantalla'].items():
            print('  pantalla', k, '| tal cual:', v[0][:220], '| mismo pago:', v[1][:220])
    if errs:
        print('errores', errs[:3])
    if os.environ.get('SALIDA'):
        json.dump(dict(cuenta=cuenta, malos=malos, errores=errs[:5]), open(os.environ['SALIDA'], 'w'), ensure_ascii=False, indent=1)
    sys.exit(1 if cuenta['pantalla_distinta'] else 0)

asyncio.run(main())
