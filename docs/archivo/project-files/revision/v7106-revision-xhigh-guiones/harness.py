"""Revisión v7.106 · armazón: abre la app con reloj fijo (2026-11-06 12:00 CR), pone S, anota pagos de este mes con la lógica de «Ya pagué»
y compara minVsPlan()/yearInt() con una cuenta propia (mathcheck.sim para el plan desde F; solo_minimo_una de la referencia para el mínimo)."""
import asyncio, json, math, os, random, sys
sys.path.insert(0, '/tmp/claude-0/w7106/pruebas')
os.environ.setdefault('OUT', '')
import v7101test as T
import v7106intereses_ref as REF
from playwright.async_api import async_playwright

HTML = os.environ.get('HTML', '/tmp/claude-0/w7106/app/index.html')
CHROME = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
RELOJ = os.environ.get('RELOJ', '2026-11-06T12:00:00-06:00')
KEY = 'homecoming.v7.proto'
cents, due_min, sim = REF.cents, REF.due_min, REF.sim

JS_HELP = r"""
window.__set=(o)=>{const s=sample();Object.assign(s,{lang:'es',onboarded:true,nameAsked:true,planDone:true,toured:true,tips:{today:true,debts:true,money:true,savings:true,progress:true}},o);
  S=cleanNudge(restIn(normPlan(cleanPays(JSON.parse(JSON.stringify(s))))));return true;};
window.__pay=(id,tot,date,kind)=>{const d=S.debts.find(x=>x.id===id);if(!d)return 'nod';
  if(kind==='extra'){const k=Math.min(tot,d.balance);if(!(k>.005))return 'zero';const c0=cents(Math.max(0,d.balance-k)),cz=c0>0&&c0<DEUDA_EN_CERO;S.payments.push({id:uid(),debt:id,date,total:cents(k),interest:0,ins:0,extra:true,...(cz?{cero:c0}:{})});d.balance=cz?0:c0;return 'ok';}
  const ym=date.slice(0,7),ins=Math.min(insLeft(d,ym),tot),r=payInt(d,tot,ins,ym),i=r.field,pr=tot-i-ins;if(pr<0||tot<=0)return 'neg';
  const k=Math.min(pr,d.balance),rec={id:uid(),debt:id,date,total:tot,interest:cents(i+pr-k),ins},nb0=cents(Math.max(0,d.balance-k)),nb=nb0<DEUDA_EN_CERO?0:nb0;if(nb0>0&&nb0<DEUDA_EN_CERO)rec.cero=nb0;
  if(kind==='all'){const st=monthBase([d])[0],x=monthPayments().find(r=>r.d.id===id&&!r.d.gone),pn=Math.round(((x&&x.part)||0)+tot);if(pn>=dueMin(st))rec.all=1;}S.payments.push(rec);d.balance=nb;return 'ok';};
window.__part=(id)=>{const x=monthPayments().find(r=>r.d.id===id&&!r.d.gone);return x?{amount:x.amount,part:x.part||0,paid:!!x.paid,plan:x.plan}:null;};
window.__calc=()=>{const P=plan(),mp=monthPayments(),Q=P.ok?planEndQ(S.debts,S.budget,S.method,P,mp):null,V=minVsPlan(),Y=yearInt();
  const strip=d=>({id:d.id,name:d.name,type:d.type||null,onb:d.onb===true,balance:d.balance,apr:+d.apr||0,min:+d.min||0,ins:+d.ins||0,xc:d.xc||0});
  return {P:{ok:P.ok,months:P.months===Infinity?null:P.months,interest:P.interest,short:!!P.short},
    Q:Q?{q:Q.q,m:Q.m,sh:Q.sh,R:{ok:Q.R.ok,months:Q.R.months===Infinity?null:Q.R.months,interest:Q.R.interest},F:Q.F||null,E:(Q.q?Q.E:S.debts).map(strip)}:null,
    V,Y:{c:Y.c,T:Y.T,n:Y.n,y:Y.y,rows:Y.rows},ds:S.debts.map(strip),budget:S.budget,method:S.method,D1:d1State(S.debts,S.budget).mode,
    mins:S.debts.map(d=>dueMin(d))};};
"""


