"""K104 (spec 116-Q56, arreglo del 29 nov): montos al azar alrededor del cambio de modo de «¿A qué deuda fue?» (ask → share).
La escribió quien construye (Constructor), no un revisor. Para cada escenario al azar (1 a 3 deudas, un pago de la bienvenida de este mes
que se reparte, la respuesta a la primera deuda) abre Armá tu plan hasta el paso 5 y mide en la página:
  m1 · lo que se busca no se rompe al subir el monto: con X1 < X2, si X1 deja todo en cero este mes, X2 también (rejilla de 300 montos más
       los bordes del cambio de modo, cada uno con el estado que quedaría guardado con él);
  m2 · lo que se debe (wizOwed) cumple y uno menos no: f(g) y no f(g − 1);
  m3 · el paso 2 y el paso 5 dicen la misma fecha con el mismo monto: la del paso 2 (eq, con el monto escrito) contra la del paso 5 con ese
       monto ya guardado, para g, g − 1 y 6 montos al azar.
Uso: APPDIR=<app> N=40 SEMILLA=1 python3 v7116/k104_azar.py. MUTANTE=1 (window.__v8K104=false, lo de antes) tiene que fallar en m2 o m3.
"""
import asyncio, json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa
import _campos as K  # noqa
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
RELOJ = '2026-11-13T10:00:00-06:00'
N = int(os.environ.get('N', '40')); SEMILLA = int(os.environ.get('SEMILLA', '1'))
INIT = ('window.__v8K104=false',) if os.environ.get('MUTANTE') == '1' else ()

MEDIR = r"""()=>{const W=wizAll(),mt=wiz.method||S.method||'snowball',m=wizMins(W),b0=wiz.budget;
 const f=X=>endsNow(W,X,mt,{to:window.__v8K104!==false?wizToAt(X):wizTo()});
 const g=wizOwed(Math.max(0,5000000-0));
 const D0=d1State(W,b0),cuo=W.reduce((a,d)=>a+(d.type==='cuotas'?dueMin(d):0),0),sumA=D0.A.reduce((a,d)=>a+dueMin(d),0),lo=D0.P+cuo,hi=lo+sumA;
 const top=Math.max(g||0,hi)+5000;const xs=new Set();for(let i=0;i<=300;i++)xs.add(Math.round(top*i/300));
 [lo-1,lo,lo+1,hi-1,hi,hi+1,(g||0)-1,(g||0),(g||0)+1].forEach(x=>{if(x>=0)xs.add(x)});
 const L=[...xs].sort((a,b)=>a-b).map(x=>[x,f(x),d1State(W,x).mode]);
 let roto=null,visto=null;for(const [x,v,md] of L){if(v&&visto==null)visto=x;if(!v&&visto!=null&&!roto)roto={verdadero:visto,falso:x,modo:md};}
 const lab=X=>{const R=simulate(W,X,mt);if(!R.ok)return null;const mp=wizMP(W,X,mt);const e=planEndQ(W,X,mt,R,mp,{to:window.__v8K104!==false?wizToAt(X):wizTo()});return monthsLabel(e.m,e.sh);};
 const lab5=X=>{const keep=wiz.budget;wiz.budget=X;try{const R=simulate(W,X,mt);if(!R.ok)return null;const mp=monthPayments(W,X,mt,{to:wizTo()});const e=planEndQ(W,X,mt,R,mp,{to:wizTo()});return monthsLabel(e.m,e.sh);}finally{wiz.budget=keep;}};
 const prueba=[g,g-1].filter(x=>x>0);for(let i=0;i<6;i++)prueba.push(Math.round(lo+Math.random()*(top-lo)));
 const m3=prueba.map(x=>({x,paso2:lab(x),paso5:lab5(x)}));
 return {g,lo,hi,modo0:D0.mode,P:D0.P,m1:roto,m2:g==null?null:{fg:f(g),fg1:f(g-1)},m3,n:L.length};}"""


