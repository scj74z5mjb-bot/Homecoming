import asyncio, json, os, sys
sys.argv=[sys.argv[0], '/tmp/claude-0/wprep2/app']
sys.path.insert(0,'/tmp/claude-0/wprep2/pruebas/v7114/p006')
from _p006 import *  # noqa
NUM="()=>{const p=monthParts();return {L:localISO(paydays().last),debt:p.debt,paid:p.paid,pm:p.pm,left:leftNow(),racha:(typeof onTimeStreak==='function'?onTimeStreak():null),pays:S.payments.map(x=>[x.debt,x.date,x.total,x.mes||null]),bal:S.debts.map(d=>[d.name,d.balance])}}"
def DS(): return [deuda('v','Visa','card',300000,25000,5,apr=36), deuda('p','Préstamo','loan',1200000,60000,10,apr=20)]
async def snap(pg):
    n=await pg.evaluate(NUM); f=await filas_mes_de_hoy(pg); t=await tarjeta(pg); tx=await textos_pestanas(pg,['today','savings'])
    h=[l.strip() for l in tx['today'].split('\n') if l.strip()]; s=[l.strip() for l in tx['savings'].split('\n') if l.strip()]
    return {'num':n,'filas':[(x['name'],x['amt'],x['done'],x['sub']) for x in f],'tarjeta':[(r['name'],r['mes'],r['amt']) for r in t['rows']] if t else None,'hoy':h[2:18],'tu_plata':s[2:5]+s[15:32]}
async def main():
    R={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); nueva=hacer_nueva(b)
        # D1: octubre sin anotar; paga el 31 con «Ya pagué» de «Pagos de este mes»
        ctx,pg,errs=await abrir(nueva, est(DS(),payday=30), '2026-10-31')
        R['D1_31oct_antes']=await snap(pg)
        await pg.evaluate("()=>shMonth()"); await esperar(pg,500)
        await anotar_en_hoja_abierta(pg, filtro_id='v'); await cerrar(pg); await recargar(pg)
        R['D1_31oct_despues']=await snap(pg)
        await mover(pg,'2026-11-01'); R['D1_1nov']=await snap(pg)
        await mover(pg,'2026-11-06'); R['D1_6nov']=await snap(pg)
        R['D1_err']=sin_errores(errs); await ctx.close()
        # D2: octubre pagado; ¿hay «Ya pagué» normal el 31?
        ctx,pg,errs=await abrir(nueva, est(DS(),payday=30), '2026-10-10'); await anotar_filas_sin_pagar(pg); await mover(pg,'2026-10-31')
        await clic_tarjeta(pg,'Recordame'); await esperar(pg,500)
        await ir(pg,'debts'); await esperar(pg,500)
        R['D2_deudas_botones']=await pg.evaluate("()=>[...document.querySelectorAll('#view button,#view [data-action]')].map(b=>(b.getAttribute('data-action')||'')+'|'+(b.innerText||'').replace(/\\s+/g,' ').trim().slice(0,50))")
        await pg.evaluate("()=>{const f=typeof shDebtView==='function'?shDebtView:null;if(f)f('v')}"); await esperar(pg,600)
        R['D2_hoja_deuda']=await pg.evaluate("()=>{const s=document.getElementById('sheet');return s&&s.classList.contains('open')?[...s.querySelectorAll('button,[data-action]')].map(b=>(b.getAttribute('data-action')||'')+'|'+(b.innerText||'').replace(/\\s+/g,' ').trim().slice(0,50)):null}")
        await cerrar(pg); await ir(pg,'today'); await esperar(pg,400)
        R['D2_hoy_botones']=await pg.evaluate("()=>[...document.querySelectorAll('#view button,#view [data-action]')].map(b=>(b.getAttribute('data-action')||'')+'|'+(b.innerText||'').replace(/\\s+/g,' ').trim().slice(0,50))")
        await ctx.close(); await b.close()
    json.dump(R,open('salida_D.json','w'),ensure_ascii=False,indent=1)
    for k,v in R.items(): print(k, json.dumps(v,ensure_ascii=False))
asyncio.run(main())
