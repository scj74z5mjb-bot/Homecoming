"""Sonda: para cada (archivo de prueba, expresión del estado, fecha) dice si sale la tarjeta y qué filas quedan atrás sin pagar."""
import asyncio, os, sys, json
P='<trabajo>/w/tp006pr/pruebas/v7114/p006'
sys.path.insert(0, P); os.chdir(P)
sys.argv=[sys.argv[0], '<trabajo>/w/tp006/app']
from _p006 import *
CASOS = json.loads(os.environ['CASOS'])
JS = os.environ.get("JS") or "()=>{const W=ypRows();let st=null;try{st=ypState()}catch(e){st='ERR '+e}return {np:needsPlan(),blocked:ypBlocked(),state:st&&(st.mode||st),behind:W.behind.map(x=>[x.d.id,x.amount]),rows:W.rows.map(r=>[r.x.d.id,r.ym,r.date,r.paid,r.x.amount]),card:!!document.getElementById('ypCard')}}"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        for f, expr, iso in CASOS:
            src = open(P + '/' + f).read(); ns = {'__file__': P + '/' + f}
            exec(src.replace('asyncio.run(', '(lambda *a, **k: None)('), ns)
            e = eval(expr, ns)
            if isinstance(e, tuple): e = e[0]
            ctx, pg, errs = await abrir(nueva, e, iso)
            print(f, expr, iso, json.dumps(await pg.evaluate(JS), ensure_ascii=False))
            await ctx.close()
asyncio.run(main())
