# Muestra del vuelo (o de otra pieza, con SIGUE) en la bienvenida real (la Q con cielo), a 440 × 956 de día: congela todas las animaciones con la Web Animations API
# y las pone en cada instante, así cada cuadro es exacto (no depende de lo rápido que corra el navegador). Sale un GIF del pedazo de cielo.
# Uso: python3 -I vuelo_gif.py index.html salida.gif [desde_s] [hasta_s] [fps] [ancho alto]
import sys, os, io
from PIL import Image
from playwright.sync_api import sync_playwright
src, out = sys.argv[1], sys.argv[2]
t0, t1, fps = float(sys.argv[3]) if len(sys.argv) > 3 else 5.0, float(sys.argv[4]) if len(sys.argv) > 4 else 8.0, int(sys.argv[5]) if len(sys.argv) > 5 else 20
W, H = (int(sys.argv[6]), int(sys.argv[7])) if len(sys.argv) > 7 else (440, 956)
CERCA = os.environ.get('CERCA') == '1'   # CERCA=1: sigue al pájaro de cerca
ENTERA = os.environ.get('ENTERA') == '1'   # ENTERA=1: toda la escena, no solo el cielo (para el carrito)
SIGUE = os.environ.get('SIGUE')   # SIGUE=selector CSS: sigue de cerca a esa pieza (SIGUE='.bz-dia .bz-perro' para la colita)
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2, color_scheme='light')
    pg.goto('file://' + os.path.abspath(src)); pg.add_style_tag(content='#mqBar{display:none!important}')
    pg.evaluate("dispatchEvent(new Event('resize'))"); pg.wait_for_timeout(3000)
    caja = pg.evaluate("(()=>{const r=document.querySelector('.onb-barrio .bz-escena').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()")
    x, y, w, h = caja
    frames = []
    n = int((t1 - t0) * fps)
    for i in range(n):
        t = (t0 + i / fps) * 1000
        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={t}}})")
        if SIGUE:
            # de cerca: un cuadro de 150 × 100 px de CSS centrado en lo que diga SIGUE (por ejemplo, la perrita)
            bx, by = pg.evaluate(f"(()=>{{const r=document.querySelector('{SIGUE}').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}})()")
            png = pg.screenshot(clip={'x': max(0, bx - 75), 'y': max(0, by - 45), 'width': 150, 'height': 100})
        elif CERCA:
            # de cerca: un cuadro de 120 × 70 px de CSS centrado en el pico del que vuela por el cielo (siempre en el mismo sitio del cuadro)
            bx, by = pg.evaluate("(()=>{const r=document.querySelector('.bz-g-cielo.bz-vuelo .bz-ave').getBoundingClientRect();return [r.left,r.top]})()")
            png = pg.screenshot(clip={'x': max(0, bx - 90), 'y': max(0, by - 45), 'width': 120, 'height': 70})
        else:
            png = pg.screenshot(clip={'x': x, 'y': y, 'width': w, 'height': h * (1 if ENTERA else .55)})
        frames.append(Image.open(io.BytesIO(png)).convert('RGB'))
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=int(1000 / fps), loop=0)
    b.close()
print('listo', out, len(frames), 'cuadros', caja)
