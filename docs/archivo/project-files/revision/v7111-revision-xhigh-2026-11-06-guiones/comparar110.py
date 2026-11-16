"""Revisión v7.111 · punto 2: los mismos estados (guardados por tarjeta.py) en la v7.110 (con HC_INTERESES = true) y en la v7.111, cargados igual y con el mismo reloj.
Compara, al colón: la fila «Intereses en 2026» de la v7.110 con la tarjeta de la v7.111; y en la hoja, el total, las filas por deuda, el ahorro,
int_same / int_never, los dos números de comparación («Con tu plan» y «Solo el mínimo») y la línea de tasa supuesta.
Además: la v7.111 cargada otra vez da lo mismo que en la medida de tarjeta.py.
Uso: python comparar110.py ESTADOS.json SALIDA.json"""
import asyncio, json, sys, time
from playwright.async_api import async_playwright
from base import *
from tarjeta import MEAS


def nums(rs):
    return [r['v'] for r in rs] if rs else rs


async def medir(br, url, estados, flag):
    out = [None] * len(estados); errs = []

    async def worker(ix):
        ctx, pg, e = await abrir(br, url)
        if flag:
            await pg.evaluate("()=>{window.HC_INTERESES=true;}")
        for i in ix:
            o = estados[i]
            try:
                await cargar(pg, o['S'], o['hoy'])
                out[i] = await pg.evaluate(MEAS)
            except Exception as ex:
                errs.append(f"{i}: {str(ex)[:200]}")
        errs.extend(e)
        await ctx.close()
    W = 3
    await asyncio.gather(*[worker(list(range(j, len(estados), W))) for j in range(W)])
    return out, errs


async def main():
    E = json.load(open(sys.argv[1])); outp = sys.argv[2]
    t0 = time.time()
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)
        a, ea = await medir(br, servir(V110), E, True)
        b, eb = await medir(br, servir(V111), E, False)
        await br.close()
    f = {}; ejs = {}

    def ver(k, ok, ej):
        x = f.setdefault(k, [0, 0]); x[0] += 1
        if not ok:
            x[1] += 1; ejs.setdefault(k, []).append(ej) if len(ejs.get(k, [])) < 4 else None
    for i, o in enumerate(E):
        x, y = a[i], b[i]
        if x is None or y is None:
            ver('medida', False, {'i': i}); continue
        ej = {'i': i, 'k': o['k'], 'm': o['m'], 'hoy': o['hoy']}
        if y['card']:
            ver('v110 fila «Intereses en …» = v111 tarjeta', x['row'] == y['card']['big'], {**ej, '110': x['row'], '111': y['card']['big']})
        ver('hoja: total', x['sheet']['hero'] == y['sheet']['hero'], {**ej, '110': x['sheet']['hero'], '111': y['sheet']['hero']})
        ver('hoja: filas por deuda', nums(x['sheet']['rows']) == nums(y['sheet']['rows']), {**ej, '110': x['sheet']['rows'], '111': y['sheet']['rows']})
        ver('hoja: ahorro', x['sheet']['save'] == y['sheet']['save'], {**ej, '110': x['sheet']['save'], '111': y['sheet']['save']})
        ver('hoja: int_same', x['sheet']['same'] == y['sheet']['same'], ej)
        ver('hoja: int_never (sale o no)', bool(x['sheet']['never']) == bool(y['sheet']['never']), ej)
        c0, c1 = x['sheet']['cmp'], y['sheet']['cmp']
        ver('hoja: números de comparación (las dos filas)', (nums(c0)[:2] if c0 else c0) == nums(c1), {**ej, '110': c0, '111': c1})
        if c0 and c1 and len(c0) == 3:   # la v7.110 tiene la fila «Terminás» de tu plan; la v7.111 lo pone debajo de «Con tu plan»
            ver('hoja: «Terminás» de la v7.110 = int_end de «Con tu plan»', c1[0]['l'].endswith(c0[2]['v']), {**ej, '110': c0[2], '111': c1[0]})
        ver('hoja: línea de tasa supuesta (sale o no)', bool(x['sheet']['guess']) == bool(y['sheet']['guess']), ej)
        ver('funciones: yearInt y minVsPlan', x['fn']['T'] == y['fn']['T'] and x['fn']['V'] == y['fn']['V'] and x['fn']['rows'] == y['fn']['rows'], ej)
        ver('v111 cargada otra vez = medida de tarjeta.py', (o['card'] or {}).get('big') == (y['card'] or {}).get('big') and o['sheet']['hero'] == y['sheet']['hero'] and o['sheet']['save'] == y['sheet']['save'], ej)
    r = {'n': len(E), 'seg': round(time.time() - t0), 'errores110': ea[:10], 'errores111': eb[:10], 'f': f, 'ejemplos': ejs}
    json.dump(r, open(outp, 'w'), ensure_ascii=False, indent=1)
    print(json.dumps({'n': len(E), 'seg': r['seg'], 'e110': ea[:3], 'e111': eb[:3]}, ensure_ascii=False))
    for k, (n, m) in f.items():
        print(f'{k:55s} {n:5d}  fallan {m}')
        for e in ejs.get(k, [])[:2]: print('    ', json.dumps(e, ensure_ascii=False)[:300])

asyncio.run(main())
