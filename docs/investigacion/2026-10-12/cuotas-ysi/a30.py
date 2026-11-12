# a30.py · la rama que D1 ya tocó (solo «lo cierto»: wi_extra_gain_same) en el caso A con ₡30,000, y lo que pasa si esa plata va a Ropa.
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
            r = {'ysi': await whatif(pg, 'extra', 30000)}
            if lang == 'es':
                await extra_ui(pg, 'r', 30000); r['despues'] = await pg.evaluate(MOTOR_JS)
            r['errores'] = errs; out[lang] = r; await ctx.close()
        await b.close()
    json.dump(out, open(os.path.join(SALIDA, 'a30-salida.json'), 'w'), ensure_ascii=False, indent=1)
    for L in out: print(L, out[L]['ysi'], out[L].get('despues', {}).get('months'), out[L].get('despues', {}).get('payoff'), out[L]['errores'])
asyncio.run(main())
