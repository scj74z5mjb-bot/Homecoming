import asyncio, os, sys, json, traceback
P='<trabajo>/w/tp006pr/pruebas/v7114/p006'
sys.path.insert(0, P); os.chdir(P)
sys.argv=[sys.argv[0], '<trabajo>/w/tp006/app']
from _p006 import *
src=open(P+'/t10_bienvenida.py').read(); ns={'__file__':P+'/t10_bienvenida.py'}
viejo = "if(o.d[f]===15){"
nuevo = "if(o.d[f]===15||o.d[f]==='15'){"
assert src.count(viejo) == 1, src.count(viejo)
src = src.replace(viejo, nuevo)
exec(src.replace('asyncio.run(', '(lambda *a, **k: None)('), ns)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        try:
            for c in ('borrador_raro',):
                print(c, json.dumps(await ns[c](nueva), ensure_ascii=False)[:1800])
        except Exception:
            traceback.print_exc()
asyncio.run(main())
