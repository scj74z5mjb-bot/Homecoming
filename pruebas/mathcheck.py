import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# Independent re-implementation of the engine rules (spec §3 / v6.15 port) to cross-check the app's simulate()
import asyncio,json,random,math
from playwright.async_api import async_playwright
def cents(x): return math.floor(x*100+0.5)/100
def rank(ds,method):
    idx=[i for i,d in enumerate(ds) if d['balance']>.005]
    if method=='avalanche': return sorted(idx,key=lambda i:(-ds[i]['apr'],ds[i]['balance']))
    return sorted(idx,key=lambda i:ds[i]['balance'])
def sim(debts,budget,method):
    ds=[dict(d) for d in debts]; interest=0; payoff={}
    if sum(d['balance'] for d in ds)<=.005: return (True,0,0,payoff)
    budget=cents(budget)
    for month in range(1,1201):
        opening=sum(d['balance'] for d in ds)
        for d in ds:
            it=cents(max(d['balance'],0)*d['apr']/1200); d['balance']=cents(d['balance']+it); interest=cents(interest+it)
        pot=budget
        for d in ds:
            if d['balance']>.005 and d['ins']>0: f=cents(min(d['ins'],pot)); pot=cents(pot-f)
        for d in ds:
            p=cents(min(d['balance'],max(0,d['min']-d['ins']),pot)); d['balance']=cents(d['balance']-p); pot=cents(pot-p)
        if pot<-.005: return (False,None,interest,payoff)
        for i in rank(ds,method):
            if pot<=.005: break
            p=cents(min(pot,ds[i]['balance'])); ds[i]['balance']=cents(ds[i]['balance']-p); pot=cents(pot-p)
        for d in ds:
            if d['balance']<=.005 and d['id'] not in payoff: payoff[d['id']]=month
        bal=cents(sum(max(d['balance'],0) for d in ds))
        if bal<=.005: return (True,month,interest,payoff)
        if month>2 and bal>=opening-.005: return (False,None,interest,payoff)
    return (False,None,interest,payoff)
random.seed(7); cases=[]
for k in range(120):
    n=random.randint(1,5); debts=[]
    for j in range(n):
        loan=random.random()<.5; bal=random.choice([random.randint(50,2000)*1000,random.randint(1,40)*250000])
        apr=round(random.uniform(0,40),2) if random.random()<.9 else 0
        mn=max(5000,round(bal*random.uniform(.02,.08),-3)); ins=round(random.uniform(0,15000),-2) if loan and random.random()<.5 else 0
        debts.append({'id':f'd{j}','name':f'D{j}','balance':bal,'apr':apr,'min':mn,'due':random.randint(1,28),'ins':min(ins,mn)})
    mins=sum(d['min'] for d in debts); budget=mins+random.choice([0,0,10000,50000,150000,400000])
    cases.append((debts,budget))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); pg=await b.new_page()
        await pg.goto(APP); await pg.wait_for_timeout(300)
        res=await pg.evaluate("cs=>cs.map(([d,b])=>['snowball','avalanche'].map(m=>{const R=simulate(d,b,m);return [R.ok,R.ok?R.months:null,R.interest,R.payoff];}))",cases)
        await b.close()
    bad=0; worst=0; checked=0; okcount=0
    for (debts,budget),r in zip(cases,res):
        for m,(ok,months,interest,payoff) in zip(['snowball','avalanche'],r):
            pok,pm,pi,pp=sim(debts,budget,m); checked+=1
            if ok!=pok or (ok and (months!=pm or payoff!=pp)): bad+=1
            if ok: okcount+=1; worst=max(worst,abs(interest-pi))
    print(json.dumps({'scenarios':checked,'mismatches':bad,'paid_off_scenarios':okcount,'max_interest_diff_colones':round(worst,2)}))
asyncio.run(main())
