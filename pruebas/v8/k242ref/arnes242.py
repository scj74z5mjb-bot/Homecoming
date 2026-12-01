# arnes242.py · Revisión · K242 («El mes suma el plan», Wil 1 dic 00:46:48Z): compara las filas de «Pagos de este mes» de la app con ref242.py
# en estados al azar con un pago de la bienvenida con respuesta (to), y lee la pantalla en los casos fijos de k97.
# Uso: APPDIR=<carpeta app> N=200 SEMILLA=1 [K242=0|banco|cero] [SOLO=fijos|azar] python3 arnes242.py
# K242=0 usa la referencia sin K242 (la app de antes); banco o cero, la regla de 6v8.114 con el punto 4 en cada lectura (tarjeta del 1 dic 00:54Z).
import asyncio, json, os, sys, random, collections, math
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI); sys.path.insert(0,os.environ['C116'])
import ref242 as R, _c116 as C, terminas_k97 as TK
from playwright.async_api import async_playwright
APPDIR=os.environ['APPDIR']; N=int(os.environ.get('N','100')); SEM=int(os.environ.get('SEMILLA','1')); SOLO=os.environ.get('SOLO','fijos,azar').split(',')
APAGAR=os.environ.get('APAGAR')=='1'
K242={'0':None,'banco':'banco','cero':'cero'}[os.environ.get('K242','0')]   # 6v8.114: None antes de K242; punto 4 en sus dos lecturas
RELOJ='2026-11-13T10:00:00-06:00'; YM='2026-11'
def gen(rng):
    cur=rng.choice(['₡','₡','₡','$']); f=1 if cur=='₡' else 1/500
    n=rng.randint(2,4); ds=[]
    for j in range(n):
        ty=rng.choice(['card','loan','cuotas']) if j else rng.choice(['card','loan'])
        bal=round(rng.randint(80,2500)*1000*f,2 if cur=='$' else 0)
        if ty=='cuotas':
            cu=round(rng.randint(5,60)*1000*f,2 if cur=='$' else 0); ds.append(dict(id=f'd{j}',name=f'D{j}',type=ty,balance=round(cu*rng.randint(1,12),2),apr=0,min=cu,due=rng.randint(1,28),ins=0))
        else:
            apr=round(rng.choice([0,12,24,36,36.48,rng.uniform(5,40)]),2)
            ins=round(rng.choice([0,0,rng.randint(5,15)*1000*f]),2) if ty=='loan' else 0
            mn=round(max(ins+3000*f,bal*rng.uniform(.03,.07)),0 if cur=='₡' else 2)
            ds.append(dict(id=f'd{j}',name=f'D{j}',type=ty,balance=bal,apr=apr,min=mn,due=rng.randint(1,28),ins=ins))
    A=[d for d in ds if d['type']!='cuotas']; to=rng.choice(A)['id']
    mins=sum(R.dmin(d) for d in ds); budget=round(mins+rng.choice([0,5000,20000,80000,300000])*f,0 if cur=='₡' else 2)
    P=round(budget*rng.choice([.1,.2,.35,.5,.75,1.0,1.4]),0 if cur=='₡' else 2)
    pays=[dict(id='g1',debt='gone',date=YM+'-02',total=P,interest=0,ins=0,pre=1,to=to)]
    for d in ds:  # a veces un pago normal de este mes (también a la deuda de la respuesta: 6v8.108 conv. 6, B con otro pago)
        if rng.random()<.2:
            tot=round(R.dmin(d)*rng.choice([.5,1,1.5]),0 if cur=='₡' else 2)
            it=0 if d['type']=='cuotas' else min(max(0,tot-d['ins']),R.est(d['balance'],d['apr'],cur)); ins=d['ins'] if d['type']=='loan' and tot>d['ins'] else 0
            pr=max(0,tot-it-ins)
            if pr>d['balance']: continue
            pays.append(dict(id='r'+d['id'],debt=d['id'],date=YM+'-0'+str(rng.randint(3,9)),total=tot,interest=it,ins=ins)); d['balance']=round(d['balance']-pr,2)
    return cur,ds,pays,budget,rng.choice(['snowball','avalanche'])
async def leer(pg,est):
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[C.KEY,json.dumps(est,ensure_ascii=False)])
    await pg.reload(); await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}"); await pg.wait_for_timeout(250)
    return await pg.evaluate("()=>({rows:monthPayments().map(x=>[x.d.id,x.amount,!!x.paid,x.part||0,x.paidTotal||0]),debts:S.debts.map(d=>[d.id,d.balance]),budget:S.budget})")
