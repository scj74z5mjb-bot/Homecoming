# seguir.py · hace en la app lo que dice ¿Y si…? (anotar cada parte con «Anotar un pago extra») y lee el motor antes y después. Solo lee la app.
import asyncio, json, os, sys
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2]]
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'repro.py'), encoding='utf8').read()
SRC = SRC[:SRC.index('async def main():')]
exec(compile(SRC, 'repro_head', 'exec'))

async def caso(b, nombre, partes, monto):
    ctx, pg, errs = await nueva(b, ESTADOS[nombre], 'es')
    r = {'antes': await pg.evaluate(MOTOR_JS)}
    r['ysi'] = await whatif(pg, 'extra', monto)
    for did, v in partes: await extra_ui(pg, did, v)
    r['despues'] = await pg.evaluate(MOTOR_JS)
    r['pagos'] = await pg.evaluate("()=>S.payments.map(p=>[p.debt,p.total,p.extra])")
    await tab(pg, 'debts'); r['deudas_despues'] = limpio(await pg.evaluate("()=>$('view').innerText"))[:700]
    r['errores'] = errs; await ctx.close(); return r

async def main():
    from playwright.async_api import async_playwright
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        out['B3_300000'] = await caso(b, 'B3', [('r', 40000), ('t', 50000), ('c', 210000)], 300000)
        out['G_100000'] = await caso(b, 'G', [('k', 73000), ('r', 27000)], 100000)
        out['C_50000'] = await caso(b, 'C', [('r', 30000), ('t', 20000)], 50000)
        await b.close()
    json.dump(out, open(os.path.join(SALIDA, 'seguir-salida.json'), 'w'), ensure_ascii=False, indent=1)
    for k, v in out.items():
        print(k, 'ysi:', v['ysi'][0][:230]); print('   motor ysi:', v['ysi'][1])
        print('   antes:', v['antes']['months'], v['antes']['payoff'], v['antes']['interest'], '| despues:', v['despues']['months'], v['despues']['payoff'], v['despues']['interest'])
        print('   pagos:', v['pagos'], 'errores:', v['errores'])
asyncio.run(main())
