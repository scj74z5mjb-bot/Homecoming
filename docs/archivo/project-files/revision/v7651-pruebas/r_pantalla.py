# Prueba del revisor · v7.65.1 · el borde del ahorro (B1) armado en pantalla: se escribe lo básico en su hoja y se toca «Agregué» tres veces. Solo lee la app.
# Uso: V765=… V7651=… CHROME=… python3 r_pantalla.py carpeta_de_fotos
import os, sys, json
from playwright.sync_api import sync_playwright
V = {'v765': os.environ['V765'], 'v7651': os.environ['V7651']}
FOTOS = sys.argv[1] if len(sys.argv) > 1 else 'fotos'; os.makedirs(FOTOS, exist_ok=True)
CASOS = [('colones', '₡', '10107.04'), ('dolares', '$', '350.1'), ('dolares_999', '$', '999.99'), ('control_colones_entero', '₡', '300000')]
INI = """([cur])=>{Object.assign(S,{lang:'es',cur,onboarded:true,toured:true,planDone:true,demo:undefined,yearly:[],aguinaldo:0,method:'snowball',payday:30,salary:cur==='$'?1500:650000,hours:173,earned:[],essentials:0,
  budget:cur==='$'?50:5000,debts:[{id:'d0',name:'Tarjeta',type:'card',balance:cur==='$'?900:50000,apr:0,min:cur==='$'?50:5000,due:10,ins:0}],payments:[]});S.fund={balance:0,monthly:cur==='$'?10:1000,log:[]};save(true);render(true);return true;}"""
LEER = """()=>{const tx=e=>e?e.textContent.replace(/\\s+/g,' ').trim():null,L=achievements(),f3=L.find(a=>a.id==='fund3'),sn=savNext();
  tab='progress';render(true);const fig=[...document.querySelectorAll('#stkCard figure')].find(f=>f.querySelector('[data-id="fund3"]'));
  return {balance:S.fund.balance,ess:S.essentials,log:S.fund.log.map(x=>x.amount),fm:fundMonths(),fund3:{ok:f3.ok,earned:(S.earned||[]).includes('fund3'),album:achProgText(f3)},
    savNext:{done:sn.done,key:sn.key,amt:sn.amt,line:sn.line,sub:sn.sub===undefined?null:sn.sub},tira_fund3:fig?tx(fig):null};}"""
out = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    for kv, path in V.items():
        for nom, cur, ess in CASOS:
            ctx = b.new_context(viewport={'width': 440, 'height': 956}, device_scale_factor=2, locale='es-CR', timezone_id='America/Costa_Rica'); pg = ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
            pg.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); pg.goto('file://' + os.path.abspath(path)); pg.wait_for_timeout(400)
            pg.evaluate(INI, [cur]); pg.wait_for_timeout(200)
            pg.evaluate("()=>{shEss();}"); pg.wait_for_timeout(500); pg.fill('#eEss', ess); pg.click('[data-action="ess-save"]'); pg.wait_for_timeout(600)
            for _ in range(3):
                pg.evaluate("()=>{tab='savings';render(true);}"); pg.wait_for_timeout(300)
                pg.click('#fundBtns [data-action="fund"][data-k="add"]'); pg.wait_for_timeout(500); pg.fill('#fAmt', ess); pg.click('[data-action="fund-save"]'); pg.wait_for_timeout(900)
            pg.evaluate("()=>{tab='savings';render(true);}"); pg.wait_for_timeout(400)
            caj = pg.evaluate("()=>{const c=document.querySelector('#savNext');return c?c.textContent.replace(/\\s+/g,' ').trim():null;}")
            if pg.locator('#savNext').count(): pg.locator('#savNext').screenshot(path=f'{FOTOS}/{kv}_{nom}_siguiente_paso.png')
            r = pg.evaluate(LEER); r['cajita'] = caj; pg.wait_for_timeout(400)
            fig = pg.locator('#stkCard')
            if fig.count(): fig.screenshot(path=f'{FOTOS}/{kv}_{nom}_tira.png')
            r['errores'] = errs; out.setdefault(nom, {})[kv] = r; ctx.close()
    b.close()
print(json.dumps(out, ensure_ascii=False, indent=1))
