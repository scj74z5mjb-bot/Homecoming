"""Revisión · 6ak.1 · dos casos a mano sobre la v7.92 (9a8b7d54): (1) modo cubierto: una deuda en cov que recibe un pago; (2) la última deuda que termina (live pasa a false) con pago de más.
Uso: CHROME=... python3 casos_k039.py > casos_k039.log (usa __mira de sonda_k039.py)"""
import asyncio, os, json, importlib.util
from playwright.async_api import async_playwright
S=os.path.dirname(os.path.abspath(__file__)); APP='file://'+os.path.join(S,'wt','app','index.html')
spec=importlib.util.spec_from_file_location('s',os.path.join(S,'sonda_k039.py')); src=open(os.path.join(S,'sonda_k039.py'),encoding='utf-8').read()
JS_HELP=src.split('JS_HELP = r"""')[1].split('"""')[0]
CASOS=r"""()=>{const base=()=>{S.salary=1000000;S.essentials=400000;S.yearly=[];S.fund={balance:0,monthly:0};S.payday=24;S.method='avalanche';};const out={},lq=D=>1000000-400000-D;
 const cut=m=>({live:m.live,D_vieja:m.old,D_nueva:m.nuevo,pm:m.pm,modo:m.mode,cov:m.cov,lqtq_vieja:lq(m.old),lqtq_nueva:lq(m.nuevo),filas:m.filas.map(f=>`${f.n} plan ${f.plan} pagado ${f.pag} falta ${f.amount}${f.gone?' (quitada)':''}${f.all?' (marca)':''}`)});
 // (1) cubierto: pago de la bienvenida ₡15,000 sin deuda (pre), Tarjeta A mínimo ₡10,000, pago al mes ₡10,000
 base();S.budget=10000;S.debts=[{id:'a',name:'Tarjeta A',type:'card',balance:300000,apr:24,min:10000,due:20,ins:0}];
 S.payments=[{id:'w',debt:'onb',date:'2026-11-02',total:15000,interest:0,ins:0,pre:true}];out.cubierto_sin_pago=cut(__mira());
 S.payments.push({id:'x',debt:'a',date:'2026-11-08',total:5000,interest:5000,ins:0});out.cubierto_A_paga_5000=cut(__mira());
 S.payments[1].total=12000;S.payments[1].interest=6000;S.debts[0].balance=294000;out.cubierto_A_paga_12000=cut(__mira());
 // (2) la última deuda: pago al mes ₡30,000; el 30 oct se pagaron ₡30,000 (mes pasado, después del día de pago 24); hoy 10 nov
 base();S.budget=30000;S.debts=[{id:'b',name:'Tarjeta B',type:'card',balance:100005,apr:0,min:30000,due:5,ins:0}];
 S.payments=[{id:'o',debt:'b',date:'2026-10-30',total:30000,interest:0,ins:0},{id:'n',debt:'b',date:'2026-11-05',total:100000,interest:0,ins:0}];out.ultima_deuda_queda_5=cut(__mira());
 S.debts[0].balance=0;S.payments[1].total=100005;out.ultima_deuda_pagada=cut(__mira());
 return out;}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ.get('CHROME')); ctx=await b.new_context(timezone_id='America/Costa_Rica'); pg=await ctx.new_page()
        await pg.clock.set_fixed_time('2026-11-10T10:00:00-06:00'); await pg.goto(APP); await pg.wait_for_timeout(700)
        await pg.evaluate("()=>{"+JS_HELP+";window.yearlyMonthly=()=>0;}"); print(json.dumps(await pg.evaluate(CASOS),ensure_ascii=False,indent=1)); await b.close()
asyncio.run(main())
