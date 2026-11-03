# Captura la bienvenida a 440×956 (iPhone 17 Pro Max), de día y de noche, con la casa de antes y con canoa.
# Uso: CHROME=/ruta/al/chrome python captura_bienvenida.py CARPETA   (CARPETA tiene app_antes.html y app_canoa.html)
import asyncio, os, sys
from playwright.async_api import async_playwright
async def main(carpeta):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME'))
        for f in ['app_antes', 'app_canoa']:
            for sch in ['light', 'dark']:
                c = await b.new_context(viewport={'width': 440, 'height': 956}, device_scale_factor=2, color_scheme=sch)
                pg = await c.new_page()
                await pg.goto('file://' + os.path.abspath(os.path.join(carpeta, f + '.html')))
                await pg.wait_for_timeout(2500)
                await pg.screenshot(path=os.path.join(carpeta, f'shot_{f}_{sch}.png'))
                await c.close()
        await b.close()
asyncio.run(main(sys.argv[1]))
