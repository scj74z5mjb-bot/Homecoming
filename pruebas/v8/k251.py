"""v8 · spec 6v8.118 (K251; m3 del informe de K242, medido por la Revisión de siempre, revision/2026-12-01-k251/INFORME.md; cruce de Tablero,
tablero/2026-12-01-k251-lo-de-mas-votos.md: error cubierto, sin tarjeta): con un pago de la bienvenida asignado, deudas quitadas con pagos
de este mes y more0 (8e.3 H3), «Lo de más va a» (moreTo) y «Va a» (targetDebt) nombran la deuda que el plan de «Terminás» ataca desde el mes 2
(F6 A, 8e.1 H1 regla B, 6bv.2).
Estados: los del generador de v8/k251/sonda_k251.py (semilla 251, reloj 13 nov 2026), copiados de la Revisión en v8/k251/estados_k251.json.
  cuatro       133, 179, 183 y 232: targetDebt, moreTo y la lista del mes 2 del plan de «Terminás» (planEndQ) nombran D2, D1, D1 y D2;
               en pantalla ¿Y si…? «Va a», «Me cayó plata extra» «Te sugiero», «¿Por qué este orden?» y el paso 5 «Empezás por» la misma;
               «Terminás» y los intereses del plan iguales con __k251=false. Con la punta 1afc4474 los cuatro dicen D0.
  barrido      N estados del mismo generador (N=300 por defecto): con y sin __k251, en la misma página, solo cambian targetDebt y moreTo,
               y solo en 133, 179, 183 y 232; «Terminás», los intereses, la base y las filas, iguales en todos.
  sin_asignar  control: el 133 con el pago de la bienvenida sin respuesta (sin `to`): igual con y sin __k251.
Mutante: K251=0 (window.__k251 = false al cargar) hace fallar cuatro. Uso (desde pruebas/): CHROME=… python3 v8/k251.py (APPDIR=copia;
SOLO=cuatro; N=40 para un barrido corto). Usa assert; solo Chromium; no comprobado en iPhone.
"""
import json, os, random, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7116'))
import _c116 as C  # noqa: E402

RELOJ = '2026-11-13T10:00:00-06:00'; YM = '2026-11'
INIT = ('window.__k251=false',) if os.environ.get('K251') == '0' else ()
ESTADOS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'k251', 'estados_k251.json'), encoding='utf-8'))
ESPERA = {'133': 'D2', '179': 'D1', '183': 'D1', '232': 'D2'}   # la Revisión, sondas/barrido-300-parche2.json y ver2.json
N = int(os.environ.get('N', '300'))

LEER = """()=>{const ds=S.debts,b=S.budget,m=S.method,g=goneSum(ds,b),E=f5Base(ds,b,m,g),nm=i=>ds[i]&&liveName(ds[i])?ds[i].name:null;
 const R=plan();if(!R||!R.ok)return {sinplan:1};const mp=monthPayments(),P=planEndQ(ds,b,m,R,mp);
 const m0=more0(E,b,g),tg=targetDebt(),mt=moreTo(ds,b,m).map(i=>ds[i].name);
 let pl=null;if(P&&P.q&&P.R&&P.R.hits){for(const L of (m0?P.R.hits.slice(1):P.R.hits)){const x=L.map(nm).filter(Boolean);if(x.length){pl=x;break;}}}
 return {q:!!(P&&P.q),more0:m0,tg:tg?tg.name:null,mt,plan:pl,meses:P&&[P.m,P.sh],int:P&&P.R?Math.round(P.R.interest*100):null,
  base:E.map(d=>Math.round(d.balance*100)),filas:mp.map(x=>[x.d.id,Math.round((x.paid?x.paidTotal:x.amount)*100),!!x.paid])}}"""
SIN = "()=>{const k=window.__k251;window.__k251=false;try{return (%s)()}finally{window.__k251=k}}" % LEER
TXT = "()=>{const s=document.querySelector('.sheet.open')||document.querySelector('.wiz');return s?(s.innerText||'').replace(/\\s+/g,' '):''}"


def gen(rng):  # copiado de v8/k251/sonda_k251.py (235c5466), sin cambios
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


