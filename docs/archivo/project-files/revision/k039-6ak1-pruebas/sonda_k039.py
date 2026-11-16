"""Revisión · 6ak.1 (K039 A) · la regla nueva D = Σ máx(plan, lo pagado) − rest, calculada sobre monthPayments() de la v7.92 (proto/v793 @ 9a8b7d54, index.html igual a beta-prueba).
1) el ejemplo del spec; 2) estados al azar (semilla fija): «Por pagar» contra lo que falta en la lista, D nueva ≥ vieja, igual sin pagos de más, modo cubierto y cov, la quincena (w de proQuin).
Uso: CHROME=... python3 sonda_k039.py > sonda_k039.log"""
import asyncio, os, json
from playwright.async_api import async_playwright
S=os.path.dirname(os.path.abspath(__file__)); APP='file://'+os.path.join(S,'wt','app','index.html')
JS_HELP = r"""
window.__newD=()=>{const MP=monthPayments(),paidOf=x=>x.paid?(x.paidTotal||0):(x.part||0);
  const sum=MP.reduce((a,x)=>a+Math.max(+x.plan||0,paidOf(x)),0),rest=MP.reduce((a,x)=>a+(x.all?x.rest:0),0);return {MP,D:Math.round(sum)-rest,paidOf};};
window.__mira=()=>{const p=monthParts(),{MP,D,paidOf}=__newD(),pend=MP.filter(x=>!x.paid),pendR=pend.reduce((a,x)=>a+Math.round(x.amount),0),pendX=pend.reduce((a,x)=>a+x.amount,0);
  const over=MP.some(x=>paidOf(x)>(+x.plan||0)+.5);
  const porNew=D-Math.round(Math.min(p.pm,D)),porOld=p.debt-Math.round(Math.min(p.pm,p.debt));
  let w=0,w2=0;MP.forEach(x=>{if(dueThisMonth(x.d)<=15){w+=p.live&&!x.d.gone?(x.all?(x.paidTotal||0):(x.plan||0)):(x.paidTotal||0);w2+=p.live&&!x.d.gone?(x.all?(x.paidTotal||0):Math.max(x.plan||0,paidOf(x))):(x.paidTotal||0);}});
  const D1=d1State(S.debts,S.budget),cov=[...(MP.covered||[])],covPaid=cov.filter(id=>S.payments.some(q=>q.debt===id&&!q.extra&&q.date.startsWith(localISO().slice(0,7))));
  const sumPaidRows=MP.reduce((a,x)=>a+paidOf(x),0);
  return {live:p.live,old:p.debt,nuevo:D,pm:p.pm,porOld,porNew,pendR,pendX:Math.round(pendX*100)/100,over,mode:D1.mode,cov:cov.length,covPaid:covPaid.length,
    sumPaidRows,dA_old:Math.min(D,Math.round(w)),dA_new:Math.min(D,Math.round(w2)),rows:MP.length,
    filas:MP.map(x=>({n:x.d.name,due:x.d.due,plan:Math.round((+x.plan||0)*100)/100,pag:paidOf(x),amount:Math.round(x.amount*100)/100,all:!!x.all,rest:x.rest||0,gone:!!x.d.gone}))};};
"""
EJ = r"""()=>{S.salary=1000000;S.essentials=400000;S.yearly=[];S.fund={balance:0,monthly:0};S.budget=30000;S.method='avalanche';S.payday=24;
 S.debts=[{id:'a',name:'Tarjeta A',type:'card',balance:500000,apr:24,min:10000,due:5,ins:0},{id:'b',name:'Tarjeta B',type:'card',balance:1000000,apr:24,min:20000,due:20,ins:0}];S.payments=[];
 const out={};const yr=28708,lq=(D)=>1000000-400000-yr-D;
 out.sin_pago=__mira();
 for(const k of [25000,40000]){S.debts[0].balance=500000-(k-10000);S.payments=[{id:'p'+k,debt:'a',date:'2026-11-05',total:k,interest:10000,ins:0}];const m=__mira();
   out['pago_'+k]={plan_A:m.filas[0].plan,plan_B:m.filas[1]&&m.filas[1].plan,D_vieja:m.old,D_nueva:m.nuevo,pagado:Math.round(Math.min(m.pm,m.nuevo)),por_pagar_nuevo:m.porNew,por_pagar_viejo:m.porOld,lo_que_te_queda_nuevo:lq(m.nuevo),lo_que_te_queda_viejo:lq(m.old),
     dos_filas_viejo:Math.round(Math.min(m.pm,m.old))>=1&&Math.round(Math.min(m.pm,m.old))<m.old,dos_filas_nuevo:Math.round(Math.min(m.pm,m.nuevo))>=1&&Math.round(Math.min(m.pm,m.nuevo))<m.nuevo,freeCash_app:freeCash(),yr_app:p_yr()};}
 return out;}"""
