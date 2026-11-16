# Revisión v7.80 · 3B: el nombre de la fila #bgMore en los 3 casos (Otros solo, te pasaste solo, los dos) y Sg = M justo.
# Solo lee. Usa el estado de sonda_cuadra780.py. Uso: CHROME=... PRUEBAS=<pruebas/> python sonda_3b.py <app> <salida.json>
import asyncio, copy, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2]]
import importlib.util  # noqa: E402
spec = importlib.util.spec_from_file_location('cuadra', os.path.join(AQUI, 'sonda_cuadra780.py'))
src = open(os.path.join(AQUI, 'sonda_cuadra780.py'), encoding='utf-8').read().replace('asyncio.run(main())', '')
cuadra = {'__file__': os.path.join(AQUI, 'sonda_cuadra780.py'), '__name__': 'cuadra'}
exec(compile(src, 'sonda_cuadra780.py', 'exec'), cuadra)
from playwright.async_api import async_playwright  # noqa: E402

FILA = "()=>{const b=document.getElementById('bgMore');const B=bgState();return {G:B.G,O:B.O,exceso:B.G-B.O,Sg:B.Sg,M:B.M,fila:b?b.textContent.replace(/\\s+/g,' ').trim():null,total:(document.querySelector('#mnTot')||{}).textContent||null}}"


def sin(e, pred):
    e = copy.deepcopy(e); e['pro']['g'] = [x for x in e['pro']['g'] if not pred(x)]; return e


async def main():
    R = {}
    base = cuadra['base']
    casos = {
        'los_dos': base(),                                                                         # Sg 410,000 > M y Otros 30,000
        'solo_otros': sin(base(), lambda x: x['k'] == 'comida' and x['d'] == '2026-10-20'),       # Sg 260,000 ≤ M; Gustitos se pasó solo
        'solo_te_pasaste': sin(base(), lambda x: x['k'] == 'otros'),                              # O = 0, Sg 410,000 > M
    }
    e = sin(base(), lambda x: x['k'] == 'otros'); e['pro']['g'] = [x for x in e['pro']['g'] if not (x['k'] == 'gustos')]   # Sg 350,000
    e['pro']['g'].append(cuadra['gasto'](9, '2026-10-21', 50000, 'pasajes'))                     # Sg 400,000 = M, O = 0: sin fila
    casos['justo_sin_otros'] = e
    e2 = copy.deepcopy(e); e2['pro']['g'].append(cuadra['gasto'](10, '2026-10-22', 5000, 'otros'))   # Sg = M y O 5,000: «Otros»
    casos['justo_con_otros'] = e2
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=cuadra['CHROME'])
        nueva = cuadra['hacer_nueva'](b)
        for n, est in casos.items():
            for lang in ('es', 'en'):
                x = copy.deepcopy(est); x['lang'] = lang
                ctx, pg, errs = await nueva(390, 844, est=x, reloj=cuadra['RELOJ'])
                await cuadra['a_pestana'](pg, 'savings')
                R[f'{n}_{lang}'] = await pg.evaluate(FILA); R[f'{n}_{lang}']['errores'] = errs
                await ctx.close()
        await b.close()
    json.dump(R, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for k, v in R.items():
        print(k, v)

asyncio.run(main())
