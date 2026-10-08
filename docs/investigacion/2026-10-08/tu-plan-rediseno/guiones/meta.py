# Regla nueva de «Lo de más va a» (revisión, punto 1): ¿la meta del mes y su fecha se mantienen al pagar?
# Casos: (c) sin pago, Tarjeta pagada completa el 3 oct, Tarjeta pagada a medias (P6 a), Préstamo pagado; y k1 (lo de más se reparte entre dos).
import asyncio, json, sys
import os
sys.argv=[sys.argv[0],os.environ.get('APPDIR','/home/user/Homecoming/.claude/worktrees/v760/app'),'/dev/null']  # v7.60
exec(open('casos.py',encoding='utf8').read().split('async def main')[0])
def C(pagos=(), bal=None):
    e=json.loads(json.dumps(CASOS['c'][1]))
    e['payments']=[{'id':'q%d'%i,'debt':d,'date':'2026-10-03','total':t,'interest':it,'ins':0} for i,(d,t,it) in enumerate(pagos)]
    for d in e['debts']:
        if bal and d['id'] in bal: d['balance']=bal[d['id']]
    return e
ESC={'c sin pago':C(),
     'c Tarjeta pagada completa (95,000)':C([('tar',95000,27000)],{'tar':900000-68000}),
     'c Tarjeta pagada a medias (50,000)':C([('tar',50000,27000)],{'tar':900000-23000}),
     'c Préstamo pagado (25,000)':C([('pre',25000,6750)],{'pre':450000-18250}),
     'k1 se reparte':estado([deuda('t','Tarjeta','card',30000,5000,5,apr=36),deuda('p','Préstamo','loan',450000,25000,15,apr=18)],120000)}
JS=r"""()=>{const P=plan(),mp=monthPayments(),tg=targetDebt(),sh=d=>monthDone(d,mp)?1:0;
 const st=monthStart(),sp=monthSplit(st,S.budget,S.method);
 const rec=st.map((d,i)=>[d.name,sp.amount[i]-Math.round(dueMin(d))]).filter(x=>x[1]>0.5);
 const filasMas=mp.filter(x=>x.amount>dueMin(x.d)+.5).map(x=>x.d.name);
 return {meta:tg&&tg.name,mesesMeta:tg?(P.payoff[tg.id]||0)+sh(tg):null,fechaMeta:tg?monthsLabel(P.payoff[tg.id],sh(tg)):null,fin:P.ok?planEndLabel(S.debts,P,mp):null,
   recibenDelInicio:rec,filasConMas:filasMas};}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for k,e in ESC.items():
            ctx=await b.new_context(viewport={'width':390,'height':844},service_workers='block',timezone_id='America/Costa_Rica')
            pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda x:errs.append(str(x)))
            await pg.clock.install(time=RELOJ)
            await pg.goto(BASE+'/manifest.webmanifest'); await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[KEY,json.dumps(e)])
            await pg.goto(BASE+'/index.html'); await pg.wait_for_timeout(600)
            print(f'{k:38s}', json.dumps(await pg.evaluate(JS),ensure_ascii=False), errs)
            await ctx.close()
        await b.close()
asyncio.run(main())
