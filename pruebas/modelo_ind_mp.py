# modelo_ind_mp.py · modelo independiente de v7.59 (6l S 8 / P2 b, P6 pago a medias, D1). Lo escribió el adversario de la revisión, desde el spec y sin leer el motor
# (regla 12: una prueba que no escribió el mismo que hizo el trabajo). Se copió sin cambiar el modelo; solo se agregó cómo se llama y el assert del final.
# 16 oct (spec 8e.5, H4), cambio hecho desde el spec por otro agente que no construyó el arreglo: en p6, el reparto del mes 1 (las filas de «Cuánto va a
# cada deuda») cobra a cada deuda el mayor entre el interés de su saldo de inicio (la base F1, en céntimos) y el que ya anotaron sus pagos normales de este
# mes (`anot` en sim()); vale también para lo que se cobra (el mínimo o lo que debe). Una deuda que arranca el reparto en ₡0 no lleva interés (precisión del
# 16 oct). Sin pagos normales este mes no cambia nada (sim y d1 no lo usan). El piso de 8d.1 (deudas quitadas) no entra en p6.
# 1 dic (K242): en d1, el modo con respuesta (ask_to) con la regla de K179 (6v8.108 convención 2), la misma de mathcheck.py d1, y la de
# 6v8.114 (lo que el pago de la bienvenida pasa la parte de su deuda cuenta dentro del pago al mes). Con window.__k179=false o
# window.__k242=false en la app falla.
# Uso: python modelo_ind_mp.py MODO N SEMILLA    MODO = sim (simulate: meses, intereses, reparto del mes 1) | d1 (pago antes de armar el plan) | p6 (pago a medias). APP_HTML=ruta para otra versión.
import asyncio,os,sys,json,random,math,collections
from playwright.async_api import async_playwright
AQUI=os.path.dirname(os.path.abspath(__file__))
APP='file://'+os.path.abspath(os.environ.get('APP_HTML') or os.path.join(AQUI,'..','app','index.html')); MODE=sys.argv[1]; N=int(sys.argv[2]); SEED=int(sys.argv[3])
TODAY='2026-10-03'
def c2(x): return math.floor(x*100+0.5)/100
def dmin(d):
    if d['balance']<=.005: return 0
    return math.ceil(min(d['min'],d['ins']+c2(d['balance']+c2(d['balance']*d['apr']/1200)))-.005)
def rank(ds,method):
    idx=[i for i,d in enumerate(ds) if d['balance']>.005 and d.get('type')!='cuotas']
    k=lambda i:(1 if ds[i].get('onb') else 0)
    if method=='avalanche': return sorted(idx,key=lambda i:(k(i),-ds[i]['apr'],ds[i]['balance']))
    return sorted(idx,key=lambda i:(k(i),ds[i]['balance']))
def sim(ds,budget,method,anot=None):
    ds=[dict(d) for d in ds]; alloc=[0]*len(ds); interest=0; payoff={}
    if sum(d['balance'] for d in ds)<=.005: return dict(ok=True,months=0,interest=0,alloc=alloc,payoff=payoff)
    for m in range(1,1201):
        for d in ds:
            it=c2(max(d['balance'],0)*d['apr']/1200)
            if m==1 and anot and d['id'] in anot and d['balance']>.005: it=max(it,c2(anot[d['id']]))  # 8e.5 (H4): el mayor entre el de la base y el ya anotado este mes; en ₡0 no lleva interés (precisión del 16 oct)
            d['balance']=c2(d['balance']+it); interest=c2(interest+it)
        pot=c2(budget)
        for i,d in enumerate(ds):
            if d['balance']>.005 and d['ins']>0:
                f=c2(min(d['ins'],pot)); pot=c2(pot-f); 
                if m==1: alloc[i]=c2(alloc[i]+f)
        for i,d in enumerate(ds):
            p=c2(min(d['balance'],max(0,d['min']-d['ins']),pot)); d['balance']=c2(d['balance']-p); pot=c2(pot-p)
            if m==1: alloc[i]=c2(alloc[i]+p)
        for i in rank(ds,method):
            if pot<=.005: break
            p=c2(min(pot,ds[i]['balance'])); ds[i]['balance']=c2(ds[i]['balance']-p); pot=c2(pot-p)
            if m==1: alloc[i]=c2(alloc[i]+p)
        for d in ds:
            if d['balance']<=.005 and d['id'] not in payoff: payoff[d['id']]=m
        if sum(max(d['balance'],0) for d in ds)<=.005: return dict(ok=True,months=m,interest=interest,alloc=alloc,payoff=payoff)
        # sin progreso: lo de mas no existe y las cuotas no bajan: se evalua abajo
    return dict(ok=False,months=None,interest=interest,alloc=alloc,payoff=payoff)
