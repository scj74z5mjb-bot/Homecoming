# tarjeta.py · control sin compras a cuotas: ¿la diferencia de intereses de G viene de las cuotas o de cuándo entra el pago extra?
import asyncio, json, os, sys
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'repro.py'), encoding='utf8').read()
SRC = SRC[:SRC.index('async def main():')]
exec(compile(SRC, 'repro_head', 'exec'))
ESTADOS['T'] = estado([deuda('k', 'Tarjeta', 'card', 100000, 10000, 15, apr=36)], budget=30000)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx, pg, errs = await nueva(b, ESTADOS['T'], 'es')
        r = {'antes': await pg.evaluate(MOTOR_JS), 'ysi': await whatif(pg, 'extra', 73000)}
        await extra_ui(pg, 'k', 73000); r['despues'] = await pg.evaluate(MOTOR_JS); r['errores'] = errs
        await ctx.close(); await b.close()
    json.dump(r, open(os.path.join(SALIDA, 'tarjeta-salida.json'), 'w'), ensure_ascii=False, indent=1)
    print(r['ysi'][0][:200]); print(r['ysi'][1]); print('antes', r['antes']['months'], r['antes']['interest'], 'despues', r['despues']['months'], r['despues']['interest'], r['errores'])
asyncio.run(main())
