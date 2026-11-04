# Uso: python shot.py carpeta_app salida_prefijo [ms...]  -> capturas 440x956 día y noche con el carro congelado
import asyncio, os, sys
from playwright.async_api import async_playwright
app, pref = sys.argv[1], sys.argv[2]; tiempos=[int(t) for t in sys.argv[3:]] or [7000]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
        for sch in ['light','dark']:
            c = await b.new_context(viewport={'width':440,'height':956}, device_scale_factor=2, color_scheme=sch)
            pg = await c.new_page()
            await pg.goto('file://'+os.path.abspath(os.path.join(app,'index.html')))
            await pg.wait_for_timeout(7000)
            for t in tiempos:
                n = await pg.evaluate("""t=>{const a=document.getAnimations().filter(x=>x.animationName&&x.animationName.startsWith('bz'));a.forEach(x=>{x.pause();x.currentTime=t});return a.map(x=>x.animationName).join(',')}""", t)
                await pg.wait_for_timeout(300)
                await pg.screenshot(path=f'{pref}_{sch}_{t}.png')
            print(sch, n[:300])
            await c.close()
        await b.close()
asyncio.run(main())
