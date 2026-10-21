# Comparación de los stickers 10, 11 y 12 (actuales vs. con colchón) en la app de beta-prueba, a 440×956.
# No toca app/index.html: en la página cargada cambia WEBP['stk_fundN'].day por la imagen nueva (data URL).
# Uso: python3 comparar.py carpeta_app carpeta_nuevos salida   (nuevos: stk-10.png, stk-11.png, stk-12.png recortados; si falta, usa el actual)
# Como integrar_stickers.py: 288 px en el mapa WEBP (álbum) y 960 px en stk/ (de cerca), en una COPIA de la carpeta de la app.
import asyncio, base64, io, os, shutil, sys, json
from PIL import Image
from playwright.async_api import async_playwright
APPDIR, NUE, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
APP = 'file://' + os.path.abspath(os.path.join(APPDIR, 'index.html'))
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
IDS = {'10': 'fund1', '11': 'fund2', '12': 'fund3'}
SET = ("S=sample();S.toured=true;S.tips={progress:true};loadDemo('cards');"
       "S.earned=['plan','ess','pay1','fund0','fund1','fund2','fund3'];save();tab='progress';render()")

async def main():
    os.makedirs(OUT, exist_ok=True)
    nuevos = {}
    COPIA = OUT + '/app-nuevo'
    shutil.rmtree(COPIA, ignore_errors=True); shutil.copytree(APPDIR, COPIA)
    for n, i in IDS.items():
        f = os.path.join(NUE, f'stk-{n}.png')
        if os.path.exists(f):
            im = Image.open(f).convert('RGBA')
            buf = io.BytesIO(); im.convert('RGBa').resize((288, 288), Image.LANCZOS).convert('RGBA').save(buf, 'WEBP', quality=90, method=6)
            nuevos[i] = 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()
            im.convert('RGBa').resize((960, 960), Image.LANCZOS).convert('RGBA').save(f'{COPIA}/stk/stk-{n}.webp', 'WEBP', quality=85, method=6)
    R = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for ver in ['actual', 'nuevo']:
            ctx = await b.new_context(viewport={'width': 440, 'height': 956}, device_scale_factor=3, locale='es-CR')
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            await pg.goto(APP if ver == 'actual' else 'file://' + os.path.abspath(COPIA + '/index.html')); await pg.wait_for_timeout(400)
            if ver == 'nuevo':
                cambiados = await pg.evaluate("(N)=>{let k=0;for(const i in N){if(WEBP['stk_'+i]){WEBP['stk_'+i].day=N[i];k++;}}return k}", nuevos)
                R['cambiados'] = cambiados
            await pg.evaluate(SET); await pg.wait_for_timeout(2500)
            # 1) álbum: las cajitas 10, 11 y 12
            await pg.click('#stkCard [data-action=album]'); await pg.wait_for_timeout(700)
            caja = await pg.evaluate("""(()=>{const s=[...document.querySelectorAll('#sheet .ach-slot')].filter(e=>e.querySelector('img.stk-img'));
              const want=['fund1','fund2','fund3'];const el=[...document.querySelectorAll('#sheet [data-id]')].filter(e=>want.includes(e.dataset.id));
              if(!el.length)return null;el[0].scrollIntoView({block:'center'});const r=el.map(e=>{const q=e.getBoundingClientRect(),im=e.querySelector('img');const qi=im?im.getBoundingClientRect():null;return {id:e.dataset.id,w:Math.round(q.width),h:Math.round(q.height),img:qi?[Math.round(qi.width),Math.round(qi.height)]:null,src:im?im.src.slice(0,22):null}});return r})()""")
            R[ver + '_album'] = caja
            await pg.wait_for_timeout(4500)
            await pg.evaluate("document.querySelectorAll('#toast,.toast').forEach(e=>e.style.display='none')")
            await pg.screenshot(path=f'{OUT}/{ver}-album.png')
            # 2) de cerca: el sticker 12
            await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(500)
            await pg.click('#stkCard [data-action=album]'); await pg.wait_for_timeout(700)
            await pg.evaluate("(()=>{const e=document.querySelector('#sheet [data-id=fund3]');e.scrollIntoView({block:'center'});})()"); await pg.wait_for_timeout(300)
            await pg.click('#sheet [data-id=fund3]'); await pg.wait_for_timeout(900)
            R[ver + '_cerca'] = await pg.evaluate("(()=>{const im=document.querySelector('#sheet img');if(!im)return null;const q=im.getBoundingClientRect();return {w:Math.round(q.width),h:Math.round(q.height),src:im.getAttribute('src').split('/').slice(-3).join('/'),nat:im.naturalWidth}})()")
            await pg.evaluate("document.querySelectorAll('#toast,.toast').forEach(e=>e.style.display='none')")
            await pg.screenshot(path=f'{OUT}/{ver}-cerca-12.png')
            R[ver + '_errores'] = errs
            await ctx.close()
        await b.close()
    print(json.dumps(R, ensure_ascii=False, indent=1))

asyncio.run(main())
