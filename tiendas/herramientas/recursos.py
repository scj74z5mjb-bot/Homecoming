"""Fuentes de íconos y pantalla de arranque para el empaque (Capacitor, @capacitor/assets).
No dibuja arte nuevo: copia el ícono aprobado (ICONO-A, Wil 29 oct 21:49Z, A-1024.png de la rama Diseño)
y pinta la misma marca con el CSS real de la app (.brand i), como css_marca.py de Diseño.
Uso: python tiendas/herramientas/recursos.py RUTA/A-1024.png   (escribe en tiendas/recursos/)"""
import asyncio, os, sys, shutil
from playwright.async_api import async_playwright
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(AQUI, '..', 'recursos'); os.makedirs(OUT, exist_ok=True)
PAPEL, TINTA = '#F6F1E7', '#202532'
DIA = ('#304DB5', '#F1B38C')      # --cta y --apricot en claro
NOCHE = ('#B5C6FF', '#F1B38C')    # --cta en oscuro
def html(n, e, fondo, b, p):
    u = n * e / 30; x0 = (n - 24 * u) / 2; y0 = (n - 30 * u) / 2
    bg = 'transparent' if fondo is None else fondo
    return f"""<html><body style="margin:0;background:transparent"><div style="width:{n}px;height:{n}px;background:{bg};position:relative">
<i style="position:absolute;left:{x0}px;top:{y0}px;width:{26*u}px;height:{30*u}px;display:block">
<b style="position:absolute;left:0;top:0;width:{12*u}px;height:{30*u}px;background:{b};border-radius:{3*u}px"></b>
<b style="position:absolute;left:{12*u}px;top:{12*u}px;width:{12*u}px;height:{18*u}px;background:{p};border-radius:{3*u}px {3*u}px {8*u}px {3*u}px"></b></i></div></body></html>"""
# (archivo, lado, E = alto de la marca / lado, fondo, colores)
# E 0,36 en el frente del ícono adaptable: misma proporción que la maskable aprobada (radio 0,277 de 0,40),
# llevada a la zona visible de Android (72 de 108 dp).
PIEZAS = [('icon-foreground.png', 1024, 0.36, None, DIA),
          ('splash.png', 2732, 0.11, PAPEL, DIA),
          ('splash-dark.png', 2732, 0.11, TINTA, NOCHE)]
async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch(executable_path=os.environ.get('CHROME', '/opt/pw-browsers/chromium'))
        for nombre, n, e, fondo, (b, p) in PIEZAS:
            pg = await br.new_page(viewport={'width': n, 'height': n})
            await pg.set_content(html(n, e, fondo, b, p))
            await pg.screenshot(path=os.path.join(OUT, nombre), clip={'x': 0, 'y': 0, 'width': n, 'height': n}, omit_background=(fondo is None))
            await pg.close()
        await br.close()
asyncio.run(main())
shutil.copyfile(sys.argv[1], os.path.join(OUT, 'icon-only.png'))
Image.new('RGB', (1024, 1024), PAPEL).save(os.path.join(OUT, 'icon-background.png'))
for f in ('splash.png', 'splash-dark.png'):
    Image.open(os.path.join(OUT, f)).convert('RGB').save(os.path.join(OUT, f))
print('ok')
