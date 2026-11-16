# Capturas de noche a 440x956, device_scale_factor 3: hoja de una deuda -> «Quitar» -> pregunta con el botón rojo.
# Uso: python3 capturas.py [carpeta_salida]   (por defecto ../capturas)
import asyncio,os,sys
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__))
CHROME=os.environ.get('CHROME','/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
OUT=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'..','capturas')
os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for op in ('hoy','a','b','c'):
            url='file://'+os.path.abspath(os.path.join(HERE,'..','copias',op,'index.html'))
            ctx=await b.new_context(viewport={'width':440,'height':956},color_scheme='dark',device_scale_factor=3,locale='es-CR',reduced_motion='reduce')
            pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(url);await pg.wait_for_timeout(400)
            await pg.evaluate("S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};S.theme='dark';save(true);applyTheme();render()")
            await pg.evaluate("closeSheet(true);tab='debts';render();shDebt('d1')");await pg.wait_for_timeout(500)
            await pg.evaluate("document.querySelector('[data-action=debt-remove]').click()");await pg.wait_for_timeout(900)
            assert await pg.evaluate("document.getElementById('confirm').classList.contains('open')"),'la pregunta no abrió'
            await pg.evaluate("(()=>{const e=document.getElementById('toast');clearTimeout(e._t);e.classList.remove('on');e.style.transition='none'})()");await pg.wait_for_timeout(500)  # el aviso «Logro nuevo» de los datos de ejemplo tapaba el texto de la pregunta: se esconde
            await pg.screenshot(path=os.path.join(OUT,op+'.png'))
            print(op,'ok errores:',errs)
            await ctx.close()
        await b.close()
asyncio.run(main())
