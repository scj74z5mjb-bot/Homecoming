# Prueba del revisor · v7.65 «Textos» (015aad1) · R1, la hoja «Ya pagué» (spec 6n.10 d, e, m). 20 oct 2026. Solo lee.
# Uso: V764=/ruta/v764/app/index.html V765=/ruta/v765/app/index.html CHROME=/ruta/chrome python3 r1_hoja.py [N [SEMILLA]]
# Para cada caso, lo mismo en las dos versiones: estado escrito a mano, shPay(deuda, monto), a veces se escribe otro total, otros intereses,
# otra póliza u otra fecha, y payConfirm. Compara:
#  · lo guardado (debt, date, total, interest, ins, pre) y el saldo después: v7.65 = v7.64 (6n.10 m);
#  · «Bajó la deuda» y «Horas a casa» de la v7.65 contra un modelo escrito aquí desde 6n.10 d y e: lo que baja = mín(total − intereses − pólizas, saldo),
#    «—» si eso da negativo; horas = piso((capital pagado antes + lo que baja) ÷ (salario ÷ horas)) − piso(capital pagado antes ÷ …), con el capital de cada pago
#    = máx(0, total − intereses − pólizas), sumado aquí desde la lista de pagos (no con principalPaid);
#  · esas horas contra lo que de verdad cambia hoursFloor() al guardar, y contra la línea vieja de la v7.64 (pay_preview);
#  · que #pOver tenga una sola de las dos frases (F3 o «Este pago no alcanza…»), nunca las dos, y #pHint nunca F3.
import os, sys, json, math, random
from playwright.sync_api import sync_playwright
V = {'v764': os.environ['V764'], 'v765': os.environ['V765']}
N = int(sys.argv[1]) if len(sys.argv) > 1 else 200; SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 765
CR = '-06:00'; HOY = '2026-10-20'
SETUP = """([debts,pays,cur,salary,hours,lang])=>{S.lang=lang;S.cur=cur;S.onboarded=true;S.toured=true;S.planDone=true;S.demo=undefined;S.debts=debts.map(d=>({...d}));
  S.payments=pays.map(p=>({...p}));S.budget=Math.max(1000,debts.reduce((a,d)=>a+(+d.min||0)+(+d.ins||0),0)+20000);S.method='snowball';S.payday=30;S.salary=salary;S.hours=hours;
  S.essentials=300000;S.fund={balance:0,monthly:0,log:[]};S.yearly=[];S.aguinaldo=0;save(true);render(true);return true;}"""
ABRIR = "([id,amt])=>{closeSheet&&closeSheet(true);shPay(id,amt);return !!document.getElementById('pTotal');}"
PONER = """([id,v,ev])=>{const e=document.getElementById(id);if(!e)return false;e.value=v;for(const x of ev)e.dispatchEvent(new Event(x,{bubbles:true}));return true;}"""
LEER = """()=>{const g=id=>document.getElementById(id),tx=id=>g(id)?g(id).textContent.replace(/\\s+/g,' ').trim():null,nm=id=>{const e=g(id);return e&&e.querySelector('.num')?e.querySelector('.num').textContent:null};
  return {tot:numK('pTotal'),i:g('pInt')?numK('pInt'):null,ins:g('pIns')?numK('pIns'):null,date:g('pDate').value,B:nm('ypB'),H:nm('ypH'),over:tx('pOver'),hint:tx('pHint'),warn:tx('pWarn'),sum:tx('ypSum'),prev:tx('pPrev'),
   f3:t('pay_hint'),f3c:t('pay_hint_cuo'),overk:t('pay_int_over',{interest:''}).split('(')[0].trim()};}"""
GUARDAR = """(id)=>{const d=S.debts.find(x=>x.id===id),n0=S.payments.length,h0=hoursFloor();payConfirm(id);const n1=S.payments.length,p=n1>n0?S.payments[n1-1]:null;
  return {saved:n1>n0,rec:p?{debt:p.debt,date:p.date,total:p.total,interest:p.interest,ins:p.ins,pre:p.pre||0}:null,saldo:d.balance,dh:hoursFloor()-h0};}"""