def comparar(app,ref,cur):
    tol=0; malos=[]; got={r[0]:r for r in app['rows']}  # las filas son enteras también en dólares; desde la revisión xhigh (m1), sin tolerancia
    for k,(pide,T,share) in ref.items():
        g=got.get(k); a=0 if (g is None or g[2]) else g[1]
        if abs(a-pide)>tol: malos.append(dict(d=k,app=a,ref=pide,T=T,share=share,fila=g))
    return malos
# (nombre, plan, «Ya pagué» en vez de la bienvenida, pago): los del spec 6v8.114 punto 9; ₡217,001 abre el tramo del punto 4 (la directora pidió medirlo a las 00:58Z);
# ₡400,000 es el ejemplo de la tarjeta del piso (cmsg_0133ZathTTJuAGqCPyYETvPG5uFnzRGne7tkpkNHw4h2yd; voto de Wil 01:37:28Z)
FIJOS=[('k97-300',300000,False,203500),('k97-407',407000,False,203500),('control-ya-pague-300',300000,True,203500),('control-ya-pague-407',407000,True,203500),
       ('k97-300-p217000',300000,False,217000),('k97-300-p217001',300000,False,217001),('k97-300-p400000',300000,False,400000)]
# Casos del revisor independiente (xhigh, 1 dic, sonda_q6.py): los dos del punto 5 (el ejemplo del spec y uno con el «Ya pagué» que solo ya pasa la
# parte, que mata al mutante «sin tope») y dos pagos de la bienvenida a deudas distintas (la repetición del punto 3). Sin «Terminás» esperado.
def _pre(i,tot,to): return dict(id=i,debt='gone',date=YM+'-02',total=tot,interest=0,ins=0,pre=1,to=to)
def _reg(i,debt,tot): return dict(id=i,debt=debt,date=YM+'-05',total=tot,interest=0,ins=0)
def _p5(bal,ya): return ([dict(id='d',name='Prestamo',type='loan',balance=bal,apr=0,min=100000,due=10,ins=0),dict(id='x',name='X',type='card',balance=500000,apr=0,min=20000,due=12,ins=0)],
                         [_reg('r1','d',ya),_pre('g1',80000,'d')])
OTROS=[('punto5-spec',)+_p5(1870000,50000)+(300000,),('punto5-normales-solos',)+_p5(1770000,150000)+(300000,),
       ('dos-bienv-distintas',[dict(id='a',name='A',type='card',balance=300000,apr=30,min=15000,due=3,ins=0),dict(id='b',name='B',type='card',balance=800000,apr=36,min=40000,due=9,ins=0),
         dict(id='c',name='C',type='card',balance=600000,apr=24,min=30000,due=20,ins=0)],[_pre('g1',150000,'b'),_pre('g2',25000,'a')],200000)]
def k97(bud,regular,P=203500):
    ds=[dict(id='d0',name='D0',type='card',balance=500000,apr=32.96,min=26000,due=1,ins=0),dict(id='d1',name='D1',type='card',balance=465000,apr=36,min=24000,due=8,ins=0),
        dict(id='d2',name='D2',type='cuotas',balance=114000,apr=0,min=57000,due=25,ins=0)]
    p=dict(id='r1',debt='d1',date=YM+'-02',total=P,interest=19471,ins=0) if regular else dict(id='g1',debt='gone',date=YM+'-02',total=P,interest=0,ins=0,pre=1,to='d1')
    return ds,[p]
async def pantalla(pg):
    out={}
    await C.ir(pg,'debts'); out['termina']=await pg.evaluate("()=>{const m=(document.getElementById('view').innerText||'').match(/Terminás[^.]*\\./);return m?m[0]:null}")
    out['deudas']=await pg.evaluate("()=>{const c=document.getElementById('splitCard');return c?[...c.querySelectorAll('.wz-row')].map(b=>(b.innerText||'').replace(/\\s+/g,' ').trim()):null}")
    await C.ir(pg,'today'); n=await pg.evaluate("()=>{const e=document.querySelector('#view [data-action=month]');if(!e)return 0;e.click();return 1}"); await pg.wait_for_timeout(600)
    out['hoja_mes']=(await pg.evaluate("()=>{const s=document.querySelector('#sheet.open');return s?s.innerText:''}"))[:260].replace('\n',' | ') if n else None
    await C.ir(pg,'savings'); out['tu_plata']=(await pg.evaluate("()=>document.getElementById('view').innerText"))[:110].replace('\n',' | ')
    # Progreso, «Con tu plan te ahorrás»: solo se guarda, no se compara (no hay cuenta aparte; ver INFORME.md, f5Base)
    await C.ir(pg,'progress'); out['te_ahorras']=await pg.evaluate("()=>{const L=(document.getElementById('view').innerText||'').split('\\n');const i=L.findIndex(l=>l.trim()==='Con tu plan te ahorrás');return i<0?null:L[i+1]}")
    return out
