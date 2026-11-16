# R6, R17 y C8 · con el PRO prendido y gastos anotados, Hoy, Deudas, Progreso, lo que te queda, el plan y la cajita de los días tienen que
# ser los mismos que con el PRO apagado. Estados al azar de r70_cuenta.py (semilla propia). Solo lee la app.
# Uso: APP_HTML=… CHROME=… python3 -I r70_r6.py [N [SEMILLA]]
import os, sys, json
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 300; sem = sys.argv[2] if len(sys.argv) > 2 else '7017'
sys.argv = [sys.argv[0], '0', sem]
src = open(os.path.join(AQ, 'r70_cuenta.py'), encoding='utf-8').read(); src = src[:src.index('\nmain()')]
R = {'__file__': os.path.join(AQ, 'r70_cuenta.py'), '__name__': 'r6'}; exec(compile(src, 'r70_cuenta.py', 'exec'), R)
from playwright.sync_api import sync_playwright
LEER = r"""()=>{const nums=s=>(s.match(/-?[\d][\d,.]*/g)||[]).map(x=>x.replace(/[.,]$/,'')),v=f=>{const d=document.createElement('div');d.innerHTML=f();return nums(d.textContent.replace(/\s+/g,' '));};
  let P=null;try{P=plan();}catch(e){P='err:'+e.message;}
  const days=document.getElementById('mnDays');
  return {free:freeCash(),parts:monthParts(),d:daysToPayday(),plan:JSON.parse(JSON.stringify(P,(k,x)=>typeof x==='number'?Math.round(x*100)/100:x)),d1:d1State(S.debts,S.budget).mode,
    hoy:v(vToday),deudas:v(vDebts),progreso:v(vProgress),diasNum:days?days.querySelector('.num').textContent:null,
    totalMes:(()=>{const e=document.querySelector('#payOrder .mn-tot');return e?nums(e.textContent):null;})(),hf:hoursFloor()};}"""
APAGAR = """()=>{S.pro.on=false;save(true);render(true);return true;}"""
res = {'estados': 0, 'con_pro': 0, 'distintos': [], 'errores': []}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    pg = b.new_context(timezone_id='America/Costa_Rica', locale='es-CR', viewport={'width': 390, 'height': 900}).new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); pg.goto('file://' + os.path.abspath(os.environ['APP_HTML'])); pg.wait_for_timeout(300)
    for i in range(N):
        st = R['estado'](i)
        if not st['pro']: continue
        st['pro']['on'] = True; st['pro']['q']['on'] = True
        pg.clock.set_fixed_time(f"{st['_hoy']}T{st['_hora']}:00-06:00")
        pg.evaluate(R['SETUP'], [st]); a = pg.evaluate(LEER); pg.evaluate(APAGAR); c = pg.evaluate(LEER)
        res['estados'] += 1; res['con_pro'] += 1
        k = [x for x in a if a[x] != c[x]]
        if k: res['distintos'].append({'i': i, 'claves': k, 'on': {x: a[x] for x in k}, 'off': {x: c[x] for x in k}})
    b.close()
res['errores'] = errs[:5]; res['n_distintos'] = len(res['distintos']); res['distintos'] = res['distintos'][:8]
print(json.dumps(res, ensure_ascii=False, indent=1, default=str))
