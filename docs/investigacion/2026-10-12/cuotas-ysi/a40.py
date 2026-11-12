# a40.py · rama «queda pagada» + «no cambia» (wi_extra_paid1 + wi_extra_gain_same) en el caso A, y lo que pasa al anotarlo.
import asyncio, json, os, sys
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'repro.py'), encoding='utf8').read()
SRC = SRC[:SRC.index('async def main():')]
exec(compile(SRC, 'repro_head', 'exec'))
async def main():
    from playwright.async_api import async_playwright
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for lang in ('es', 'en'):
            ctx, pg, errs = await nueva(b, ESTADOS['A'], lang)
            r = {'ysi': await whatif(pg, 'extra', 40000, foto=f'A-{lang}-ysi-40000.png')}
            if lang == 'es':
                await extra_ui(pg, 'r', 40000); r['despues'] = await pg.evaluate(MOTOR_JS)
            r['errores'] = errs; out[lang] = r; await ctx.close()
        await b.close()
    json.dump(out, open(os.path.join(SALIDA, 'a40-salida.json'), 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))
asyncio.run(main())
