import asyncio, os, sys, json, traceback
P='<trabajo>/w/tp006pr/pruebas/v7114/p006'
sys.path.insert(0, P); os.chdir(P)
sys.argv=[sys.argv[0], '<trabajo>/w/tp006/app']
from _p006 import *
src=open(P+'/t07_invariante_adelanto.py').read(); ns={'__file__':P+'/t07_invariante_adelanto.py'}
viejo = "    h = await tocar_si(pg)\n    R['ok_a_hoja'] = bool(h)\n    antes = await foto(pg)\n"
nuevo = "    antes = await foto(pg)\n    h = await tocar_si(pg)\n    R['ok_a_hoja'] = bool(h)\n"
assert src.count(viejo) == 1, src.count(viejo)
src = src.replace(viejo, nuevo)
exec(src.replace('asyncio.run(', '(lambda *a, **k: None)('), ns)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        try:
            for c in ('a_igual_a_b','con_polizas_y_cuotas','avalancha'):
                print(c, json.dumps(await ns[c](nueva), ensure_ascii=False)[:2500])
        except Exception:
            traceback.print_exc()
asyncio.run(main())
