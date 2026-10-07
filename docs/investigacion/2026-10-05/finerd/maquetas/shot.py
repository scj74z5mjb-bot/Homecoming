# Capturas de una copia de la app (no de app/): python3 shot.py <carpeta_app> <salida> [anchos] [claro,oscuro] [pantallas]
# ESPERA=7500 (ms): espera después de dibujar cada pantalla; la píldora «Más abajo» se va a los 6,5 s.
# Usa la misma receta que las pruebas del repo: file://, sample()/loadDemo('base'), tab=..., render().
import sys, os, asyncio
from playwright.async_api import async_playwright
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
TABS = {'hoy': 'today', 'deudas': 'debts', 'plata': 'savings', 'progreso': 'progress'}
async def main():
    carpeta, salida = sys.argv[1], sys.argv[2]
    anchos = [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else '390').split(',')]
    temas = (sys.argv[4] if len(sys.argv) > 4 else 'light,dark').split(',')
    pantallas = (sys.argv[5] if len(sys.argv) > 5 else 'hoy,deudas,plata').split(',')
    motor = os.environ.get('MOTOR', 'chromium')
    os.makedirs(salida, exist_ok=True)
    app = 'file://' + os.path.abspath(os.path.join(carpeta, 'index.html'))
    async with async_playwright() as p:
        b = await (p.chromium.launch(executable_path=CHROME) if motor == 'chromium' else p.webkit.launch())
        errs = []
        for W in anchos:
            for tema in temas:
                ctx = await b.new_context(viewport={'width': W, 'height': int(os.environ.get('ALTO', '844'))}, device_scale_factor=2, locale='es-CR', color_scheme=tema)
                pg = await ctx.new_page()
                pg.on('pageerror', lambda e: errs.append(f'{W}/{tema}: {e}'))
                pg.on('console', lambda m: errs.append(f'{W}/{tema}: {m.text}') if m.type == 'error' else None)
                await pg.clock.set_fixed_time('2026-10-05T15:00:00')
                await pg.goto(app); await pg.wait_for_timeout(400)
                await pg.evaluate("loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='today';render()" % tema)
                await pg.wait_for_timeout(600)
                for pant in pantallas:
                    await pg.evaluate("tab='%s';render();window.scrollTo(0,0)" % TABS[pant]); await pg.wait_for_timeout(int(os.environ.get('ESPERA', '2500')))  # ESPERA=7500: después de que «Más abajo» se fue (6,5 s)
                    full = os.environ.get('FULL') == '1'
                    await pg.screenshot(path=f'{salida}/{pant}-{W}-{"dia" if tema=="light" else "noche"}.png', full_page=full)
                await ctx.close()
        await b.close()
    print('errores:', errs if errs else 'ninguno')
asyncio.run(main())
