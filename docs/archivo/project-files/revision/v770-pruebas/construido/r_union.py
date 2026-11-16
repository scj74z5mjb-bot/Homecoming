# Prueba del revisor · v7.66 (e7b0af2) contra la v7.65.1 (3c8adde): ¿la unión dejó igual lo que ya se calculaba? Solo lee las dos apps.
# Uso: VA=/ruta/3c8adde/app/index.html VB=/ruta/e7b0af2/app/index.html CHROME=… python3 r_union.py [ESTADOS [SEMILLA]]
# Cada estado al azar se pone igual en las dos versiones, con el reloj fijo. Se compara:
#  · las funciones: freeCash, monthParts, monthPayments, d1State, savNext, achievements (ok, avance, texto del álbum), jarState, hoursFloor,
#    hourly, plan(), targetDebt, extraTarget;
#  · los números de cada pestaña (Hoy, Deudas, Tu plata, Progreso): la lista de cifras del texto, en orden. En Tu plata se sacan antes las dos
#    cosas que la v7.66 cambia a propósito (la línea «Por semana» de la v7.65.1 y la cajita «Por día» de la v7.66).
import os, sys, json, random, datetime as dt
from playwright.sync_api import sync_playwright
V = {'a': os.environ['VA'], 'b': os.environ['VB']}; N = int(sys.argv[1]) if len(sys.argv) > 1 else 200; random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 7666)
HOYS = ['2026-10-20', '2026-12-28', '2027-01-31', '2026-11-15', '2027-02-27']
def estado(i):
    cur = '₡' if random.random() < .8 else '$'; k = 1 if cur == '₡' else .01; hoy = random.choice(HOYS); h = dt.date.fromisoformat(hoy)
    debts, pays = [], []
    for j in range(random.randint(0, 4)):
        ty = random.choice(['card', 'card', 'loan', 'cuotas'])
        d = {'id': f'd{j}', 'name': f'Deuda {j}', 'type': ty, 'balance': random.choice([0, 0.4, 15000, 80000.5, 450000, 1200000, 3000000]) * k, 'apr': random.choice([0, 18, 36, 51.5]),
             'min': random.choice([5000, 15000, 40000]) * k, 'due': random.randint(1, 28), 'ins': random.choice([0, 0, 2500]) * k if ty == 'loan' else 0}
        if ty == 'cuotas': d.update({'cuota': random.choice([15000, 30000]) * k, 'left': random.randint(1, 12)})
        debts.append(d)
        for q in range(random.randint(0, 3)):
            pays.append({'id': f'p{j}{q}', 'debt': d['id'], 'date': (h - dt.timedelta(days=random.randint(0, 70))).isoformat(), 'total': random.choice([3000, 15000, 40000, 100000.5]) * k,
                         'interest': random.choice([0, 0, 1200]) * k, 'ins': 0, **({'extra': True} if random.random() < .25 else {})})
    if random.random() < .2: pays.append({'id': 'pz', 'debt': 'zz', 'name': 'Vieja', 'date': hoy[:8] + '01', 'total': 10000 * k, 'interest': 0, 'ins': 0})
    ess = random.choice([0, 300000, 452317.48, 50014.62]) * k
    log = [{'date': (h - dt.timedelta(days=random.randint(0, 60))).isoformat(), 'amount': random.choice([5000, 20000, -3000]) * k} for _ in range(random.randint(0, 3))]
    return {'cur': cur, 'lang': random.choice(['es', 'en']), 'salary': random.choice([650000, 452317.48, 1500000, 200000]) * k, 'hours': random.choice([173, 173, 208, 87, 260]),
            'essentials': ess, 'payday': random.choice([1, 15, 30, 31, random.randint(1, 31)]), 'budget': random.choice([0, 30000, 80000.5, 200000, 600000]) * k, 'method': random.choice(['snowball', 'avalanche']),
            'debts': debts, 'payments': pays, 'fund': {'balance': random.choice([0, 20000, ess, 3 * ess, 2.5 * ess]), 'monthly': random.choice([0, 0.4, 25000, 60000]) * k, 'log': log},
            'yearly': [{'id': 'y0', 'name': 'Marchamo', 'amount': 180000 * k, 'month': random.randint(1, 12)}] if random.random() < .4 else [],
            'aguinaldo': random.choice([0, 0, 650000]) * k, 'aguiYear': int(hoy[:4]), 'earned': random.sample(['first', 'pay1', 'h8', 'fund1', 'ontime1'], random.randint(0, 3)), '_hoy': hoy}
