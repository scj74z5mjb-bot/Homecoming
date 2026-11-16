import asyncio, os, sys, json, traceback
P='<trabajo>/w/tp006pr/pruebas/v7114/p006'
sys.path.insert(0, P); os.chdir(P)
sys.argv=[sys.argv[0], '<trabajo>/w/tp006/app']
from _p006 import *
src=open(P+'/t19_despues_del_adelanto.py').read(); ns={'__file__':P+'/t19_despues_del_adelanto.py'}
viejo = "    h = await tocar_si(pg)\n    R['ok_hoja_abre'] = bool(h)\n    if not h:\n        await ctx.close(); return R\n    antes = await foto(pg)\n"
nuevo = "    antes = await foto(pg)\n    h = await tocar_si(pg)\n    R['ok_hoja_abre'] = bool(h)\n    if not h:\n        await ctx.close(); return R\n"
assert src.count(viejo) == 1, src.count(viejo)
src = src.replace(viejo, nuevo)
exec(src.replace('asyncio.run(', '(lambda *a, **k: None)('), ns)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        try:
            for c in ('cambio_de_meta_b_no_paga','cambio_de_meta_b_paga'):
                print(c, json.dumps(await ns[c](nueva), ensure_ascii=False)[:1800])
        except Exception:
            traceback.print_exc()
asyncio.run(main())
