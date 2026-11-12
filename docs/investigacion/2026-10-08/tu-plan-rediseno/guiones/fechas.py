# Fechas de fin (todo y por deuda) y lo de más por fila, en ES y EN, desde la app real (v7.60). Reloj fijo 8 oct 2026.
import asyncio, json, sys
import os
sys.argv=[sys.argv[0],os.environ.get('APPDIR','/home/user/Homecoming/.claude/worktrees/v760/app'),'/dev/null']  # v7.60
exec(open('casos.py',encoding='utf8').read().split('async def main')[0])
JS=r"""()=>{const P=plan();if(!P.ok)return null;const mp=monthPayments();
 const per=S.debts.filter(d=>d.balance>.005).map(d=>({n:d.name,m:P.payoff[d.id],sh:monthDone(d,mp)?1:0,lab:monthsLabel(P.payoff[d.id],monthDone(d,mp)?1:0)}));
 const more=mp.filter(x=>x.amount>dueMin(x.d)+.5).map(x=>[x.d.name,Math.round(x.amount-dueMin(x.d))]);
 return {end:planEndLabel(S.debts,P,mp),per,more,nm:t('n_months',{n:7}),one:t('one_month')};}"""
async def main():
    out={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for k,(n,e0) in CASOS.items():
            for lang in ('es','en'):
                e=json.loads(json.dumps(e0)); e['lang']=lang
                ctx=await b.new_context(viewport={'width':390,'height':844},service_workers='block',timezone_id='America/Costa_Rica')
                pg=await ctx.new_page(); await pg.clock.install(time=RELOJ)
                await pg.goto(BASE+'/manifest.webmanifest'); await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[KEY,json.dumps(e)])
                await pg.goto(BASE+'/index.html'); await pg.wait_for_timeout(600)
                out[f'{k}-{lang}']=await pg.evaluate(JS)
                await ctx.close()
        await b.close()
    json.dump(out,open('../verificacion/datos/fechas-v760.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k, json.dumps(v,ensure_ascii=False))
asyncio.run(main())