SETUP = """([s])=>{Object.assign(S,{onboarded:true,toured:true,planDone:true,demo:undefined},s);delete S._hoy;S.debts=s.debts.map(d=>({...d}));S.payments=s.payments.map(p=>({...p}));
  S.fund={...s.fund,log:s.fund.log.map(x=>({...x}))};S.yearly=s.yearly.map(y=>({...y}));S.earned=[...s.earned];save(true);render(true);return true;}"""
LEER = """()=>{const nums=s=>(s.match(/-?[\\d][\\d,.]*/g)||[]).map(x=>x.replace(/[.,]$/,'')),out={};
  const v=(f,quitar)=>{const d=document.createElement('div');d.innerHTML=f();(quitar||[]).forEach(q=>d.querySelectorAll(q).forEach(e=>e.remove()));return nums(d.textContent.replace(/\\s+/g,' '));};
  try{out.free=freeCash();out.parts=monthParts();const mp=S.debts.some(d=>d.balance>.005)?monthPayments():[];out.mp=mp.map(x=>[x.d.id,x.amount,!!x.paid,x.paidTotal||0,x.part||0]);out.d1=d1State(S.debts,S.budget).mode;
    const sn=savNext();out.sav=[sn.amt,sn.key,sn.done,sn.line,sn.sub];out.ach=achievements().map(a=>[a.id,a.ok,a.prog?a.prog():null,a.prog?achProgText(a):null]);out.jar=jarState();out.hf=hoursFloor();out.hourly=hourly();
    let P=null;try{P=plan();}catch(e){P='err:'+e.message;}out.plan=JSON.parse(JSON.stringify(P,(k,x)=>typeof x==='number'?Math.round(x*100)/100:x));
    const tg=targetDebt(),xt=S.debts.some(d=>d.balance>.005)?extraTarget():null;out.tg=tg&&tg.id;out.xt=xt&&xt.id;
    out.vToday=v(vToday);out.vDebts=v(vDebts);out.vSavings=v(vSavings,['#mnWeek','#mnDay']);out.vProgress=v(vProgress);}catch(e){out.err=String(e&&e.stack||e).slice(0,300);}return out;}"""
res = {'estados': 0, 'iguales': 0, 'distintos': [], 'claves_distintas': {}, 'errores': {'a': [], 'b': []}}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME')); pg = {}
    for kv, path in V.items():
        p = b.new_page(viewport={'width': 440, 'height': 956}, locale='es-CR', timezone_id='America/Costa_Rica')
        p.on('pageerror', lambda e, kv=kv: res['errores'][kv].append(str(e))); p.on('console', lambda m, kv=kv: m.type == 'error' and res['errores'][kv].append(m.text))
        p.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); p.goto('file://' + os.path.abspath(path)); p.wait_for_timeout(400); pg[kv] = p
    for i in range(N):
        s = estado(i); r = {}
        for kv, p in pg.items():
            p.clock.set_fixed_time(s['_hoy'] + 'T10:00:00-06:00'); p.evaluate(SETUP, [s]); r[kv] = p.evaluate(LEER)
        res['estados'] += 1
        dif = [k for k in sorted(set(r['a']) | set(r['b'])) if r['a'].get(k) != r['b'].get(k)]
        if not dif: res['iguales'] += 1
        else:
            for k in dif: res['claves_distintas'][k] = res['claves_distintas'].get(k, 0) + 1
            if len(res['distintos']) < 12: res['distintos'].append({'i': i, 'claves': dif, 'a': {k: r['a'].get(k) for k in dif}, 'b': {k: r['b'].get(k) for k in dif}, 'estado': {k: s[k] for k in ('cur', 'lang', 'salary', 'hours', 'essentials', 'payday', '_hoy')}})
    b.close()
print(json.dumps(res, ensure_ascii=False, indent=1))