def money(n, cur):  # como la app: el símbolo y el número redondeado, con comas
    r = math.floor(n + 0.5) if n >= 0 else -math.floor(-n + 0.5)
    return cur + f'{int(r):,}'
def hrs(n): return f'{int(math.floor(n + 0.5)):,}'
def principal(p): return max(0.0, p['total'] - p['interest'] - p['ins'])
rnd = random.Random(SEED)
def caso(n):
    cur = rnd.choice(['₡', '₡', '₡', '$']); esc = 1 if cur == '₡' else .01
    ty = rnd.choice(['card', 'card', 'loan', 'loan', 'cuotas'])
    bal = round(rnd.choice([rnd.uniform(5000, 1500000), rnd.uniform(500, 30000), 100000]) * esc + (rnd.choice([0, .4, .55]) if rnd.random() < .4 else 0), 2)
    apr = 0 if ty == 'cuotas' else rnd.choice([0, 12, 24, 36, 36.48, 47.5])
    d = {'id': 'd0', 'name': {'card': 'Tarjeta', 'loan': 'Préstamo', 'cuotas': 'Zapatos'}[ty], 'type': ty, 'balance': bal, 'apr': apr,
         'min': round(max(1000 * esc, bal * .05), 2), 'due': rnd.randint(1, 28), 'ins': (rnd.choice([0, 1500, 4250.5]) * esc if ty == 'loan' else 0)}
    pays = []
    for j in range(rnd.choice([0, 0, 1, 2, 3])):
        tot = round(rnd.choice([5000, 12000, 30000, 90000]) * esc, 2)
        it = 0 if ty == 'cuotas' else round(min(tot, rnd.choice([0, bal * apr / 1200, rnd.random() * tot])), 2)
        ins = d['ins'] if (ty == 'loan' and rnd.random() < .5 and tot > it + d['ins']) else 0
        pays.append({'id': f'p{j}', 'debt': rnd.choice(['d0', 'd0', 'zz']), 'date': rnd.choice(['2026-10-02', '2026-10-15', '2026-09-20', '2026-08-15']),
                     'total': tot, 'interest': it, 'ins': ins, **({'extra': True} if rnd.random() < .15 else {})})
    monto = round(rnd.choice([d['min'], bal * apr / 1200 * .5, bal * apr / 1200, bal + 5000 * esc, bal * .5, rnd.uniform(1, 200000) * esc]), 2)
    ed = []
    if rnd.random() < .3: ed.append(('pTotal', rnd.choice([f'{monto * 1.37:,.2f}', f'{round(monto * .6):,}', '0', f'{bal + 999:,.0f}']), ['input']))
    if ty != 'cuotas' and rnd.random() < .25: ed.append(('pInt', rnd.choice(['0', f'{monto:,.0f}', f'{monto * 2:,.0f}', '1,234.56']), ['input']))
    if ty == 'loan' and rnd.random() < .2: ed.append(('pIns', rnd.choice(['0', f'{d["ins"]:,.2f}', '99,999']), ['input']))
    if rnd.random() < .2: ed.append(('pDate', rnd.choice(['2026-09-28', '2026-10-01', '', '2026-11-03']), ['input', 'change']))
    salary = rnd.choice([350000, 650000, 1234567.8, 2500]) * (1 if cur == '₡' else .01); hours = rnd.choice([173, 173, 160, 48])
    return {'n': n, 'debts': [d, {'id': 'zz', 'name': 'Otra', 'type': 'card', 'balance': 50000 * esc, 'apr': 30, 'min': 5000 * esc, 'due': 9, 'ins': 0}],
            'pays': pays, 'cur': cur, 'salary': salary, 'hours': hours, 'lang': rnd.choice(['es', 'en']), 'monto': monto, 'ed': ed}