AZAR = r"""(seed)=>{let s=seed>>>0;const R=()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296;},I=(a,b)=>a+Math.floor(R()*(b-a+1)),pick=a=>a[Math.floor(R()*a.length)];
 const ym=localISO().slice(0,7),hoy=+localISO().slice(8,10),res=[];
 for(let n=0;n<400;n++){S.salary=1000000;S.essentials=400000;S.yearly=[];S.fund={balance:0,monthly:0};S.payday=pick([1,15,24,30]);S.method=pick(['avalanche','snowball']);
  const nd=I(1,4),ds=[];for(let i=0;i<nd;i++){const ty=pick(['card','card','loan','cuotas']),bal=pick([I(50,999),I(5000,90000),I(100000,3000000)])+(R()<.4?I(1,99)/100:0);
    ds.push({id:'d'+i,name:'D'+i,type:ty,balance:bal,apr:ty==='cuotas'?0:pick([0,18,24,36.48,51.51]),min:Math.max(1,Math.round(bal*pick([.03,.05,.1,.5,1.2]))),due:I(1,31),ins:ty==='loan'&&R()<.4?I(500,5000):0,...(ty==='cuotas'?{left:I(1,12)}:{})});}
  S.debts=ds;const mins=ds.reduce((a,d)=>a+dueMin(d),0);S.budget=Math.max(1,Math.round(mins*pick([.8,1,1,1.3,2])));S.payments=[];let pid=0;
  const pays=I(0,4);for(let k=0;k<pays;k++){const d=pick(ds),tot=pick([I(1,dueMin(d)+1),dueMin(d),I(dueMin(d),dueMin(d)*4+10)])+(R()<.3?I(1,99)/100:0),dd=String(I(1,hoy)).padStart(2,'0'),it=Math.min(tot,Math.round(d.balance*(d.apr||0)/1200));
    const pr=Math.max(0,tot-it-(d.ins||0));const p={id:'p'+(++pid),debt:d.id,date:ym+'-'+dd,total:tot,interest:it,ins:d.ins||0};if(R()<.15)p.all=1;if(R()<.1)p.extra=true;S.payments.push(p);if(!p.extra)d.balance=Math.max(0,Math.round((d.balance-pr)*100)/100);}
  if(R()<.2){const tot=I(1000,S.budget*2);S.payments.push({id:'p'+(++pid),debt:'gone1',name:'Vieja',date:ym+'-'+String(I(1,hoy)).padStart(2,'0'),total:tot,interest:0,ins:0});}
  if(R()<.2){const tot=pick([I(1000,S.budget),S.budget*2]);const p={id:'p'+(++pid),debt:'onb',date:ym+'-'+String(I(1,hoy)).padStart(2,'0'),total:tot,interest:0,ins:0,pre:true};if(R()<.4)p.to=pick(ds).id;S.payments.push(p);}
  try{const m=__mira();res.push(m);}catch(e){res.push({err:String(e)});}}
 return res;}"""
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path=os.environ.get('CHROME')); out={}
        for dia in ('2026-11-10','2026-11-03','2026-11-20','2026-11-30'):
            ctx=await br.new_context(timezone_id='America/Costa_Rica'); pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.clock.set_fixed_time(dia+'T10:00:00-06:00'); await pg.goto(APP); await pg.wait_for_timeout(700)
            await pg.evaluate("()=>{"+JS_HELP+";window.p_yr=()=>yearlyMonthly();}")
            if dia=='2026-11-10':
                await pg.evaluate("()=>{window.yearlyMonthly=()=>28708;}")
                out['ejemplo']=await pg.evaluate(EJ)
                await pg.evaluate("()=>{window.yearlyMonthly=()=>0;}")
            out[dia]=await pg.evaluate(AZAR, 20261102+hash(dia)%1000); out[dia+'_errs']=errs; await ctx.close()
        await br.close()
    print(json.dumps({'ejemplo':out['ejemplo']},ensure_ascii=False,indent=1))
    tot={'estados':0,'err':0,'live':0,'por_pagar_no_cuadra':0,'por_pagar_no_cuadra_viejo':0,'nueva_menor':0,'distinta_sin_pago_de_mas':0,'con_pago_de_mas':0,'cubierto':0,'cov':0,'cov_con_pago':0,'quincena_mal_puesta':0,'pm_distinto_de_filas':0}
    ej={'por_pagar':[],'pm':[],'quincena':[]}
    for dia in ('2026-11-10','2026-11-03','2026-11-20','2026-11-30'):
        for m in out[dia]:
            tot['estados']+=1
            if 'err' in m: tot['err']+=1; continue
            if not m['live']: continue
            tot['live']+=1
            if m['porNew']!=m['pendR']:
                tot['por_pagar_no_cuadra']+=1
                if len(ej['por_pagar'])<4: ej['por_pagar'].append({k:m[k] for k in ('nuevo','pm','porNew','pendR','pendX','sumPaidRows','mode','filas')})
            if m['porOld']!=m['pendR']: tot['por_pagar_no_cuadra_viejo']+=1
            if m['nuevo']<m['old']: tot['nueva_menor']+=1
            if m['over']: tot['con_pago_de_mas']+=1
            elif m['nuevo']!=m['old']: tot['distinta_sin_pago_de_mas']+=1
            if m['mode']=='covered': tot['cubierto']+=1
            if m['cov']: tot['cov']+=1
            if m['covPaid']: tot['cov_con_pago']+=1
            if m['dA_old']!=m['dA_new']:
                tot['quincena_mal_puesta']+=1
                if len(ej['quincena'])<2: ej['quincena'].append({k:m[k] for k in ('nuevo','dA_old','dA_new','filas')})
            if abs(m['pm']-m['sumPaidRows'])>1:
                tot['pm_distinto_de_filas']+=1
                if len(ej['pm'])<3: ej['pm'].append({k:m[k] for k in ('pm','sumPaidRows','mode','filas')})
    print(json.dumps({'totales':tot,'errores_pagina':{d:out[d+'_errs'] for d in ('2026-11-10','2026-11-03','2026-11-20','2026-11-30')},'ejemplos':ej},ensure_ascii=False,indent=1))
asyncio.run(main())
