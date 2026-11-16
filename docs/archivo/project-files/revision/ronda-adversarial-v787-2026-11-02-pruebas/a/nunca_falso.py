"""Area 1 · ¿el motor dice «el plan no termina» (ok:false sin short) cuando el mismo cálculo, mes a mes y sin la salida temprana
(«después del mes 2, si el total no bajó este mes, no termina»), sí termina antes de 1200 meses?
Referencia: sim() de mathcheck.py con SOLO esa línea quitada (todo lo demás igual). Se compara con simulate() de la app.
Uso: CHROME=... python3 nunca_falso.py -> nunca_falso.log"""
import asyncio, json, math, os, random, sys
from playwright.async_api import async_playwright
W=os.path.dirname(os.path.abspath(__file__)); APP='file://'+os.path.join(W,'app','index.html'); CHROME=os.environ.get('CHROME')
K='<trabajo>/k29/wt/pruebas/mathcheck.py'
src=open(K,encoding='utf-8').read(); a=src.index('def cents('); b=src.index('random.seed(7); cases=[]'); body=src[a:b]
LINE="        if full and carry==0 and month>2 and bal>=opening-.005: return (False,None,interest,payoff,False,alloc,target)\n"
assert body.count(LINE)==1
NS={'math':math}; exec(body.replace(LINE,''),NS); sim_sin_salida=NS['sim']
NS2={'math':math}; exec(body,NS2); sim_ref=NS2['sim']
rnd=random.Random(int(os.environ.get('SEED','99')))
def caso():
    ds=[]
    # una deuda grande con la cuota bajo el interés (p. ej. «No la sé» al 36,48 % con la cuota real del préstamo) y otras normales
    bal=rnd.randint(20,120)*100000; apr=rnd.choice([36.48,30.11,24,51.51]); it=bal*apr/1200
    ds.append({'id':'A','name':'A','type':'loan','balance':bal,'apr':apr,'min':round(it*rnd.uniform(.6,.98)),'due':15,'ins':0})
    for j in range(rnd.randint(1,3)):
        b2=rnd.randint(1,40)*50000; a2=rnd.choice([0,12,24,36.48,51.51])
        ds.append({'id':f'B{j}','name':f'B{j}','type':'card','balance':b2,'apr':a2,'min':max(5000,round(b2*rnd.uniform(.03,.1))),'due':15,'ins':0})
    dm=sum(d['min'] for d in ds)
    tot_int=sum(d['balance']*d['apr']/1200 for d in ds)
    budget=round(max(dm,tot_int*rnd.uniform(.97,1.08)))
    return ds,budget
async def main():
    cases=[caso() for _ in range(4000)]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); pg=await b.new_page(); await pg.goto(APP); await pg.wait_for_timeout(500)
        res=[]
        for i in range(0,len(cases),400):
            res+=await pg.evaluate("cs=>cs.map(([d,b])=>['snowball','avalanche'].map(m=>{const R=simulate(d,b,m);return [!!R.short,!!R.ok,R.ok?R.months:null]}))",cases[i:i+400])
        await b.close()
    n=0; falsos=[]; ref_igual=0
    for (ds,bud),r in zip(cases,res):
        for m,(sh,ok,mo) in zip(['snowball','avalanche'],r):
            if sh: continue
            n+=1
            R=sim_ref(ds,bud,m)
            if R[0]==ok: ref_igual+=1
            if not ok:
                S2=sim_sin_salida(ds,bud,m)
                if S2[0]: falsos.append((m,ds,bud,S2[1],S2[2]))
    print(json.dumps({'corridas':n,'app_igual_a_mathcheck_en_ok':ref_igual,'app_dice_no_termina_pero_termina':len(falsos)}))
    ms=sorted(x[3] for x in falsos)
    print('meses_en_que_si_termina: min',ms[0] if ms else None,'mediana',ms[len(ms)//2] if ms else None,'max',ms[-1] if ms else None,'<=60:',sum(1 for m in ms if m<=60),'<=120:',sum(1 for m in ms if m<=120))
    falsos.sort(key=lambda x:(len(x[1]),x[3]))
    for m,ds,bud,mo,it in falsos[:5]:
        print('EJ',json.dumps({'metodo':m,'deudas':[{k:d[k] for k in ('id','balance','apr','min')} for d in ds],'pago':bud,'termina_en_meses':mo,'intereses':it},ensure_ascii=False))
asyncio.run(main())
