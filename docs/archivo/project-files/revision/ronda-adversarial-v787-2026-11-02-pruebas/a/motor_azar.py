"""Area 1: simulate() de la app contra sim() de mathcheck.py con entradas al azar adversas (semilla fija).
Uso: CHROME=... python3 motor_azar.py [N_por_familia]  -> motor_azar.log y motor_azar.json"""
import asyncio, json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ref
from playwright.async_api import async_playwright
W=os.path.dirname(os.path.abspath(__file__))
APP='file://'+os.path.join(W,'app','index.html')
CHROME=os.environ.get('CHROME')
SEED=int(os.environ.get('SEED','20261102'))
N=int(sys.argv[1]) if len(sys.argv)>1 else 300
rnd=random.Random(SEED)
APRS=[0,0.01,36.48,30.11,51.51,36.47,36.49,51.5,12,18,24,99.99,150]
def r_apr():
    return rnd.choice(APRS) if rnd.random()<.7 else round(rnd.uniform(0,60),2)
def r_bal(fam):
    if fam=='tiny': return rnd.choice([rnd.randint(1,100), round(rnd.uniform(0.01,100),2)])
    if fam=='huge': return rnd.choice([rnd.randint(1,99)*10**9, rnd.randint(10**10,10**11), 999999999999])
    if fam=='usd': return round(rnd.uniform(1,40000),2)
    return rnd.choice([rnd.randint(1,3000)*1000, rnd.randint(1,40)*250000, rnd.randint(1000,99999)])
def debt(j,fam,force=None):
    ty=rnd.choice(['card','loan','loan','card','cuotas'] if fam!='nocuotas' else ['card','loan'])
    if force: ty=force
    if ty=='cuotas':
        q=rnd.randint(5,60)*1000 if fam!='usd' else round(rnd.uniform(10,300),2); left=rnd.randint(1,24)
        return {'id':f'd{j}','name':f'D{j}','type':'cuotas','balance':round(q*left,2),'apr':0,'min':q,'due':rnd.randint(1,31),'ins':0}
    bal=r_bal(fam); apr=r_apr()
    k=rnd.random()
    it=bal*apr/1200
    if k<.15: mn=0
    elif k<.30: mn=round(it*rnd.uniform(0,.99),2 if fam=='usd' else 0)      # bajo el interes: nunca baja
    elif k<.45: mn=round(bal*rnd.uniform(1,1.5)+it,2 if fam=='usd' else 0) # minimo >= saldo
    elif k<.55: mn=round(it+rnd.uniform(0,2),2)                              # apenas sobre el interes
    else: mn=round(max(1,bal*rnd.uniform(.01,.1)),2 if fam=='usd' else 0)
    ins=0
    if ty=='loan' and rnd.random()<.5:
        ins=round(rnd.uniform(0,max(1,mn)),2 if fam=='usd' else 0)   # poliza <= cuota (mathcheck la topa a min)
        if rnd.random()<.15: ins=mn
    return {'id':f'd{j}','name':f'D{j}','type':ty,'balance':bal,'apr':apr,'min':mn,'due':rnd.choice([1,15,28,29,30,31]),'ins':ins}
def scen(fam):
    n={'many':rnd.randint(10,16)}.get(fam,rnd.randint(1,6))
    ds=[debt(j,fam if fam!='many' else rnd.choice(['tiny','norm','norm','huge'])) for j in range(n)]
    if fam=='ties':
        # empates: misma tasa o mismo saldo (o los dos)
        b=rnd.choice([100000,250000,1000000]); a=rnd.choice([0,24,36.48])
        for d in ds:
            if d['type']=='cuotas': continue
            if rnd.random()<.7: d['balance']=b
            if rnd.random()<.7: d['apr']=a
    if fam=='onb' and ds:
        ob=rnd.choice([10000,150000,700000]); ds.append({'id':'onb','name':'Faltan','type':'loan','onb':True,'balance':ob,'apr':rnd.choice([20,36.48,51.51]),'min':max(1000,round(ob*.05,-3)),'due':15,'ins':0})
    if rnd.random()<.15 and ds: ds[rnd.randrange(len(ds))]['balance']=0
    dm=ref.cents(sum(ref.due_min(d) for d in ds))
    mode=rnd.choice(['eq','eq','minus1','minus001','plus','plus','big','zero'])
    budget={'eq':dm,'minus1':dm-1,'minus001':round(dm-0.01,2),'plus':dm+rnd.choice([1,500,10000,150000]),'big':dm*rnd.choice([2,5,50]),'zero':0}[mode]
    if fam=='usd': budget=round(budget,2)
    one=0
    if rnd.random()<.3: one=rnd.choice([round(rnd.uniform(1,3)*max(budget,1)), -round(rnd.uniform(.2,3)*max(budget,1)), 1, sum(d['balance'] for d in ds)])
    return {'fam':fam,'mode':mode,'debts':ds,'budget':budget,'one':one}
FAMS=['norm','tiny','huge','usd','many','ties','onb','nocuotas']
async def main():
    cases=[scen(f) for f in FAMS for _ in range(N)]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); pg=await b.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        await pg.goto(APP); await pg.wait_for_timeout(500)
        res=[]
        for i in range(0,len(cases),200):
            chunk=[[c['debts'],c['budget'],c['one']] for c in cases[i:i+200]]
            res+=await pg.evaluate("cs=>cs.map(([d,b,o])=>['snowball','avalanche'].map(m=>{const R=simulate(d,b,m,{trace:true,oneTime:o});return [!!R.ok,R.ok?R.months:null,R.interest,R.payoff,!!R.short,R.alloc,R.target];}))",chunk)
        await b.close()
    out={'seed':SEED,'n_scen':len(cases),'runs':0,'mismatch':0,'by':{},'worst_int':0,'examples':[],'errs':errs[:5],'families':{},'stats':{'ok':0,'short':0,'never':0}}
    for c,r in zip(cases,res):
        out['families'][c['fam']]=out['families'].get(c['fam'],0)+1
        for m,(ok,months,interest,payoff,short,alloc,target) in zip(['snowball','avalanche'],r):
            pok,pm,pi,pp,ps,pa,pt=ref.sim(c['debts'],c['budget'],m,c['one'])
            out['runs']+=1
            if ps: out['stats']['short']+=1
            elif pok: out['stats']['ok']+=1
            else: out['stats']['never']+=1
            why=[]
            if ok!=pok: why.append('ok')
            if short!=ps: why.append('short')
            if ok and pok and months!=pm: why.append('months')
            if ok and pok and payoff!=pp: why.append('payoff')
            if not ps and abs(interest-pi)>0.5: why.append('interest')
            if not ps and pa is not None and alloc is not None and any(abs(x-y)>.011 for x,y in zip(alloc,pa)): why.append('alloc')
            if not ps and target!=pt: why.append('target')
            if not ps and ok and pok: out['worst_int']=max(out['worst_int'],abs(interest-pi))
            if why:
                out['mismatch']+=1
                for w in why: out['by'][w]=out['by'].get(w,0)+1
                if len(out['examples'])<8: out['examples'].append({'why':why,'method':m,'case':c,'app':[ok,months,interest,short,target,alloc],'ref':[pok,pm,pi,ps,pt,pa]})
    json.dump(out,open(os.path.join(W,'motor_azar.json'),'w'),ensure_ascii=False,indent=1)
    print(json.dumps({k:v for k,v in out.items() if k!='examples'},ensure_ascii=False))
    for e in out['examples'][:4]: print('EJ',json.dumps(e,ensure_ascii=False)[:1500])
asyncio.run(main())
