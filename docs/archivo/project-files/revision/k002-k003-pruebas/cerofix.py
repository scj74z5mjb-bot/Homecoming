# Revisión de la v7.82.1 (30 oct 2026) · ceroFix con saldos chicos guardados, «Deshacer» y restaurar un respaldo. Solo lee.
# Arma estados con Tarjeta A en ₡0,40 / ₡0,004 / 1e-12 / ₡0,40 con solo un pago «extra» / $0,60 y un pago de ₡10,300 (gave: []), abre la app y mira:
# el saldo, `cero`, si el estado pasa okShared y okFile (el respaldo), el sticker debt1 y S.earned; después «Deshacer» (botón undo-pay y #confirmYes).
# Al final restaura un respaldo con ₡0,40 (restoreFromFile) y lo lee antes y después de volver a abrir.
# Uso: CHROME=/ruta/chrome python cerofix.py <carpeta app> <salida.json>   (sin reloj fijo: los pagos son del 1 oct 2026)
import asyncio, functools, json, os, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
APP, OUT = os.path.abspath(sys.argv[1]), sys.argv[2]
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=APP)); threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{srv.server_address[1]}'
ARMA = r"""([bal,extra,cur])=>{const s=sample();s.onboarded=true;s.planDone=true;s.nameAsked=true;s.name='Ana';s.cur=cur||'₡';
 s.debts=[{id:'a',name:'Tarjeta A',type:'card',balance:bal,apr:36,min:5000,due:5,ins:0},{id:'b',name:'Préstamo B',type:'loan',balance:50000,apr:20,min:5000,due:15,ins:0}];
 s.payments=[{id:'p1',debt:'a',date:'2026-10-01',total:10300,interest:300,ins:0,gave:[],...(extra?{extra:true}:{})}];s.earned=[];s.budget=100000;s.salary=1000000;s.essentials=400000;
 return JSON.stringify(s)}"""
LEE = r"""()=>{const a=S.debts.find(d=>d.id==='a'),p=S.payments.find(x=>x.id==='p1');let file=null;try{file=okFile(JSON.parse(JSON.stringify(S)))}catch(e){file='ERR '+e.message}
 return {saldo_a:a?a.balance:null,cero:p&&('cero' in p)?p.cero:'(sin cero)',okShared_shared:okShared(cleanPays(JSON.parse(JSON.stringify(shared())))),okFile_estado:file,
   debt1:ACH.find(x=>x.id==='debt1').done(),earned:(S.earned||[]).filter(i=>i==='debt1'||i==='debtall'),liveName_a:a?liveName(a):null}}"""
async def abrir(b, estado_json):
    ctx = await b.new_context(service_workers='block'); pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    await pg.goto(URL + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>localStorage.setItem(k,v)", ['homecoming.v7.proto', estado_json])
    await pg.goto(URL + '/index.html'); await pg.wait_for_timeout(900)
    return ctx, pg, errs
async def main():
    res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME'))
        ctx = await b.new_context(service_workers='block'); pg = await ctx.new_page(); await pg.goto(URL + '/index.html'); await pg.wait_for_timeout(600)
        key = await pg.evaluate('KEY'); assert key == 'homecoming.v7.proto', key
        casos = {'0.40': (0.40, 0, '₡'), '0.004': (0.004, 0, '₡'), '1e-12 (resto de float)': (1e-12, 0, '₡'), '0.40 solo extra': (0.40, 1, '₡'), '$0.60': (0.60, 0, '$')}
        estados = {}
        for nombre, (bal, ex, cur) in casos.items():
            estados[nombre] = await pg.evaluate(ARMA, [bal, ex, cur])
        await ctx.close()
        for nombre, ej in estados.items():
            c, q, errs = await abrir(b, ej)
            r = await q.evaluate(LEE)
            # lo guardado después de abrir: ¿cero quedó escrito?
            r['guardado_cero'] = await q.evaluate("()=>{const s=JSON.parse(localStorage.getItem(KEY));const p=s.payments.find(x=>x.id==='p1');return p&&('cero' in p)?p.cero:'(sin cero)'}")
            # Deshacer el pago (como el botón): el saldo debe volver a 10,000 + lo de antes
            await q.evaluate("()=>{const b=document.createElement('button');b.dataset.action='undo-pay';b.style.cssText='position:fixed;top:0;left:0;z-index:99999';document.querySelector('#view').appendChild(b);b.click()}")
            await q.wait_for_timeout(400)
            ok = await q.query_selector('#confirmYes')
            if ok: await ok.click(); await q.wait_for_timeout(500)
            r['tras_deshacer'] = await q.evaluate("()=>{const a=S.debts.find(d=>d.id==='a');return {saldo_a:a?a.balance:null,pagos:S.payments.length,debt1:ACH.find(x=>x.id==='debt1').done(),earned:(S.earned||[]).filter(i=>i==='debt1'||i==='debtall')}}")
            r['errores'] = errs
            res[nombre] = r; await c.close()
        # Restaurar un archivo con ₡0,40 (respaldo viejo): ¿queda en 0 sin volver a abrir?
        c, q, errs = await abrir(b, estados['0.40'].replace('"balance":0.4', '"balance":50000', 0))
        arch = estados['0.40']
        await q.evaluate("""(txt)=>{const f=new File([txt],'respaldo.json',{type:'application/json'});restoreFromFile(f)}""", arch)
        await q.wait_for_timeout(700)
        bt = await q.query_selector('#confirmYes')
        if bt: await bt.click(); await q.wait_for_timeout(700)
        res['restaurar_040'] = await q.evaluate("()=>{const a=S.debts.find(d=>d.id==='a');return {saldo_a:a?a.balance:null,debt1:ACH.find(x=>x.id==='debt1').done()}}")
        await q.reload(); await q.wait_for_timeout(900)
        res['restaurar_040_tras_abrir'] = await q.evaluate("()=>{const a=S.debts.find(d=>d.id==='a');const p=S.payments.find(x=>x.id==='p1');return {saldo_a:a?a.balance:null,cero:p?p.cero:null}}")
        res['restaurar_errores'] = errs; await c.close(); await b.close()
    json.dump(res, open(OUT, 'w'), ensure_ascii=False, indent=1); print(json.dumps(res, ensure_ascii=False, indent=1))
asyncio.run(main())
