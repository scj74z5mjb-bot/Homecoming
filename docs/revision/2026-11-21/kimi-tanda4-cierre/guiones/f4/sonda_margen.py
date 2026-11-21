# Sonda propia: márgenes reales entre toques con las esperas nuevas, y la confirmación con espera 0 (tiene que fallar)
import asyncio, json, sys
sys.argv = [sys.argv[0], sys.argv[1]]
import importlib.util
spec = importlib.util.spec_from_file_location('sc', '<tmp>')
src = open(spec.origin).read().replace('\nasyncio.run(main())\n', '\n')
g = {'__name__': 'sc'}; exec(compile(src, spec.origin, 'exec'), g)
async def main():
    out = {}
    async with g['async_playwright']() as p:
        b = await p.chromium.launch(executable_path=g['CHROME'])
        for desp in (0, 100, 200, 300):
            ctx, pg = await g['abrir'](b, g['estado'](g['C25']['ds'], [], g['C25']['bud'], g['C25']['met']))
            try:
                await g['ya_nuevo'](pg, 'd1', 9000, despues=desp); await g['ya_nuevo'](pg, 'd2', 17000, despues=desp); r = 'no falló'
            except AssertionError as ex: r = 'AssertionError: ' + str(ex)
            t = await pg.evaluate("()=>window.__toques"); out[f'despues_{desp}'] = dict(r=r, gap=[t[i]['t'] - t[i-1]['t'] for i in range(1, len(t))], pasa=[x['pasa'] for x in t]); await ctx.close()
        # márgenes con 800 en el caso 25 entero y con la pregunta en el caso 1
        ctx, pg = await g['abrir'](b, g['estado'](g['C25']['ds'], [], g['C25']['bud'], g['C25']['met']))
        await g['ya_nuevo'](pg, 'd1', 9000); await g['ya_nuevo'](pg, 'd2', 17000); await g['extra_nuevo'](pg, 'd0', 30000); await g['extra_nuevo'](pg, 'd2', 5000); await g['ya_nuevo'](pg, 'd0', 18000)
        t = await pg.evaluate("()=>window.__toques"); out['c25_800'] = [(x['a'], x['t'], x['pasa']) for x in t]; await ctx.close()
        ctx, pg = await g['abrir'](b, g['estado'](g['C1']['ds'], [], g['C1']['bud'], g['C1']['met']))
        await g['extra_nuevo'](pg, 'd0', 30000); await g['ya_nuevo'](pg, 'd1', 93299); await g['ya_nuevo'](pg, 'd0', 26000)
        t = await pg.evaluate("()=>window.__toques"); out['c1_800'] = [(x['a'], x['t'], x['pasa']) for x in t]; await ctx.close()
        await b.close()
    print(json.dumps(out, ensure_ascii=False))
asyncio.run(main())
