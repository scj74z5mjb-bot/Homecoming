"""Area 1 · una deuda sin «apr» (falta la llave): okFile la acepta (ps() deja pasar undefined), dueMin la toma como 0 % y simulate() como NaN.
Uso: CHROME=... python3 motor_sin_apr.py -> motor_sin_apr.log"""
import asyncio, json, os
from playwright.async_api import async_playwright
W=os.path.dirname(os.path.abspath(__file__)); APP='file://'+os.path.join(W,'app','index.html'); CHROME=os.environ.get('CHROME')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); pg=await b.new_page(); await pg.goto(APP); await pg.wait_for_timeout(500)
        r=await pg.evaluate("""()=>{const d0={id:'d1',name:'Tarjeta',type:'card',balance:500000,min:25000,due:15,ins:0};
          const f=JSON.parse(JSON.stringify(sample()));f.debts=[d0];f.payments=[];
          const sinApr=simulate([d0],60000,'snowball'),conNull=simulate([{...d0,apr:null}],60000,'snowball'),con0=simulate([{...d0,apr:0}],60000,'snowball');
          const dos=[{...d0,id:'a',balance:300000},{...d0,id:'b',apr:36.48,balance:200000}];
          return {okFile_acepta_deuda_sin_apr:okFile(f),dueMin_sin_apr:dueMin(d0),
            simulate_sin_apr:[sinApr.ok,sinApr.months===Infinity?'Infinity':sinApr.months,String(sinApr.interest)],
            simulate_apr_null:[conNull.ok,conNull.months,conNull.interest],simulate_apr_0:[con0.ok,con0.months,con0.interest],
            rank_avalancha_con_una_sin_apr:rank(dos,'avalanche'),rank_avalancha_al_reves:rank([dos[1],dos[0]],'avalanche')}}""")
        print(json.dumps(r,ensure_ascii=False,indent=1))
        await b.close()
asyncio.run(main())