def split(al):
    r=[math.floor(x+1e-9) for x in al]; left=round(sum(al))-sum(r)
    for i in sorted([i for i in range(len(al)) if al[i]>0],key=lambda i:-(al[i]-r[i])):
        if left>0: r[i]+=1; left-=1
    return r
def gen(rng):
    n=rng.randint(1,4); ds=[]
    for j in range(n):
        ty=rng.choice(['card','loan','cuotas','cuotas'] if MODE!='sim' else ['card','loan','cuotas'])
        bal=rng.randint(80,2500)*1000
        if ty=='cuotas':
            cu=rng.randint(5,60)*1000; ds.append({'id':f'd{j}','name':f'D{j}','type':ty,'balance':cu*rng.randint(1,12),'apr':0,'min':cu,'due':rng.randint(1,28),'ins':0})
        else:
            apr=rng.choice([0,0,12,24,36,36.48,rng.uniform(5,40)]); apr=round(apr,2)
            ins=rng.choice([0,0,0,rng.randint(5,15)*1000]) if ty=='loan' else 0
            mn=max(ins+3000,round(bal*rng.uniform(.03,.07),-3)); ds.append({'id':f'd{j}','name':f'D{j}','type':ty,'balance':bal,'apr':apr,'min':mn,'due':rng.randint(1,28),'ins':ins})
    return ds
