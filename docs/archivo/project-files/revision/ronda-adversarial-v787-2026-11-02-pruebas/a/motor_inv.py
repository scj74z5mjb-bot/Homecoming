"""Area 1, invariantes del spec §5 sobre el motor con entradas al azar (semilla fija):
 I3a  más presupuesto nunca termina más tarde (ni pasa de «se paga» a «no se paga»)
 I3b  un pago extra (oneTime > 0) nunca aumenta los intereses totales (ni alarga el plan)
 I4   quitar una deuda en cero nunca alarga el plan
 I1   sin compras a cuotas y con pago menor que lo que se debe, monthSplit suma exacto el pago (colones enteros)
Uso: CHROME=... python3 motor_inv.py [N_por_familia] -> motor_inv.log / motor_inv.json"""
import asyncio, json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ref, motor_gen as G
from playwright.async_api import async_playwright
W=os.path.dirname(os.path.abspath(__file__)); APP='file://'+os.path.join(W,'app','index.html'); CHROME=os.environ.get('CHROME')
N=int(sys.argv[1]) if len(sys.argv)>1 else 200
JS="""cs=>cs.map(([d,b])=>{const o={};for(const m of ['snowball','avalanche']){const R=simulate(d,b,m);if(R.short){o[m]=null;continue;}
  const deltas=[1,100,1000,10000,Math.round(b*.1)+1,Math.round(b)+1],more=deltas.map(x=>{const Q=simulate(d,b+x,m);return [x,!!Q.ok,Q.ok?Q.months:null,Q.interest]});
  const tot=d.reduce((t,x)=>t+x.balance,0),extras=[1,1000,50000,Math.round(tot*.05)+1,Math.round(tot*.3)+1,Math.round(tot*.7)+1].map(x=>{const Q=simulate(d,b,m,{oneTime:x});return [x,!!Q.ok,Q.ok?Q.months:null,Q.interest]});
  const nz=d.filter(x=>x.balance>.005),Z=nz.length<d.length?simulate(nz,b,m):null;
  const sp=monthSplit(d,b,m);
  o[m]={ok:!!R.ok,months:R.ok?R.months:null,interest:R.interest,more,extras,z:Z?[!!Z.ok,Z.ok?Z.months:null]:null,split:sp.short?null:sp.amount.reduce((a,x)=>a+x,0)};}
  return o;})"""
async def main():
    G.rnd.seed(int(os.environ.get('SEED','777')))
    cases=[]
    for f in G.FAMS:
        for _ in range(N):
            c=G.scen(f)
            if c['mode'] in ('minus1','minus001','zero'): c['budget']=ref.cents(sum(ref.due_min(d) for d in c['debts']))+G.rnd.choice([0,0,1000,50000])
            cases.append(c)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); pg=await b.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(APP); await pg.wait_for_timeout(500)
        res=[]
        for i in range(0,len(cases),100):
            res+=await pg.evaluate(JS,[[c['debts'],c['budget']] for c in cases[i:i+100]])
        await b.close()
    cnt={'I3a':[0,0],'I3b_int':[0,0],'I3b_months':[0,0],'I4':[0,0],'I1':[0,0]}; ex={k:[] for k in cnt}
    for c,o in zip(cases,res):
        for m,r in o.items():
            if r is None: continue
            for x,qok,qm,qi in r['more']:
                cnt['I3a'][0]+=1
                bad=(r['ok'] and not qok) or (r['ok'] and qok and qm>r['months'])
                if bad:
                    cnt['I3a'][1]+=1
                    if len(ex['I3a'])<5: ex['I3a'].append({'m':m,'delta':x,'base':[r['ok'],r['months'],r['interest']],'more':[qok,qm,qi],'case':c})
            for x,qok,qm,qi in r['extras']:
                cnt['I3b_int'][0]+=1; cnt['I3b_months'][0]+=1
                if r['ok'] and qok and qi>r['interest']+0.011:
                    cnt['I3b_int'][1]+=1
                    if len(ex['I3b_int'])<5: ex['I3b_int'].append({'m':m,'extra':x,'base':[r['ok'],r['months'],r['interest']],'conextra':[qok,qm,qi],'case':c})
                if (r['ok'] and not qok) or (r['ok'] and qok and qm>r['months']):
                    cnt['I3b_months'][1]+=1
                    if len(ex['I3b_months'])<5: ex['I3b_months'].append({'m':m,'extra':x,'base':[r['ok'],r['months'],r['interest']],'conextra':[qok,qm,qi],'case':c})
            if r['z'] is not None:
                cnt['I4'][0]+=1
                zok,zm=r['z']
                if (r['ok'] and not zok) or (r['ok'] and zok and zm>r['months']):
                    cnt['I4'][1]+=1
                    if len(ex['I4'])<5: ex['I4'].append({'m':m,'base':[r['ok'],r['months']],'sin_ceros':r['z'],'case':c})
            ds=c['debts']
            if r['split'] is not None and not any(d['type']=='cuotas' for d in ds) and all(d['ins']==0 for d in ds) and c['budget']<sum(d['balance'] for d in ds)*0.9 and c['budget']==round(c['budget']):
                cnt['I1'][0]+=1
                if r['split']!=round(c['budget']):
                    cnt['I1'][1]+=1
                    if len(ex['I1'])<5: ex['I1'].append({'m':m,'split':r['split'],'budget':c['budget'],'case':c})
    out={'n_scen':len(cases),'cuentas(n,fallas)':cnt,'errs':errs[:5],'ejemplos':ex}
    json.dump(out,open(os.path.join(W,'motor_inv.json'),'w'),ensure_ascii=False,indent=1)
    print(json.dumps({'n_scen':len(cases),'cuentas(n,fallas)':cnt,'errs':errs[:5]},ensure_ascii=False))
    for k,v in ex.items():
        for e in v[:2]: print('EJ',k,json.dumps(e,ensure_ascii=False)[:1800])
asyncio.run(main())
