# Prueba del revisor, v7.67 v4, tercera parte: el redondeo. Toma los 60 estados de salidas/sondas_v4.json (A1) y repite P1 en una copia donde
# el interés que falta del mes (monthEnd, :2577) se redondea como la hoja «Ya pagué» (estInterest, :2469: a colones con ₡) en vez de a céntimos.
# Compara contra el oráculo guardado (las filas del 1 de noviembre después de anotar octubre con la hoja sin tocar). También «Terminás» antes de anotar.
# Uso: APP_HTML=… CHROME=… python3 sondas_v4c.py salidas/sondas_v4.json
import os, sys, json, tempfile
from playwright.sync_api import sync_playwright
APP = os.environ['APP_HTML']; src = open(APP, encoding='utf-8').read(); E = json.load(open(sys.argv[1]))['A1_estados']
A = "if(!S.payments.some(p=>p.date.startsWith(ym)))return null;"
B = "const pi=d.balance>.005||F1[i].balance>.005?Math.max(0,cents(Math.max(F1[i].balance,0)*d.apr/1200)-rec):0;"
Bn = "const pi=d.balance>.005||F1[i].balance>.005?Math.max(0,cents(estInterest(Math.max(F1[i].balance,0),d.apr,S.cur)-rec)):0;"
assert src.count(A) == 1 and src.count(B) == 1
tmp = tempfile.mkdtemp(); URL = {}
for nom, s in (('sa_est', src.replace(A, '').replace(B, Bn)), ('est', src.replace(B, Bn))):
    os.makedirs(f'{tmp}/{nom}'); open(f'{tmp}/{nom}/index.html', 'w', encoding='utf-8').write(s); URL[nom] = 'file://' + f'{tmp}/{nom}/index.html'
SETUP = """([debts,budget,method,payday])=>{S.lang='es';S.cur='₡';S.onboarded=true;S.toured=true;S.planDone=true;S.demo=undefined;S.debts=debts.map(d=>({...d}));
  S.budget=budget;S.method=method;S.payday=payday;S.salary=650000;S.essentials=300000;S.fund={balance:0,monthly:0,log:[]};S.yearly=[];S.payments=[];S.aguinaldo=0;save(true);render(true);return true;}"""
P1 = """()=>{const g=goneSum(S.debts,S.budget),E=f5Base(S.debts,S.budget,S.method,g),me=monthEnd(S.debts,S.budget,S.method,undefined,E,g);
  const ds=me?S.debts.map((d,i)=>({...d,balance:me.bal[i],xc:0})):S.debts;const sp=monthSplit(ds,S.budget,S.method);return S.debts.map((d,i)=>[d.name,sp.amount[i]]).filter(x=>x[1]>0);}"""
END = "()=>{const R=simulate(S.debts,S.budget,S.method),e=planEndQ(S.debts,S.budget,S.method,R,monthPayments());return e?[e.m,e.sh,monthShort(e.m,e.sh)]:null;}"
out = {'P1_igual_oraculo': 0, 'distintos': [], 'terminas_sin_atajo_igual_a_despues_de_anotar': 0, 'terminas_distintos': [], 'errores_consola': 0, 'estados': len(E)}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    for i, e in enumerate(E):
        ctx = b.new_context(locale='es-CR', timezone_id='America/Costa_Rica'); pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda x: errs.append(str(x)))
        pg.clock.set_fixed_time('2026-10-01T10:00:00-06:00'); pg.goto(URL['sa_est']); pg.wait_for_timeout(250)
        pg.evaluate(SETUP, [e['debts'], e['budget'], e['method'], e['payday']]); pg.clock.set_fixed_time(e['hoy'] + 'T10:00:00-06:00'); pg.evaluate('()=>render(true)')
        p1 = pg.evaluate(P1); t = pg.evaluate(END); ctx.close()
        ok = sorted(map(list, p1)) == sorted(map(list, e['oraculo_1_nov'])); out['P1_igual_oraculo'] += ok; out['errores_consola'] += len(errs)
        if not ok: out['distintos'].append([i, p1, e['oraculo_1_nov']])
        tok = t == e['terminas']['despues_de_anotar_octubre']; out['terminas_sin_atajo_igual_a_despues_de_anotar'] += tok
        if not tok: out['terminas_distintos'].append([i, t, e['terminas']])
    b.close()
print(json.dumps(out, ensure_ascii=False, indent=1))