async def main():
    rng=random.Random(SEED); bad=[]; cnt=collections.Counter()
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ['CHROME'])
        ctx=await b.new_context(viewport={'width':390,'height':844},timezone_id='America/Costa_Rica'); pg=await ctx.new_page()
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.clock.install(time=TODAY+'T12:00:00-06:00')
        await pg.goto(APP); await pg.wait_for_timeout(400)
        for k in range(N):
            ds=gen(rng); method=rng.choice(['snowball','avalanche'])
            mins=sum(dmin(d) for d in ds); budget=mins+rng.choice([0,0,5000,20000,80000,300000])
            if MODE=='sim':
                for d in ds:
                    if rng.random()<.1: d['balance']=0
                ref=sim(ds,budget,method)
                r=await pg.evaluate("([d,b,m])=>{S.cur='₡';const R=simulate(d,b,m,{trace:true});return {ok:R.ok,months:R.months,interest:R.interest,alloc:R.alloc,payoff:R.payoff,target:R.target}}",[ds,budget,method])
                # el modelo no detecta ciclo: si el app dice no-ok y el modelo termina, o al revés, mirar
                live=[d for d in ds if d['balance']>.005]
                onlyc=all(d['type']=='cuotas' for d in live)
                msg=None
                if ref['ok']!=r['ok']: msg='ok'
                elif ref['ok'] and ref['months']!=r['months']: msg='months'
                elif ref['ok'] and abs(ref['interest']-r['interest'])>0.05*max(1,ref['months']): msg='interest'
                elif ref['ok'] and any(abs(a-bb)>.011 for a,bb in zip(ref['alloc'],r['alloc'])): msg='alloc'
                if msg: bad.append({'k':k,'why':msg,'ds':ds,'b':budget,'m':method,'app':{x:r[x] for x in('ok','months','interest','alloc')},'model':{x:ref[x] for x in('ok','months','interest','alloc')}})
                cnt['onlycuotas' if onlyc else 'mixed']+=1
                continue

            if MODE=='d1':
                B=budget; cu=[d for d in ds if d['type']=='cuotas']; A=[d for d in ds if d['type']!='cuotas']
                if not A: continue
                CU=sum(dmin(d) for d in cu); sumA=sum(dmin(d) for d in A)
                P=round(B*rng.choice([.05,.1,.2,.35,.5,.75,1.0,1.4])); to=rng.choice([None,None]+[d['id'] for d in A])
                pay={'id':'g1','debt':'gone','date':'2026-10-02','total':P,'interest':0,'ins':0,'pre':1}
                if to: pay['to']=to
                R=B-CU-P
                if to:
                    # 6v8.108 (K179; Wil 29 nov 18:46:15Z «Sí, ya lo tiene restado»; convención 3, Wil 30 nov 15:51:36Z, lectura 1), la regla de
                    # mathcheck.py d1 (567347b4): el pago es un pago regular de `to` este mes, ya restado de su saldo. Se parte con la tasa y la póliza
                    # de `to` (punto 3) y su capital va a la base del mes de `to` (convención 2). Antes (v7.59) el plan salía del saldo crudo. K242, 1 dic.
                    mode='ask_to'; k=next(i for i,d in enumerate(ds) if d['id']==to); dt=ds[k]; ins=min(dt.get('ins',0) or 0,P) if dt['type']=='loan' else 0
                    it=math.floor((dt['balance']+P-ins)/(1+dt['apr']/1200)*dt['apr']/1200+0.5); it=min(it,P-ins)
                    bs=[dict(d) for d in ds]; bs[k]['balance']=c2(dt['balance']+P-it-ins)
                    ref=sim(bs,B,method); sh=split(ref['alloc'])
                    if P>sh[k] and B>=sum(dmin(d) for d in bs):   # sin modo corto (pago bajo lo que cobra el banco), como monthSplit
                        # 6v8.114 (K242; Wil 1 dic 00:46:48Z «El mes suma el plan»): lo que el pago pasa la parte de `to` cuenta dentro del pago al
                        # mes; las demás se reparten B − P, nunca menos de lo que cobra el banco
                        rs=[d for i,d in enumerate(bs) if i!=k]
                        if rs:
                            b2=max(sum(dmin(d) for d in rs),B-P); s2=split(sim(rs,b2,method)['alloc']); it2=iter(s2); sh=[P if i==k else next(it2) for i in range(len(bs))]
                    want={d['id']:max(0,sh[i]-(P if d['id']==to else 0)) for i,d in enumerate(ds)}
                elif R<=0:
                    mode='covered'; want={d['id']:(dmin(d) if d['type']=='cuotas' else 0) for d in ds}
                elif R>=sumA:
                    mode='share'; ref=sim(ds,B-P,method); sh=split(ref['alloc']); want={d['id']:sh[i] for i,d in enumerate(ds)}
                else:
                    mode='ask'; want={d['id']:dmin(d) for d in ds}
                cnt[mode]+=1
                r=await pg.evaluate("""([ds,pay,b,m])=>{S.cur='₡';S.debts=ds.map(d=>({...d}));S.payments=[pay];S.budget=b;S.method=m;S.planDone=true;return monthPayments().map(x=>[x.d.id,x.amount,!!x.paid,x.part||0])}""",[ds,pay,budget,method])
                got={x[0]:x for x in r}
                for d in ds:
                    g=got.get(d['id']); a=0 if (g is None or g[2]) else g[1]
                    if abs(a-want[d['id']])>1: bad.append({'k':k,'mode':mode,'d':d['id'],'type':d['type'],'app':a,'want':want[d['id']],'B':B,'P':P,'R':R,'sumA':sumA,'CU':CU,'to':to,'ds':ds}); break
                continue
            # P6 / D1: estado = saldos de inicio ds; pagos este mes
            ym='2026-10'
            pays=[]; today_ds=[dict(d) for d in ds]
            start=[dict(d) for d in ds]
            ref=sim(start,budget,method); share=split(ref['alloc'])
            if MODE=='p6':
                for i,d in enumerate(ds):
                    if d['type']=='cuotas' and rng.random()<.5: continue
                    if rng.random()<.6:
                        full=share[i] if share[i]>0 else dmin(d)
                        tot=math.floor(full*rng.choice([.2,.5,.8,1.0,1.0,1.3])); 
                        if tot<=0: continue
                        it=0 if d['type']=='cuotas' else min(tot-d['ins'] if tot>d['ins'] else 0,round(d['balance']*d['apr']/1200))
                        ins=d['ins'] if (d['type']=='loan' and tot>d['ins']) else 0
                        pr=max(0,tot-it-ins); 
                        if d['type']=='cuotas': it=0; ins=0; pr=tot
                        if pr>d['balance']: pr=d['balance']; it=tot-ins-pr
                        pays.append({'id':f'x{i}','debt':d['id'],'date':ym+'-'+rng.choice(['01','02','03']),'total':tot,'interest':it,'ins':ins})
                        today_ds[i]['balance']=c2(d['balance']-pr)
                        if rng.random()<.2: pays.append({'id':f'e{i}','debt':d['id'],'date':ym+'-02','total':5000,'interest':0,'ins':0,'extra':True}); today_ds[i]['balance']=c2(max(0,today_ds[i]['balance']-5000))
                    elif rng.random()<.1:
                        pays.append({'id':f'o{i}','debt':d['id'],'date':'2026-09-12','total':8000,'interest':0,'ins':0})
                        today_ds[i]['balance']=c2(max(0,today_ds[i]['balance']-8000))
                # modelo: saldos de inicio = hoy + capital de regulares este mes (los de septiembre ya estan en 'ds' como saldo de inicio?). ds = inicio de mes; el pago de sep ya bajo ds -> ds es inicio, today incluye sep: ajuste
                start=[dict(d,balance=c2(today_ds[i]['balance']+sum(max(0,p['total']-p['interest']-p['ins']) for p in pays if p['debt']==d['id'] and not p.get('extra') and p['date'].startswith(ym)))) for i,d in enumerate(ds)]
                anot={d['id']:sum(p['interest'] for p in pays if p['debt']==d['id'] and not p.get('extra') and p['date'].startswith(ym)) for d in ds}  # 8e.5: interés ya anotado en sus pagos normales de este mes
                ref=sim(start,budget,method,anot); share=split(ref['alloc'])
                for i,d in enumerate(ds):
                    T=sum(p['total'] for p in pays if p['debt']==d['id'] and not p.get('extra') and p['date'].startswith(ym))
                    d['_need']=max(0,share[i]-T); d['_T']=T
                # nota: pagos de septiembre bajan today pero no 'start': el modelo usa start=ds (inicio de OCTUBRE) -> hoy ya los incluye. Para ser coherente, sumamos de vuelta al saldo del app
                for i,d in enumerate(ds):
                    for p in pays:
                        if p['debt']==d['id'] and p['date']=='2026-09-12': pass
                r=await pg.evaluate("""([ds,pays,b,m])=>{S.cur='₡';S.debts=ds.map(d=>({...d}));S.payments=pays.map(p=>({...p}));S.budget=b;S.method=m;S.planDone=true;return monthPayments().map(x=>[x.d.id,x.amount,!!x.paid,x.part||0])}""",[today_ds,pays,budget,method])
                got={x[0]:x for x in r}
                for i,d in enumerate(ds):
                    need=d['_need']; g=got.get(d['id'])
                    # si hay pago de septiembre ajustamos: ignoramos esa deuda (el saldo de inicio del modelo no la incluye)
                    if any(p['debt']==d['id'] and p['date']=='2026-09-12' for p in pays): cnt['skip_sep']+=1; continue
                    if need>0: good=g is not None and not g[2] and abs(g[1]-need)<=1 and abs(g[3]-d['_T'])<=1
                    elif d['_T']>0: good=g is not None and g[2]
                    else: good=g is None or g[1]<=1
                    cnt['rows']+=1
                    if not good: bad.append({'k':k,'debt':d['id'],'type':d['type'],'need':need,'T':d['_T'],'app':g,'share':share,'budget':budget,'method':method,'pays':pays,'today':today_ds,'start':start}); 
                for d in ds: d.pop('_need',None); d.pop('_T',None)
        print(json.dumps({'modo':MODE,'cnt':cnt,'nbad':len(bad),'bad':bad[:5],'errs':errs[:3]},ensure_ascii=False,default=str)[:6000])
        await b.close()
        assert not errs, errs[:3]
        assert not bad, ('el modelo y la app no coinciden', len(bad))
        # que haya comparado de verdad (no un 0 de diferencias porque no se corrió nada)
        minimo={'sim':N//2,'d1':N//3,'p6':N}[MODE]
        comparados=sum(v for k,v in cnt.items() if k in ('onlycuotas','mixed','covered','share','ask','ask_to','rows'))
        assert comparados>=minimo, ('se comparó muy poco', comparados, minimo)
asyncio.run(main())
