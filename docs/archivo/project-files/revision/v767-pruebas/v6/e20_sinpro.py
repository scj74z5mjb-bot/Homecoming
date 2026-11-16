# Prueba del revisor, borrador v7.67 versión 6, pregunta 6 (Y25 = 70-Q23 del PRO). 21 oct. Solo lee la app (PRO, proto/v770 @ 8c7d826).
# La persona de E20: lo que te queda ₡650,000 (salario ₡1,000,000, lo básico ₡300,000, una tarjeta con ₡50,000 al mes), ₡35,000 de Gustitos el 18 de octubre.
# (Variante sin el PRO: S.pro.on = false y la cajita es «Por día», dayAmount.) Lee la cajita y la de los días cada día de octubre, con el 30 guardado y con el 15 de verdad. Reloj fijo a las 10:00, hora de Costa Rica.
# Uso: APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 -I e20_rev.py
import os, json
from playwright.sync_api import sync_playwright
APP = 'file://' + os.path.abspath(os.environ['APP_HTML']); CR = '-06:00'
SETUP = """(P)=>{S.lang='es';S.cur='₡';S.onboarded=true;S.toured=true;S.planDone=true;S.demo=undefined;
  S.debts=[{id:'t1',name:'Tarjeta BAC',type:'card',balance:900000,apr:36,min:50000,due:15,ins:0}];S.budget=50000;S.method='snowball';S.payday=P;
  S.salary=1000000;S.essentials=300000;S.fund={balance:0,monthly:0,log:[]};S.yearly=[];S.payments=[];S.aguinaldo=0;
  S.pro={on:false,g:[{id:'g1',d:'2026-10-18',a:35000,k:'gus',g:'q',m:'',src:'mano'}],q:{on:false,a:0}};save(true);render(true);return true;}"""
LEER = """()=>{const pd=paydays();return {free:freeCash(),G:null,k:"dia",cajita:dayAmount(),dias:daysToPayday(),hasta:localISO(pd.next),desde:localISO(pd.last)};}"""
res = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    for P in (30, 15):
        ctx = b.new_context(locale='es-CR', timezone_id='America/Costa_Rica'); pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.clock.set_fixed_time('2026-10-01T10:00:00' + CR); pg.goto(APP); pg.wait_for_timeout(250); pg.evaluate(SETUP, P)
        for d in range(1, 32):
            f = f'2026-10-{d:02d}'; pg.clock.set_fixed_time(f + 'T10:00:00' + CR); pg.evaluate('()=>render(true)'); pg.wait_for_timeout(30)
            res.setdefault(f, {})[f'dia_{P}'] = pg.evaluate(LEER)
        res[f'errores_{P}'] = errs; ctx.close()
    b.close()
for d in range(1, 32):
    f = f'2026-10-{d:02d}'; a, c = res[f]['dia_30'], res[f]['dia_15']
    res[f]['veces'] = round(a['cajita'] / c['cajita'], 2) if a['cajita'] and c['cajita'] else None
print(json.dumps(res, ensure_ascii=False, indent=1))