async def pantallas(pg):
    """Lo que se ve (como sondas/ver2.py de la Revisión): ¿Y si…?, «Me cayó plata extra», «¿Por qué este orden?» y el paso 5."""
    r = {}
    for nom, fn in (('ysi', "shWhatIf('extra')"), ('extra', 'shExtra()'), ('why', 'shWhy()')):
        await pg.evaluate(f"()=>{{try{{closeSheet(true)}}catch(_){{}};{fn}}}"); await C.esperar(pg, 400); r[nom] = await pg.evaluate(TXT)
    r['ysi'] = (re.search(r'Va a [^.]*\.', r['ysi']) or [None])[0]
    r['extra'] = (re.search(r'Te sugiero [^:]*', r['extra']) or [None])[0]
    r['why'] = (re.search(r'Empezás por \S+', r['why']) or [None])[0]
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){};wiz=null;wizOpen()}"); await C.esperar(pg, 400)
    for _ in range(8):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if st is None or st >= 5:
            break
        bt = pg.locator('.wiz [data-action=wiz-next]').first
        if not await bt.count():
            m = await pg.evaluate('()=>S.method'); bt = pg.locator(f'.wiz [data-action=wiz-choose][data-m={m}]').first
        await bt.click(); await C.esperar(pg, 500)
    r['paso5'] = (re.search(r'Empezás por \S+', await pg.evaluate(TXT)) or [None])[0] if await pg.evaluate("()=>wiz&&wiz.step") == 5 else 'no llegó'
    return r


async def cuatro(b):
    R = {'errores': []}
    for k, quien in ESPERA.items():
        ctx, pg, errs = await C.abrir(b, ESTADOS[k], reloj=RELOJ, fijo=True, init=INIT)
        con = await pg.evaluate(LEER); sin = await pg.evaluate(SIN)
        v = await pantallas(pg)
        R[k] = {'con': {x: con.get(x) for x in ('more0', 'tg', 'mt', 'plan', 'meses')}, 'sin_k251': {x: sin.get(x) for x in ('tg', 'mt')}, 'pantallas': v}
        C.ok(R, f'{k}_va_a_{quien}', con.get('more0') is True and con.get('tg') == quien and (con.get('mt') or [None])[0] == quien and con.get('plan') == con.get('mt'), R[k]['con'])
        C.ok(R, f'{k}_pantallas_{quien}', v['ysi'] == f'Va a {quien}.' and v['extra'] == f'Te sugiero {quien}' and v['why'] == f'Empezás por {quien}' and v['paso5'] == f'Empezás por {quien}', v)
        C.ok(R, f'{k}_terminas_e_intereses_iguales', con.get('meses') == sin.get('meses') and con.get('int') == sin.get('int') and con.get('filas') == sin.get('filas'), [con.get('meses'), sin.get('meses')])
        R['errores'] += errs[:3]; await ctx.close()
    return R


async def barrido(b):
    R = {'errores': []}; rng = random.Random(251); cambian = {}; mal = []
    ctx, pg, errs = await C.abrir(b, C.estado([], []), reloj=RELOJ, fijo=True, init=INIT)
    for i in range(N):
        est = gen(rng)
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [C.KEY, json.dumps(est, ensure_ascii=False)])
        await pg.reload(); await pg.wait_for_function("()=>typeof S==='object'&&S&&S.debts"); await pg.wait_for_timeout(150)
        con = await pg.evaluate(LEER); sin = await pg.evaluate(SIN)
        dif = sorted(x for x in set(con) | set(sin) if con.get(x) != sin.get(x))
        if dif:
            cambian[str(i)] = dif
            if str(i) not in ESPERA or set(dif) - {'tg', 'mt'}:
                mal.append([i, dif, con, sin])
    await ctx.close()
    R['info_cambian'] = cambian; R['info_mal'] = mal[:5]
    C.ok(R, 'solo_cambian_esos_y_solo_va_a', not mal, len(mal))
    if N >= 233:
        C.ok(R, 'cambian_los_cuatro', sorted(cambian, key=int) == sorted(ESPERA, key=int), sorted(cambian, key=int))
    R['errores'] += errs[:3]
    return R


async def sin_asignar(b):
    R = {}
    e = json.loads(json.dumps(ESTADOS['133']))
    for p in e['payments']:
        p.pop('to', None)
    ctx, pg, errs = await C.abrir(b, e, reloj=RELOJ, fijo=True, init=INIT)
    con = await pg.evaluate(LEER); sin = await pg.evaluate(SIN)
    R['info'] = {'con': {x: con.get(x) for x in ('tg', 'mt', 'meses')}, 'sin': {x: sin.get(x) for x in ('tg', 'mt', 'meses')}}
    C.ok(R, 'control_igual_sin_k251', con == sin and not con.get('sinplan'), R['info'])
    R['errores'] = errs[:3]; await ctx.close()
    return R


if __name__ == '__main__':
    C.correr([('cuatro', cuatro), ('barrido', barrido), ('sin_asignar', sin_asignar)], 'k251')
