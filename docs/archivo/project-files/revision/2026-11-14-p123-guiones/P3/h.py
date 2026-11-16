# P3 · utilidades: servir una copia de la app y abrirla en Chromium con reloj fijo y un estado
import os, re, json, random, shutil, tempfile, threading, functools
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
AQUI = os.path.dirname(os.path.abspath(__file__))
APP_ORIG = os.path.join(AQUI, '..', 'tree', 'app', 'index.html')
APP_FIX = os.path.join(AQUI, 'appfix', 'index.html')
HOY = '2026-10-14'

def servir(app):
    carpeta = tempfile.mkdtemp(prefix='p3-'); shutil.copytree(os.path.dirname(app), carpeta, dirs_exist_ok=True); shutil.copyfile(app, os.path.join(carpeta, 'index.html'))
    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    while True:
        port = random.randint(20000, 60000)
        try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=carpeta)); break
        except OSError: continue
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    key = re.search(r"const KEY='([^']+)'", open(app, encoding='utf8').read()).group(1)
    return f'http://127.0.0.1:{port}', key, carpeta

def estado(debts, budget, method, payments, lang='es'):
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30,
            'budget': budget, 'method': method, 'planDone': True, 'debts': debts, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': payments,
            'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}

async def abrir(b, base, key, st, cuando=HOY):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    await pg.clock.install(time=cuando + 'T10:00:00-06:00'); await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [key, json.dumps(st)]); await pg.goto(base + '/index.html'); await pg.wait_for_timeout(450)
    return ctx, pg

async def recargar(pg):
    await pg.reload(); await pg.wait_for_timeout(450)

# lo que miramos: las partes de «Cuánto va» (monthPayments) y las de F5 A (f5Base), y lo que se ve
PARTES = """()=>{const g=goneSum(S.debts,S.budget),B=monthBase(S.debts),I=recInt(S.debts),b1=bud1(B,S.budget,g),f5=monthSplit(B,b1,S.method,I),
 mpb=Math.max(0,Math.round(S.budget)),mpS=monthSplit(B,mpb,S.method,I),mp=monthPayments(),E=f5Base(S.debts,S.budget,S.method,g);
 return {budget:S.budget,g,bud1:b1,f5:f5.short?null:f5.amount,f5x:f5.x,f5cl:f5.clears,mpSplit:mpS.short?null:mpS.amount,mpx:mpS.x,mpcl:mpS.clears,
  rows:mp.map(x=>({id:x.d.id,name:x.d.name,amount:x.amount,part:x.part,plan:x.plan,paid:!!x.paid,clears:!!x.clears})),
  E:E.map(d=>({id:d.id,bal:d.balance,xc:d.xc||0})),B:B.map(d=>d.balance),hoy:S.debts.map(d=>d.balance)}}"""
VISIBLE = """()=>{const q=s=>{const e=document.querySelector(s);return e?e.innerText.replace(/\\s+/g,' ').trim():null};
 const P=plan(),mp=monthPayments(),e=planEndQ(S.debts,S.budget,S.method,P,mp),tg=targetDebt(),mt=moreTo(S.debts,S.budget,S.method);
 return {planCard:q('#planCard'),mes:e.m+e.sh,target:tg?tg.name:null,moreTo:mt.map(i=>S.debts[i].name)}}"""
PASO5 = "n=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<n;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose][data-m='+S.method+']')||document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}return wiz&&wiz.step}"
LEER5 = "()=>{const e=document.querySelector('.wiz');return e?e.innerText.replace(/\\s+/g,' ').trim():null}"
EXTRA = "()=>{if(!S.debts.some(d=>d.balance>.005))return null;shExtra();const s=document.querySelector('#xDebt');const v=s?s.options[s.selectedIndex].text:null;closeSheet(true);return v}"