async def main():
    res={'app':APPDIR,'k242':K242,'fijos':{},'azar':None}; total=0; fallas=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ['CHROME'])
        # APAGAR=1: la app con window.__k242=false (6v8.114 punto 10), para ver que el interruptor vuelve a lo de antes
        ctx,pg,errs=await C.abrir(b,C.estado([],[]),reloj=RELOJ,carpeta=APPDIR,init=(('window.__k242=false;',) if os.environ.get('APAGAR')=='1' else ()))
        dump=open(os.environ['DUMP'],'w') if os.environ.get('DUMP') else None
        res['md5']=__import__('hashlib').md5(open(os.path.join(APPDIR,'index.html'),'rb').read()).hexdigest()
        if 'fijos' in SOLO:
            for nom,bud,reg,P in FIJOS:
                ds,pays=k97(bud,reg,P); est=C.estado(ds,pays,budget=bud,method='snowball',salary=900000,essentials=400000); est['lang']='es'; est['theme']='light'
                app=await leer(pg,est); ref=R.filas(ds,pays,bud,'snowball',YM,'₡',K242); m=comparar(app,ref,'₡'); total+=1
                if m: fallas.append(dict(caso=nom,malos=m))
                pan=await pantalla(pg)
                # «Terminás»: contra la cuenta aparte del revisor (terminas_k97.py); con APAGAR=1, la de sin K242
                tk=os.environ.get('TERM_K242'); tk=(not APAGAR) if tk is None else tk=='1'   # TERM_K242=0|1 fuerza la cuenta de un modo (para ver fallar la comparación)
                NT=TK.esperado(bud,P,tk,reg); okT=pan["termina"]==f"Terminás todo en unos {NT} meses."   # NT, no N: N es el número de estados al azar
                if not okT: fallas.append(dict(caso=nom,termina=pan['termina'],esperado=NT))
                res['fijos'][nom]=dict(ok=not m and okT,P=P,plan=bud,ref={k:v[0] for k,v in ref.items()},app=app['rows'],pide_suma_ref=sum(v[0] for v in ref.values()),pagado=sum(v[1] for v in ref.values()),termina_esperado=NT,pantalla=pan)
            for nom,ds,pays,bud in OTROS:
                est=C.estado(ds,pays,budget=bud,method='snowball',salary=900000,essentials=400000); est['lang']='es'; est['theme']='light'
                app=await leer(pg,est); ref=R.filas(ds,pays,bud,'snowball',YM,'₡',K242); m=comparar(app,ref,'₡'); total+=1
                if m: fallas.append(dict(caso=nom,malos=m))
                res['fijos'][nom]=dict(ok=not m,plan=bud,ref={k:v[0] for k,v in ref.items()},app=app['rows'])
        if 'azar' in SOLO:
            rng=random.Random(SEM); cnt=collections.Counter(); ej=[]
            for k in range(N):
                cur,ds,pays,bud,met=gen(rng)
                est=C.estado(ds,pays,budget=bud,method=met,cur=cur,salary=900000 if cur=='₡' else 1800); est['lang']='es'; est['theme']='light'
                app=await leer(pg,est)
                if dump: dump.write(json.dumps(dict(k=k,cur=cur,met=met,bud=bud,ds=ds,pays=pays,app=app),ensure_ascii=False)+'\n')
                if [x[1] for x in app['debts']]!=[d['balance'] for d in ds]: cnt['saldo_cambiado_al_cargar']+=1
                ref=R.filas(ds,pays,bud,met,YM,cur,K242); m=comparar(app,ref,cur); total+=1; cnt[cur]+=1; cnt[met]+=1
                if any(v[1]>v[2] for v in ref.values()): cnt['alguna_pagada_de_mas']+=1
                if m: fallas.append(dict(caso=f'azar{k}',malos=m)); cnt['malos_'+cur]+=1; ej.append(dict(k=k,cur=cur,met=met,bud=bud,ds=ds,pays=pays,malos=m)) if len(ej)<6 else None
            res['azar']=dict(n=N,semilla=SEM,cuenta=cnt,ejemplos=ej)
        res['errs']=errs[:3]; res['apagar']=os.environ.get('APAGAR')=='1'; await b.close()
        if dump: dump.close()
    res['resumen']=f'{total-len({f["caso"] for f in fallas})} de {total}'   # un caso que falla en filas y en «Terminás» cuenta una vez
    print(json.dumps(res,ensure_ascii=False,default=str,indent=1)); sys.exit(1 if fallas or errs else 0)
asyncio.run(main())
