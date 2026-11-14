# Ronda 4: una deuda con céntimos (₡0.20) después de pagarla con «Ya pagué». ¿Qué ve la persona? Deudas, «Me cayó plata extra», la deuda del mes.
import asyncio, os, sys, json
sys.argv = sys.argv[:1]
import importlib.util
def carga(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(os.path.dirname(os.path.abspath(__file__)), n + '.py')); m = importlib.util.module_from_spec(s)
    src = open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''); exec(compile(src, s.origin, 'exec'), m.__dict__); return m
E = carga('extras_azar')
ST = json.load(open(os.environ['ESTADO']))[0]['est']
async def main():
    async with E.async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        ctx, pg = await E.abrir(b, E.estado(ST['hoy'], ST['ps'], ST['bud'], ST['met'], 'es'), '2026-10-14')
        r = await pg.evaluate("()=>{const t=targetDebt(),x=extraTarget(),mt=moreTo(S.debts,S.budget,S.method);return {meta:t&&t.name,extra:x&&x.name,loDeMas:mt.map(i=>S.debts[i].name),hoy:S.debts.map(d=>d.name+' '+d.balance)}}")
        await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(300)
        txt = await pg.evaluate("()=>document.querySelector('#view')?document.querySelector('#view').innerText.replace(/\\s+/g,' '):document.body.innerText.replace(/\\s+/g,' ')")
        i = txt.find('Tarjeta Roja'); r['deudas'] = txt[:700]
        print(json.dumps(r, ensure_ascii=False, indent=1)); await ctx.close(); await b.close()
asyncio.run(main())
