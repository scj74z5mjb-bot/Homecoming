"""Escrita por Revisión independiente, 2 nov 2026; /mnt/project-files/revision/v790-montos-pruebas/teclado.py), adaptada a pruebas/v790 sin cambiar los casos.
Revisión · v7.90 · un teclado que entrega «36.» de una vez (insertText, o composición por CDP) en un campo de monto real («Lo básico», #eEss). Antes (a41a34d5) y después (303d89e8).
Uso: cd pruebas && CHROME=... python3 v790/teclado.py [carpeta de la app, por defecto ../app]. Falla (assert) si un caso no da lo de la v7.89."""
import asyncio, os, sys, json
K=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,K); sys.path.insert(1,os.path.dirname(K))
APPD=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(K,'..','..','app'))
from _v790 import *
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ.get('CHROME'))
        malos=[]
        for v in (APPD,):
            ctx,pg,errs=await abrir(b,est_=est(),carpeta=v)
            await js(pg,"()=>shEss()"); sel='#eEss'; out={'version':v}
            cdp=await ctx.new_cdp_session(pg)
            async def caso(nombre,pasos):
                await pg.fill(sel,''); await pg.focus(sel)
                for kind,txt in pasos:
                    if kind=='insert': await pg.keyboard.insert_text(txt)
                    elif kind=='type': await pg.keyboard.type(txt)
                    elif kind=='ime':
                        await cdp.send('Input.imeSetComposition',{'text':txt,'selectionStart':len(txt),'selectionEnd':len(txt)})
                        await cdp.send('Input.insertText',{'text':txt})
                    await pg.wait_for_timeout(60)
                out[nombre]=await pg.eval_on_selector(sel,'e=>e.value')
            await caso('teclea_1250.5',[('type','1250.5')])
            await caso('entra_«1250.»_de_una_vez_y_luego_5',[('insert','1250.'),('type','5')])
            await caso('compone_«1250.»_y_luego_5',[('ime','1250.'),('type','5')])
            await caso('entra_«12.»_y_luego_50',[('insert','12.'),('type','50')])
            out['errores']=[e for e in errs if 'manifest' not in e and 'icon' not in e]
            print(json.dumps(out,ensure_ascii=False)); await ctx.close()
            esp={'teclea_1250.5':'1,250.5','entra_«1250.»_de_una_vez_y_luego_5':'1,250.5','compone_«1250.»_y_luego_5':'1,250.5','entra_«12.»_y_luego_50':'12.50'}
            malos+=[k for k,x in esp.items() if out.get(k)!=x]+(['errores'] if out.get('errores') else [])
        assert not malos, 'falla: '+', '.join(malos)
        await b.close()
asyncio.run(main())
