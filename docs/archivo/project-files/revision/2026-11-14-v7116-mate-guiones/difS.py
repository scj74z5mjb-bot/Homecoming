import os, sys, json, asyncio
P = os.environ["PDIR"]; sys.argv = sys.argv[:1]; os.chdir(P); sys.path.insert(0, P)
src = open(os.path.join(P, 'bu_pegar.py'), encoding='utf-8').read()
src = src.replace("C.correr(CASOS", "pass  # C.correr(CASOS") if "C.correr(CASOS" in src else src
G = {'__name__': 'x', '__file__': os.path.join(P, 'bu_pegar.py')}; exec(compile(src, 'bu_pegar.py', 'exec'), G)
from playwright.async_api import async_playwright
async def main():
    C = G['C']
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for nm in ('sEss', 'dBal'):
            x = G['BUENAS'][0]
            va, sa, aa, ea = await G['pegar_y_guardar'](b, C.APPDIR, nm, x)
            vv, sv, avv, ev = await G['pegar_y_guardar'](b, C.v115(), nm, x)
            A, V = json.loads(sa), json.loads(sv)
            print(nm, repr(x), 'claves solo v116:', sorted(set(A) - set(V)), 'solo v115:', sorted(set(V) - set(A)),
                  'distintas:', {k: (A[k], V[k]) for k in A if k in V and A[k] != V[k]})
        await b.close()
asyncio.run(main())
