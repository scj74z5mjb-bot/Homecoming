"""Area 1 · invariante 3b del spec §5 («Un pago extra nunca aumenta intereses totales»): busca casos con deudas de tamaño normal donde
simulate(..., {oneTime:X}) da MÁS intereses que sin el pago extra, y achica el primero (quita deudas mientras siga fallando).
Uso: CHROME=... python3 extra_interes.py -> extra_interes.log"""
import asyncio, json, os, random, sys
from playwright.async_api import async_playwright
W=os.path.dirname(os.path.abspath(__file__)); APP='file://'+os.path.join(W,'app','index.html'); CHROME=os.environ.get('CHROME')
rnd=random.Random(int(os.environ.get('SEED','4242')))
def debt(j):
    ty=rnd.choice(['card','loan'])
    bal=rnd.randint(1,300)*10000; apr=rnd.choice([0,12,18,24,30.11,36.48,51.51]); it=bal*apr/1200
    k=rnd.random()
    mn=0 if k<.15 else round(it*rnd.uniform(.3,.99)) if k<.35 else round(max(1000,bal*rnd.uniform(.02,.08)))
    return {'id':f'd{j}','name':f'D{j}','type':ty,'balance':bal,'apr':apr,'min':mn,'due':15,'ins':0}
JS="""cs=>cs.map(([d,b,x])=>['snowball','avalanche'].map(m=>{const R=simulate(d,b,m),Q=simulate(d,b,m,{oneTime:x});return [!!R.short,!!R.ok,R.ok?R.months:null,R.interest,!!Q.ok,Q.ok?Q.months:null,Q.interest]}))"""
async def main():
    cases=[]
    for _ in range(6000):
        ds=[debt(j) for j in range(rnd.randint(2,6))]
        dm=sum(max(0,d['min']) for d in ds)
        cases.append([ds,dm+rnd.choice([0,5000,20000,100000]),rnd.choice([1000,10000,50000,200000,1000000])])
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); pg=await b.new_page(); await pg.goto(APP); await pg.wait_for_timeout(500)
        res=[]
        for i in range(0,len(cases),300): res+=await pg.evaluate(JS,cases[i:i+300])
        n=0; bad=[]
        for c,r in zip(cases,res):
            for m,(sh,ok,mo,it,qok,qmo,qit) in zip(['snowball','avalanche'],r):
                if sh or not ok or not qok: continue
                n+=1
                if qit>it+0.011: bad.append((m,c,(mo,it),(qmo,qit)))
        print(json.dumps({'casos_comparados':n,'violaciones':len(bad),'snowball':sum(1 for x in bad if x[0]=='snowball'),'avalanche':sum(1 for x in bad if x[0]=='avalanche')}))
        if bad:
            bad.sort(key=lambda x:len(x[1][0]))
            m,(ds,bud,x),base,ext=bad[0]
            # achicar: quitar deudas una por una mientras siga fallando (el pago queda en la suma de minimos + el mismo margen)
            marg=bud-sum(max(0,d['min']) for d in ds)
            changed=True
            while changed:
                changed=False
                for k in range(len(ds)):
                    t=ds[:k]+ds[k+1:]
                    if len(t)<2: continue
                    tb=sum(max(0,d['min']) for d in t)+marg
                    r=await pg.evaluate(JS,[[t,tb,x]]); r=r[0][0 if m=='snowball' else 1]
                    if not r[0] and r[1] and r[4] and r[6]>r[3]+0.011: ds,bud,changed=t,tb,True; break
            r=await pg.evaluate(JS,[[ds,bud,x]]); r=r[0][0 if m=='snowball' else 1]
            hits=await pg.evaluate("([d,b,m,x])=>{const h0=[],h1=[];simulate(d,b,m,{hits:h0});simulate(d,b,m,{hits:h1,oneTime:x});return [h0.slice(0,14),h1.slice(0,14)]}",[ds,bud,m,x])
            print('CASO_MINIMO',json.dumps({'metodo':m,'deudas':[{k:d[k] for k in ('id','balance','apr','min','ins')} for d in ds],'pago':bud,'extra':x,'sin_extra':{'meses':r[2],'intereses':r[3]},'con_extra':{'meses':r[5],'intereses':r[6]},'hits_sin':hits[0],'hits_con':hits[1]},ensure_ascii=False))
            for e in bad[1:4]: print('OTRO',e[0],json.dumps({'deudas':[{k:d[k] for k in ('balance','apr','min')} for d in e[1][0]],'pago':e[1][1],'extra':e[1][2],'sin':e[2],'con':e[3]}))
        await b.close()
asyncio.run(main())
