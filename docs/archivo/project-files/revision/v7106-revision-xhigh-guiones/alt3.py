"""Cuenta los ahorros negativos y los saltos en estados al azar: la app de hoy (ii), (i) este mes igual siempre, (iii) base del mes con el interés de este mes del plan."""
import asyncio, json, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import *
from vuelta2 import ALT_I
ALT_III = """()=>{const P=plan();if(!P.ok)return null;const mp=monthPayments(),Q=planEndQ(S.debts,S.budget,S.method,P,mp);if(!Q.q)return {old:1};
 const ym=localISO().slice(0,7),F1=monthBase(S.debts),row={};mp.forEach(x=>{if(!x.d.gone)row[x.d.id]=x;});const any=S.payments.some(p=>p.date.startsWith(ym));
 let I=0,M=0,nv=0;Q.E.forEach((e,i)=>{const d=S.debts[i];let it;
   if(any){const rec=cents(monthRegular(d,ym).reduce((t,p)=>t+(+p.interest||0),0)),x=row[d.id];it=rec;if(!(x&&x.paid)){const pi=d.balance>.005||F1[i].balance>.005?Math.max(0,cents(Math.max(F1[i].balance,0)*d.apr/1200)-rec):0;it=cents(rec+pi);}}
   else it=cents(Math.max(e.balance,0)*e.apr/1200);
   if(!(e.balance>.005)){I=cents(I+(any?cents(monthRegular(d,ym).reduce((t,p)=>t+(+p.interest||0),0)):0));return;}let b=cents(e.balance+it);const B0=dueMin({...e,xc:0}),ins=e.ins||0;let pot=B0;const f=cents(Math.min(ins,pot));pot=cents(pot-f);b=cents(b-cents(Math.min(b,Math.max(0,e.min-ins),pot)));
   let ii=it,mm=1;if(b>.005){const r=simulate([{...e,balance:b,xc:0}],B0,S.method,{soloMin:1});if(!r.ok){nv++;return;}ii=cents(ii+r.interest);mm=1+r.months;}
   I=cents(I+ii);M=Math.max(M,mm);});
 return nv?{never:nv}:{A:Math.round(Q.R.interest),B:Math.round(I),save:Math.round(I)-Math.round(Q.R.interest),mB:M};}"""
async def main():
    rnd = random.Random(int(os.environ.get('SEED', '11'))); N = int(os.environ.get('N', '400'))
    cnt = {'num': 0, 'neg_ii': 0, 'neg_i': 0, 'neg_iii': 0, 'ex': []}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx, pg, errs = await abrir(b)
        for k in range(N):
            st, acts = gen(rnd)
            # sin el pago con fecha futura de mi generador (no sale de la UI)
            st['payments'] = [x for x in st['payments'] if x['date'] <= '2026-11-06']
            R = await correr_estado(pg, st, acts); V = R['V']
            if not V or V.get('never'): continue
            Vi = await pg.evaluate(ALT_I); V3 = await pg.evaluate(ALT_III)
            cnt['num'] += 1
            if V['save'] < 0:
                cnt['neg_ii'] += 1; cnt['ex'].append(('ii', k, V['A'], V['B'], V['save'], acts, [(d['type'], d['balance'], d['min'], d['apr']) for d in st['debts']], st['budget'], [(x['debt'], x['total'], x['interest'], x.get('extra'), x.get('all')) for x in R['payments'] if x['date'].startswith('2026-11')]))
            if Vi and 'save' in Vi and Vi['save'] < 0: cnt['neg_i'] += 1
            if V3 and 'save' in V3 and V3['save'] < 0: cnt['neg_iii'] += 1; cnt['ex'].append((k, V3, acts))
        await b.close()
    json.dump(cnt, open('alt3-out.json','w'), ensure_ascii=False, default=str); print({k: v for k, v in cnt.items() if k != 'ex'})
asyncio.run(main())