CASOS = [caso(n) for n in range(N)]
out = {'casos': N, 'guardado_igual': 0, 'B_igual_modelo': 0, 'H_igual_modelo': 0, 'H_igual_guardado': 0, 'H_igual_v764': 0, 'una_linea': 0, 'guardados': 0, 'fallas': [], 'errores_consola': []}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    pgs = {}
    for k, path in V.items():
        ctx = b.new_context(locale='es-CR', timezone_id='America/Costa_Rica'); pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e, errs=errs: errs.append(str(e)))
        pg.clock.set_fixed_time(HOY + 'T10:00:00' + CR); pg.goto('file://' + os.path.abspath(path)); pg.wait_for_timeout(300); pgs[k] = (pg, errs)
    for c in CASOS:
        R = {}
        for k, (pg, errs) in pgs.items():
            pg.evaluate(SETUP, [c['debts'], c['pays'], c['cur'], c['salary'], c['hours'], c['lang']]); pg.evaluate(ABRIR, ['d0', c['monto']])
            for fid, v, ev in c['ed']: pg.evaluate(PONER, [fid, v, ev])
            R[k] = {'leido': pg.evaluate(LEER), 'g': pg.evaluate(GUARDAR, 'd0')}; pg.wait_for_timeout(5)
        a, z = R['v764'], R['v765']; L = z['leido']; cur = c['cur']; bal = c['debts'][0]['balance']
        # el modelo (6n.10 d y e) con los valores de los campos
        tot, i, ins = L['tot'], L['i'] or 0, L['ins'] or 0; pr = tot - i - ins; kk = min(pr, bal); bad = pr < 0
        hourly = c['salary'] / c['hours'] if c['hours'] > 0 else 0
        pp = sum(principal(p) for p in c['pays']); hh = (math.floor((pp + kk) / hourly + 1e-9) - math.floor(pp / hourly + 1e-9)) if hourly > 0 else 0
        eB = '—' if bad else money(kk, cur); eH = '—' if bad else hrs(hh) + ' h'
        f = []
        if a['g'] != z['g'] and not (a['g']['rec'] == z['g']['rec'] and abs(a['g']['saldo'] - z['g']['saldo']) < 1e-9): f.append('guardado')
        else: out['guardado_igual'] += 1
        if L['B'] == eB: out['B_igual_modelo'] += 1
        else: f.append(('B', L['B'], eB))
        if L['H'] == eH: out['H_igual_modelo'] += 1
        else: f.append(('H', L['H'], eH))
        if z['g']['saved']:
            out['guardados'] += 1
            if L['H'] == hrs(z['g']['dh']) + ' h': out['H_igual_guardado'] += 1
            else: f.append(('H_guardado', L['H'], z['g']['dh']))
        pv = a['leido']['prev'] or ''
        if bad or (hrs(hh) in pv and money(kk, cur) in pv) or (c['debts'][0]['type'] == 'cuotas' and pr > bal + .5): out['H_igual_v764'] += 1
        else: f.append(('v764_prev', pv[:80], money(kk, cur), hrs(hh)))
        ov = L['over'] or ''; dos = (L['f3'] in ov or L['f3c'] in ov) + (L['overk'] in ov)
        if dos == 1 and L['f3'] not in (L['hint'] or ''): out['una_linea'] += 1
        else: f.append(('lineas', ov[:80], (L['hint'] or '')[:60]))
        if f: out['fallas'].append({'n': c['n'], 'f': f, 'caso': {k: c[k] for k in ('cur', 'monto', 'ed', 'salary', 'hours')}, 'deuda': c['debts'][0], 'leido': L, 'g764': a['g'], 'g765': z['g']})
    for k, (pg, errs) in pgs.items(): out['errores_consola'] += [k + ': ' + e for e in errs[:5]]
    b.close()
out['fallas'] = out['fallas'][:15]
print(json.dumps(out, ensure_ascii=False, indent=1))
