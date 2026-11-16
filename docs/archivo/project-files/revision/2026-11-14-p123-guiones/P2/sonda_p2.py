# Sonda P2 (bud1 y el piso de 8d.1 con el interés anotado de 8e.5). Solo lectura: sirve copias de app/ (parchar.py) desde esta carpeta.
# Uso: CHROME=... python3 -I sonda_p2.py estados.json salida.json [variantes, por defecto orig,v3,v1,v2]
import asyncio, os, sys, json, random, threading, functools
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
AQUI = os.path.dirname(os.path.abspath(__file__)); KEY = 'homecoming.v7.proto'
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
def servir(d):
    while True:
        port = random.randint(20000, 60000)
        try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=d)); break
        except OSError: continue
    threading.Thread(target=srv.serve_forever, daemon=True).start(); return f'http://127.0.0.1:{port}'
INT = r"""()=>{const g=goneSum(S.debts,S.budget),B=monthBase(S.debts),i1=recInt(S.debts),b=Math.round(S.budget);
 const m0=B.reduce((a,d)=>a+dueMin(d),0),m1=B.reduce((a,d,i)=>a+dueMin(d,i1[i]),0),b1=bud1(B,S.budget,g),bp=g>0?Math.max(Math.min(b,m1),b-g):S.budget;
 const sp=monthSplit(B,b1,S.method,i1),sq=monthSplit(B,bp,S.method,i1),E=f5Base(S.debts,S.budget,S.method,g),P=plan(),mp=monthPayments(),Q=planEndQ(S.debts,S.budget,S.method,P,mp);
 const nm=i=>S.debts[i]?S.debts[i].name:null,tg=targetDebt(),xt=extraTarget(),tl=tlData();
 return {g,i1,m0,m1,bud1:b1,bud1_8e5:bp,f5_short:!!sp.short,parts_bud1:sp.amount,parts_8e5:sq.short?'short':sq.amount,E:E.map(d=>[d.balance,cents(d.xc||0)]),
  filas:mp.map(x=>[x.d.name,x.amount,x.part,!!x.paid]),Tm:Q.m+Q.sh,Tint:Q.R&&Math.round(Q.R.interest),more0:more0(E,S.budget,g),moreTo:moreTo(S.debts,S.budget,S.method).map(nm),
  target:tg&&tg.name,wiOrder:wiOrder().map(nm),extraTarget:xt&&xt.name,minVsPlan:minVsPlan(),tl:tl&&tl.live.map(x=>x.d.name)}}"""
JS_PASO = "n=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<n;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose][data-m='+S.method+']')||document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}return wiz&&wiz.step}"
TXT = "s=>{const e=document.querySelector(s);return e?e.innerText.replace(/\\s+/g,' ').trim():null}"
async def correr(b, base, st, hoy, monto):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.clock.install(time=hoy + 'T10:00:00-06:00'); await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(st)]); await pg.goto(base + '/index.html'); await pg.wait_for_timeout(450)
    o = await pg.evaluate(INT)
    o['hoy_txt'] = await pg.evaluate(TXT, '#view')
    await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(300)
    o['tu_plan'] = await pg.evaluate(TXT, '#planCard')
    o['ysi'] = None
    if await pg.query_selector('#planCard [data-action=whatif]'):
        await pg.click('#planCard [data-action=whatif]'); await pg.wait_for_timeout(300)
        chips = await pg.evaluate("()=>[...document.querySelectorAll('[data-action=whatif][data-k]')].map(b=>b.dataset.k)")
        if 'extra' in chips:
            await pg.fill('#wAmt', str(monto)); await pg.wait_for_timeout(300); o['ysi'] = await pg.evaluate(TXT, '#wRes')
        else: o['ysi'] = 'sin extra: ' + ','.join(chips)
        await pg.evaluate("()=>closeSheet(true)")
    o['me_cayo'] = await pg.evaluate("()=>{if(!S.debts.some(d=>d.balance>.005))return null;shExtra();const s=document.querySelector('#xDebt');const v=s?s.options[s.selectedIndex].text:null;closeSheet(true);return v}")
    await pg.click('#nav [data-tab=progress]'); await pg.wait_for_timeout(300)
    o['progreso_int'] = await pg.evaluate(TXT, '#intCard')
    await pg.click('#nav [data-tab=today]'); await pg.wait_for_timeout(200)
    await pg.evaluate(JS_PASO, 5); await pg.wait_for_timeout(300)
    o['paso5'] = await pg.evaluate("()=>{const q=s=>{const e=document.querySelector(s);return e?e.textContent.replace(/\\s+/g,' ').trim():null};const c=document.querySelectorAll('.wz-top .wz-stat')[1];return {start:q('.wz-starts .wz-v'),endh:c?c.querySelector('.wz-h').textContent.trim():null,all:q('.wiz')}}")
    o['errores'] = errs; await ctx.close(); return o
async def main():
    estados = json.load(open(sys.argv[1])); out = []; vs = (sys.argv[3] if len(sys.argv) > 3 else 'orig,v3,v1,v2').split(',')
    bases = {v: servir(os.path.join(AQUI, 'app_' + v)) for v in vs}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for e in estados:
            r = dict(nombre=e['nombre'])
            for v in vs: r[v] = await correr(b, bases[v], e['st'], e.get('hoy', '2026-10-14'), e.get('monto', 15000))
            out.append(r); print(json.dumps({'nombre': e['nombre'], **{v: {k: r[v][k] for k in ('f5_short', 'bud1', 'm0', 'm1', 'more0', 'moreTo', 'target', 'Tm')} for v in vs}}, ensure_ascii=False), flush=True)
        await b.close()
    json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
if __name__ == '__main__': asyncio.run(main())
