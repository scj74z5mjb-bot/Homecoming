import asyncio, json, sys
import harness as H
async def main():
    from playwright.async_api import async_playwright
    want = {124, 180, 36}
    recs = [json.loads(l) for l in open('run1.jsonl') if json.loads(l).get('i') in want]
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=H.CHROME); errs=[]
        pg = await H.abrir(br, H.servir(H.VERS['base']), errs, 'b')
        for r in recs:
            await pg.clock.set_fixed_time(r['hoy'] + 'T10:00:00-06:00')
            await pg.evaluate(H.CARGAR, [H.KEY, r['st']])
            out = await pg.evaluate("()=>({budget:S.budget,rows:monthPayments().map(x=>({id:x.d.id,name:x.d.name,plan:x.plan,min:x.d.min,dueMin:dueMin(x.d),paid:!!x.paid,amount:x.amount,target:x.target}))})")
            print(r['i'], r['hoy'], json.dumps(out, ensure_ascii=False))
            # pagar con lo que trae «Ya pagué» la fila que pide menos que el mínimo y ver qué queda
            bad = [x for x in out['rows'] if not x['paid'] and x['plan'] < x['min'] - .005]
            if bad:
                x = bad[0]
                res = await pg.evaluate("""(id)=>{const d=S.debts.find(z=>z.id===id),x=monthPayments().find(z=>z.d.id===id),tot=Math.round(x.amount),ym=localISO().slice(0,7),ins=d.type==='loan'?insLeft(d,ym):0,i=d.type==='cuotas'?0:payInt(d,tot,ins,ym).field;payCommit(id,tot,i,ins,localISO(),false);const y=monthPayments().find(z=>z.d.id===id);return {pagado:tot,minimo:d.min,fila_pagada:!!y.paid,falta_al_minimo:+(d.min-tot).toFixed(2)};}""", x['id'])
                print('   pagar lo que trae Ya pagué:', res)
        await br.close()
asyncio.run(main())