def escenario(r):
    nd = r.randint(1, 3); ds = [C.deuda('o', 'Todas mis deudas', 'loan', 1, 1, 15, apr=20, onb=True)]; mins = 0; tot = 0
    for i in range(nd):
        ty = r.choice(['card', 'loan']); bal = r.randint(20, 2000) * 1000; mn = r.randint(5, 80) * 1000
        ins = r.choice([0, 0, r.randint(1, 8) * 1000]) if ty == 'loan' else 0
        if ty == 'loan' and ins >= mn: ins = 0
        ds.append(C.deuda('abc'[i], f'Deuda {i+1}', ty, bal, mn, r.randint(1, 28), apr=r.choice([0, 12, 24, 36, 48]), ins=ins)); mins += mn; tot += bal
    P = max(1000, round(mins * r.uniform(0.2, 0.8) / 1000) * 1000)   # como caso_d1: el pago de la bienvenida, menos que los mínimos
    ds[0]['balance'] = tot - P; ds[0]['min'] = mins                   # la deuda de la bienvenida ya bajó con ese pago
    e = C.estado(ds, [dict(C.pago('x1', 'o', '2026-11-03', P, interest=0), pre=1)], budget=mins, salary=1500000)
    e['planDone'] = False
    return e


async def avanzar(pg):
    for _ in range(14):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if await pg.locator('#view [data-action=wiz-pre]').count():
            await pg.locator('#view [data-action=wiz-pre]').first.click(); await C.esperar(pg, 500); continue
        if st == 5 and await pg.locator('#view [data-action=wiz-finish]').count():
            return True
        if await pg.locator('.wiz [data-action=wiz-use-need]').count():   # el pago no alcanza: «Usar {need}», como haría la persona
            await pg.locator('.wiz [data-action=wiz-use-need]').first.click(); await C.esperar(pg, 400)
        if st == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
            await pg.locator('.wiz [data-action=wiz-choose]').first.click(); await C.esperar(pg, 400); continue
        nx = pg.locator('.wiz [data-action=wiz-next]')
        if not await nx.count():
            return False
        await nx.first.click(); await C.esperar(pg, 400)
    return False


async def main():
    r = random.Random(SEMILLA); malos = []; malos_llegar = []; cuenta = {'escenarios': 0, 'con_pregunta': 0, 'm1': 0, 'm2': 0, 'm3': 0, 'sin_llegar': 0}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
        for i in range(N):
            e = escenario(r)
            ctx, pg, errs = await C.abrir(b, e, reloj=RELOJ, init=INIT)
            await K.ev(pg, "()=>{closeSheet(true);wiz=null;wizOpen()}", 500)
            ok = await avanzar(pg); cuenta['escenarios'] += 1
            if not ok:
                cuenta['sin_llegar'] += 1
                por = await pg.evaluate("()=>({paso:wiz&&wiz.step,botones:[...document.querySelectorAll('.wiz [data-action], #view [data-action]')].map(x=>x.dataset.action).slice(0,8)})")
                malos_llegar.append({'i': i, **por}); await ctx.close(); continue
            pre = await pg.evaluate("()=>!!(wiz&&wiz.preTo)")
            cuenta['con_pregunta'] += pre
            if not pre:
                await ctx.close(); continue
            M = await pg.evaluate(MEDIR)
            fallo = []
            if M['m1']: fallo.append('m1'); cuenta['m1'] += 1
            if M['m2'] and not (M['m2']['fg'] and not M['m2']['fg1']): fallo.append('m2'); cuenta['m2'] += 1
            if any(x['paso2'] != x['paso5'] for x in M['m3']): fallo.append('m3'); cuenta['m3'] += 1
            if errs: fallo.append('errores_consola')
            if fallo:
                malos.append({'i': i, 'fallo': fallo, 'M': M, 'errores': errs[:3]})
            await ctx.close()
        await b.close()
    print(json.dumps({'resumen': 'v7116/k104_azar.py', 'N': N, 'semilla': SEMILLA, 'cuenta': cuenta, 'fallan': malos[:6], 'n_fallan': len(malos), 'sin_llegar': malos_llegar[:6]}, ensure_ascii=False, default=str))
    assert cuenta['con_pregunta'] >= N // 2, 'pocos escenarios con la pregunta: ' + json.dumps(cuenta)
    assert not malos, 'k104_azar falla en %d de %d' % (len(malos), cuenta['con_pregunta'])

asyncio.run(main())