def mk_debt(rnd, j):
    ty = rnd.choice(['card', 'card', 'loan', 'loan', 'cuotas'])
    if ty == 'cuotas':
        q = rnd.randint(5, 60) * 1000 + rnd.choice([0, 0, 0, .4, .5])
        bal = q * rnd.randint(1, 24) + rnd.choice([0, 0, 0, 1, 777.25])
        return {'id': f'd{j}', 'onb': False, 'name': f'Cuotas{j}', 'type': 'cuotas', 'balance': bal, 'apr': 0, 'min': q, 'due': rnd.randint(1, 28), 'ins': 0}
    b = rnd.randint(20, 3000) * 1000 + rnd.choice([0, 0, .75, 123.45])
    apr = rnd.choice([0, 12, 18, 24, 30, 36.48, 45, round(rnd.uniform(1, 45), 2)])
    ins = rnd.choice([0, 0, 1500, 3200.25, 18000]) if ty == 'loan' else 0
    mn = max(ins + 1000, round(b * rnd.choice([.02, .03, .05, .05, .1]), -2) + rnd.choice([0, 0, 0, .01, .45, .99]))
    if rnd.random() < .12:
        b = rnd.randint(2, 9) * 1000 + rnd.choice([0, .5]); mn = max(mn, b + ins + 500)
    d = {'id': f'd{j}', 'onb': False, 'name': f'Deuda{j}', 'type': ty, 'balance': b, 'apr': apr, 'min': mn, 'due': rnd.randint(1, 28), 'ins': ins}
    if rnd.random() < .08:
        d['aprUnknown'] = True
    return d


def gen(rnd):
    n = rnd.randint(1, 5)
    ds = [mk_debt(rnd, j) for j in range(n)]
    if rnd.random() < .08:   # la deuda de la bienvenida que se quedó
        ds.append({'id': 'onb1', 'onb': True, 'name': 'Faltan de anotar', 'type': 'loan', 'balance': rnd.randint(50, 900) * 1000, 'apr': 20, 'aprAssumed': True,
                   'min': rnd.randint(5, 40) * 1000, 'due': 15, 'ins': 0})
    mins = sum(due_min(dict(d, ins=d.get('ins', 0))) for d in ds)
    bud = mins + rnd.choice([0, 0, 1, 1000, 15000.5, 60000, 250000, -1000])
    pays = []
    k = 0
    # pagos de meses pasados de este año, de 2025 y uno con fecha después de hoy
    for d in ds:
        for mo in range(1, 11):
            if rnd.random() < .3:
                k += 1
                pays.append({'id': f'h{k}', 'debt': d['id'], 'date': f'2026-{mo:02d}-{rnd.randint(1, 28):02d}', 'total': d['min'],
                             'interest': rnd.choice([0, round(d['balance'] * d['apr'] / 1200), round(d['balance'] * d['apr'] / 1200, 2)]), 'ins': d.get('ins', 0)})
    if rnd.random() < .5:
        k += 1; pays.append({'id': f'h{k}', 'debt': 'gone1', 'date': '2026-03-03', 'total': 20000, 'interest': 4567.89, 'ins': 0, 'name': 'Tarjeta vieja'})
    if rnd.random() < .3:
        k += 1; pays.append({'id': f'h{k}', 'debt': ds[0]['id'], 'date': '2025-12-20', 'total': 10000, 'interest': 3333, 'ins': 0})
    if rnd.random() < .3:
        k += 1; pays.append({'id': f'h{k}', 'debt': ds[0]['id'], 'date': '2026-11-20', 'total': 10000, 'interest': 2222, 'ins': 0})
    # lo de este mes (se anota en la página, en orden)
    acts = []
    for d in ds:
        r = rnd.random()
        if r < .25: acts.append((d['id'], 'full'))
        elif r < .35: acts.append((d['id'], 'half'))
        elif r < .42: acts.append((d['id'], 'over'))
        elif r < .48: acts.append((d['id'], 'halfall'))
        if rnd.random() < .12: acts.append((d['id'], 'extra'))
    gone_now = rnd.random() < .1
    if gone_now:
        pays.append({'id': 'g1', 'debt': 'gone2', 'date': '2026-11-02', 'total': 15000, 'interest': 1500, 'ins': 0, 'name': 'Quitada este mes'})
    rnd.shuffle(acts)
    return {'debts': ds, 'budget': bud, 'method': rnd.choice(['snowball', 'avalanche']), 'payments': pays}, acts


