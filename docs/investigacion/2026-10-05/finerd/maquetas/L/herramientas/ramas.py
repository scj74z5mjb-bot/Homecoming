# ¿Y si…? con menos-texto y sin él: cada rama (extra chico, mediano, todo, sobrante; sorpresa que cubre el ahorro y la que no; trabajo con y sin ahorro; aumento) da algo escrito y sin «undefined», «NaN», «Infinity» ni claves ⟨…⟩.
import sys, asyncio, json
sys.path.insert(0, '/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-L/tools')
from escenas import *
CASOS = [('extra','30000'),('extra','300000'),('extra','900000'),('extra','2500000'),('extra','30000000'),('raise','10'),('raise','0'),('surprise','50000'),('surprise','450000'),('surprise','9000000'),('job',''),('job-sin-ahorro','')]
async def main():
    malo = 0
    async with async_playwright() as p:
        for lang in ['es', 'en']:
            for cl in ['', 'menos-texto']:
                b, ctx, pg, errs = await abrir(p, NUEVA, 390, 'light', 844, cl)
                for k, v in CASOS:
                    kk = k.replace('-sin-ahorro', '')
                    sin = "S.fund.balance=0;" if k == 'job-sin-ahorro' else ""
                    await pg.evaluate("loadDemo('base');S.lang='%s';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};%ssave();render();shWhatIf('%s');var a=document.getElementById('wAmt');if(a){a.value='%s';a.dispatchEvent(new Event('input'))}" % (lang, sin, kk, v))
                    await pg.wait_for_timeout(350)
                    r = await pg.evaluate("(()=>{const e=document.getElementById('wRes');return {txt:e.innerText.replace(/\\s+/g,' ').trim(),duo:e.querySelectorAll('.px-duo .card').length}})()")
                    bad = (not r['txt']) or any(x in r['txt'] for x in ['undefined', 'NaN', 'Infinity', '⟨', '[object'])
                    malo += bad
                    print(lang, cl or '-', k, v, '| cajitas', r['duo'], '|', r['txt'][:150], '| MAL' if bad else '')
                print(lang, cl or '-', 'errores de consola:', errs or 'ninguno'); await b.close()
    print('RAMAS CON PROBLEMA:', malo)
asyncio.run(main())
