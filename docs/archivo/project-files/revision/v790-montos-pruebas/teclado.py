"""Revisión · v7.90 · un teclado que entrega «36.» de una vez (insertText, o composición por CDP) en un campo de monto real («Lo básico», #eEss). Antes (a41a34d5) y después (303d89e8).
Uso: CHROME=... python3 teclado.py > teclado.log (usa pruebas/v790/_v790.py de 303d89e8)"""
import asyncio, os, sys, json
K=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(K,'303d89e8','pruebas','v790')); sys.path.insert(1,os.path.join(K,'303d89e8','pruebas'))
from _v790 import *
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ.get('CHROME'))
        for v in (os.environ.get('VERS') or 'a41a34d5,303d89e8').split(','):
            ctx,pg,errs=await abrir(b,est_=est(),carpeta=os.path.join(K,v,'app'))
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
        await b.close()
asyncio.run(main())