def py_check(R):
    """Cuenta propia: devuelve (A, B, mA, mB, never) esperados, o None si no hay comparación."""
    Q, V = R['Q'], R['V']
    bud, met = R['budget'], R['method']
    if not any(d['balance'] > .005 for d in R['ds']):
        return {'null': True, 'why': 'sin saldo'}
    if not R['P']['ok']:
        return {'null': True, 'why': 'plan no ok'}
    F = Q['F'] if Q['q'] else None
    E = Q['E']
    if F:
        after = [dict(d, balance=cents(max(0, F['bal'][i])), xc=0) for i, d in enumerate(E)]
        ok, n, I, *_ = sim(after, bud, met)
        planI = cents(F['int'] + (I or 0)); planM = 1 + (n or 0)
    else:
        after = [dict(d, xc=0) for d in E]
        ok, n, I, *_ = sim(after, bud, met)
        planI = I; planM = n
    never = []; mI = F['int'] if F else 0; M = 0
    for d in after:
        if not d['balance'] > .005:
            continue
        t, mm, ii = REF.solo_minimo_una(d, due_min(d))
        if not t:
            never.append(d['name']); continue
        mI = cents(mI + ii); M = max(M, mm)
    if never:
        return {'never': never, 'planOk': ok}
    return {'A': math.floor(planI + .5), 'B': math.floor(mI + .5), 'mB': (1 if F else 0) + M, 'planM': planM, 'planOk': ok}


def py_year(R, pays, today='2026-11-06'):
    ids_now = [d['id'] for d in R['ds']]
    by = {}; c = 0; nm = {}; f0 = {}
    for p in pays:
        dt = p.get('date')
        if not isinstance(dt, str) or dt[:4] != today[:4] or dt[:10] > today:
            continue
        k = math.floor(float(p.get('interest') or 0) * 100 + .5)
        if k <= 0:
            continue
        c += k; by[p['debt']] = by.get(p['debt'], 0) + k
        if p['debt'] not in f0 or dt < f0[p['debt']]: f0[p['debt']] = dt
    return c, (c + 50) // 100, by


async def abrir(b, W=390, H=844, lang='es', tema='light'):
    base = T.servir_html(HTML)
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
                              locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', service_workers='block',
                              reduced_motion='reduce', color_scheme=tema)
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:300]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:200]) if m.type == 'error' else None)
    await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    e = {'lang': lang, 'onboarded': True, 'nameAsked': True, 'planDone': True, 'toured': True, 'theme': tema}
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,JSON.stringify(Object.assign(sample(),v)))}", [KEY, e])
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.evaluate(JS_HELP)
    return ctx, pg, errs


async def correr_estado(pg, st, acts):
    await pg.evaluate("(o)=>__set(o)", st)
    for did, kind in acts:
        x = await pg.evaluate("(id)=>__part(id)", did)
        if not x:
            continue
        amt = x['amount']
        if kind == 'full':
            tot = amt
        elif kind in ('half', 'halfall'):
            tot = round(amt / 2, 2)
        elif kind == 'over':
            tot = amt + 20000
        else:
            tot = 30000
        if not tot or tot <= 0:
            continue
        day = 1 + (hash((did, kind)) % 6)
        await pg.evaluate("([id,t,d,k])=>__pay(id,t,d,k)", [did, tot, f'2026-11-{day:02d}', 'all' if kind == 'halfall' else ('extra' if kind == 'extra' else 'reg')])
    R = await pg.evaluate("()=>__calc()")
    R['payments'] = await pg.evaluate("()=>S.payments")
    return R
