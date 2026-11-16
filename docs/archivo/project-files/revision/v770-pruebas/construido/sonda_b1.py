# Sonda B1 / P8 (6q.9 b) y 70-Q22 · el margen de medio céntimo en el sticker, la tira de Progreso y «Siguiente paso». Reloj fijo 20 oct 2026.
# Uso: APP_HTML=/ruta/index.html CHROME=… python3 -I sonda_b1.py   → JSON con lo que se ve en cada caso.
import os, json
from playwright.sync_api import sync_playwright
E = 10107.04
CASOS = [(f, E) for f in (30321.12, 30321.115, 3 * E - .005, 30321.11, 30321.1149, 20214.08, 2 * E - .005, 20214.07, 10107.04, E - .005, 10107.03, 30322, 0.0)]
CASOS += [(30000, 10000), (29999.996, 10000), (29999.994, 10000), (3 * 3333.33, 3333.33)]
SET = """([f,e])=>{Object.assign(S,{onboarded:true,toured:true,planDone:true,demo:undefined,earned:[],essentials:e,salary:900000,debts:[],budget:0,payments:[],yearly:[],
  fund:{balance:f,monthly:5000,log:[{id:'a',date:'2026-10-01',amount:f}]}});delete S.pro;save(true);checkAchievements();tab='savings';render(true);
  const tx=el=>el?el.textContent.replace(/\\s+/g,' ').trim():null,A=achievements(),o={f,e,fundMonths:fundMonths(),step:typeof fundStep==='function'?[1,2,3].map(fundStep):null,
   earned:(S.earned||[]).filter(x=>/^fund/.test(x)),miss:Object.fromEntries(['fund1','fund2','fund3'].map(id=>[id,achMissText(A.find(a=>a.id===id))])),sn:savNext(),cajita:tx(document.getElementById('savNext'))};
  shSavNext();o.hoja=tx(document.querySelector('#sheet'));closeSheet(true);o.money_f=money(f);return o;}"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    pg = b.new_context(timezone_id='America/Costa_Rica', locale='es-CR').new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); pg.goto('file://' + os.path.abspath(os.environ['APP_HTML'])); pg.wait_for_timeout(300)
    out = [pg.evaluate(SET, [f, e]) for f, e in CASOS]
    b.close()
print(json.dumps({'casos': out, 'errores': errs}, ensure_ascii=False, indent=1))
